"""Boomer study: what did coins that later hit $1M look like at the moment they first hit $12k?

Input : ../data/research/gt_pumpswap.json  (graduated pump.fun coins + current FDV, from GeckoTerminal)
Output: ../data/research/boomer_features.jsonl (one row per coin, features at the $12k moment)

For each coin it rebuilds every trade on the pump.fun bonding curve from launch (free Solana RPC,
pump.fun TradeEvent logs) until market cap first reaches the entry threshold, then records:
time to threshold, trades, buys/sells, unique buyers, creator buy & whether the creator sold,
biggest-holder and top-5 share, buy-size stats, first-block (bundle-like) buying, volume.
Read-only.
"""
import argparse
import base64
import hashlib
import json
import os
import statistics as st
import struct
import time

import base58
import requests
from solders.pubkey import Pubkey

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(os.path.dirname(HERE), "data", "research")
PUMP = Pubkey.from_string("6EF8rrecthR5Dkzon8Nwu78hRvfCKubJ14M5uBEwF6P")
TRADE = hashlib.sha256(b"event:TradeEvent").digest()[:8]
CPI_TAG = bytes.fromhex("e445a52e51cb9a1d")      # anchor emit_cpi prefix
SOL_MINT = "So11111111111111111111111111111111111111112"


class Rpc:
    """Round-robins across several free endpoints; on 429/error tries the next one.
    PublicNode is fast but keeps only ~1 day of history; the main endpoint has full history."""

    def __init__(self, url, rps, extra=()):   # PublicNode was slow + lacks old history; main endpoint only
        self.urls = [url] + [u for u in extra if u != url]
        self.gap = 1 / rps
        self.last = {u: 0 for u in self.urls}
        self.i = 0
        self.s = requests.Session()

    def __call__(self, method, params):
        skip = set()
        for attempt in range(10):
            pool = [u for u in self.urls if u not in skip] or self.urls
            url = pool[self.i % len(pool)]
            self.i += 1
            wait = self.last[url] + self.gap - time.time()
            if wait > 0:
                time.sleep(wait)
            self.last[url] = time.time()
            try:
                r = self.s.post(url, json={"jsonrpc": "2.0", "id": 1, "method": method, "params": params},
                                timeout=30)
                if r.status_code == 429:
                    time.sleep(0.5 * (attempt + 1))
                    continue
                j = r.json()
                if "error" in j or (j.get("result") is None and method == "getTransaction"):
                    if url != self.urls[0]:
                        skip.add(url)            # e.g. PublicNode has no old history: use the main endpoint
                    else:
                        time.sleep(0.7 * (attempt + 1))
                    continue
                res = j.get("result")
                if method == "getSignaturesForAddress" and res == [] and url != self.urls[0]:
                    skip.add(url)               # PublicNode returns [] for history it doesn't keep
                    continue
                return res
            except Exception:  # noqa: BLE001
                time.sleep(0.5 * (attempt + 1))
        return None


def trade_events(tx):
    out = []
    meta = tx.get("meta") or {}
    blobs = []
    for line in meta.get("logMessages") or []:
        if line.startswith("Program data: "):
            try:
                blobs.append(base64.b64decode(line[14:]))
            except ValueError:
                pass
    for grp in meta.get("innerInstructions") or []:
        for ix in grp.get("instructions", []):
            try:
                d = base58.b58decode(ix.get("data", ""))
            except ValueError:
                continue
            if d[:8] == CPI_TAG:
                blobs.append(d[8:])
    seen = set()
    for d in blobs:
        if d in seen:                      # same event appears in logs AND as a self-CPI: count once
            continue
        seen.add(d)
        if d[:8] != TRADE or len(d) < 8 + 32 + 16 + 1 + 32 + 24:
            continue
        o = 8
        mint = base58.b58encode(d[o:o + 32]).decode(); o += 32
        sol, tok = struct.unpack_from("<QQ", d, o); o += 16
        is_buy = bool(d[o]); o += 1
        user = base58.b58encode(d[o:o + 32]).decode(); o += 32
        ts, vs, vt = struct.unpack_from("<qQQ", d, o)
        out.append({"mint": mint, "sol": sol / 1e9, "tok": tok / 1e6, "buy": is_buy, "user": user,
                    "ts": ts, "vs": vs, "vt": vt})
    return out


def mcap_sol(vs, vt):
    return (vs / 1e9) / (vt / 1e6) * 1e9


def snapshot(trades, creator, create_slot):
    t0 = trades[0]["ts"]
    buys = [t for t in trades if t["buy"]]
    sells = [t for t in trades if not t["buy"]]
    net = {}
    for t in trades:
        net[t["user"]] = net.get(t["user"], 0) + (t["tok"] if t["buy"] else -t["tok"])
    holders = sorted((v for v in net.values() if v > 0), reverse=True)
    first_slot = [t for t in buys if t["slot"] == create_slot]
    buy_sizes = [t["sol"] for t in buys]
    return {
        "secs": trades[-1]["ts"] - t0, "trades": len(trades), "buys": len(buys), "sells": len(sells),
        "uniq_buyers": len({t["user"] for t in buys}),
        "dev_buy_sol": sum(t["sol"] for t in buys if t["user"] == creator and t["slot"] == create_slot),
        "dev_sold": any(t["user"] == creator for t in sells),
        "top1_pct": 100 * holders[0] / 1e9 if holders else 0,
        "top5_pct": 100 * sum(holders[:5]) / 1e9,
        "top10_pct": 100 * sum(holders[:10]) / 1e9,
        "first_slot_buys": len(first_slot), "first_slot_sol": sum(t["sol"] for t in first_slot),
        "avg_buy_sol": st.mean(buy_sizes) if buy_sizes else 0,
        "median_buy_sol": st.median(buy_sizes) if buy_sizes else 0,
        "max_buy_sol": max(buy_sizes) if buy_sizes else 0,
        "sell_ratio": len(sells) / len(trades), "volume_sol": sum(t["sol"] for t in trades),
        "mcap_sol": mcap_sol(trades[-1]["vs"], trades[-1]["vt"]),
    }


def study(rpc, mint, thresholds_sol, max_txs):
    """thresholds_sol: dict label -> mcap in SOL. Snapshot features when each is first crossed."""
    curve, _ = Pubkey.find_program_address([b"bonding-curve", bytes(Pubkey.from_string(mint))], PUMP)
    sigs, before = [], None
    while True:
        p = {"limit": 1000}
        if before:
            p["before"] = before
        r = rpc("getSignaturesForAddress", [str(curve), p])
        if not r:
            break
        sigs += r
        before = r[-1]["signature"]
        if len(r) < 1000 or len(sigs) > 20000:
            break
    if not sigs:
        return {"mint": mint, "error": "no curve txs"}
    sigs = [s for s in sigs[::-1] if not s.get("err")]
    trades, creator, create_slot = [], None, None
    at, pending = {}, dict(sorted(thresholds_sol.items(), key=lambda kv: kv[1]))
    for s in sigs[:max_txs]:
        tx = rpc("getTransaction", [s["signature"], {"encoding": "json", "maxSupportedTransactionVersion": 1}])
        if not tx:
            continue
        for e in (e for e in trade_events(tx) if e["mint"] == mint):
            e["slot"] = tx["slot"]
            if create_slot is None:
                create_slot, creator = tx["slot"], e["user"]
            trades.append(e)
            mc = mcap_sol(e["vs"], e["vt"])
            for label, thr in list(pending.items()):
                if mc >= thr:
                    at[label] = snapshot(trades, creator, create_slot)
                    del pending[label]
        if not pending:
            break
    if not trades:
        return {"mint": mint, "error": "no trade events decoded", "curve_txs": len(sigs)}
    return {"mint": mint, "curve_txs_total": len(sigs), "launch_ts": trades[0]["ts"],
            "max_mcap_sol_seen": max(mcap_sol(t["vs"], t["vt"]) for t in trades),
            "trades_fetched": len(trades), "at": at}


def lite_study(rpc, mint, grad_ts, early_txs=40, max_pages=300):
    """Cheap study of a graduated coin: speed/activity from signature lists, early structure from the
    first `early_txs` transactions (creator buy, first-block bundle, early buyers, concentration)."""
    curve, _ = Pubkey.find_program_address([b"bonding-curve", bytes(Pubkey.from_string(mint))], PUMP)
    sigs, before, pages = [], None, 0
    while pages < max_pages:
        p = {"limit": 1000}
        if before:
            p["before"] = before
        r = rpc("getSignaturesForAddress", [str(curve), p])
        pages += 1
        if not r:
            break
        sigs += r
        before = r[-1]["signature"]
        if len(r) < 1000:
            break
    if not sigs:
        return {"mint": mint, "error": "no curve txs"}
    complete_history = pages < max_pages
    sigs = [x for x in sigs[::-1] if not x.get("err") and x.get("blockTime")]
    if not sigs:
        return {"mint": mint, "error": "no successful curve txs"}
    launch_ts = sigs[0]["blockTime"]
    pre = [x for x in sigs if x["blockTime"] <= grad_ts]
    trades, creator, create_slot, fetch_fail = [], None, None, 0
    for x in pre[:early_txs]:
        tx = rpc("getTransaction", [x["signature"], {"encoding": "json", "maxSupportedTransactionVersion": 1}])
        if not tx:
            fetch_fail += 1
            continue
        for e in (e for e in trade_events(tx) if e["mint"] == mint):
            e["slot"] = tx["slot"]
            if create_slot is None:
                create_slot, creator = tx["slot"], e["user"]
            trades.append(e)
    if not trades:
        err = "tx fetch failed" if fetch_fail else "no trade events decoded"
        return {"mint": mint, "error": err, "launch_ts": launch_ts}
    if fetch_fail > len(pre[:early_txs]) // 2:
        return {"mint": mint, "error": "tx fetch failed", "launch_ts": launch_ts}
    first = trades[0]
    # SOL-quoted pump.fun curves start at 30 SOL virtual reserves; anything else is another quote asset
    sol_quoted = abs((first["vs"] - first["sol"] * 1e9 * (1 if first["buy"] else -1)) - 30e9) < 3e9
    if not sol_quoted or all(t["sol"] == 0 for t in trades) or all(t["vs"] == 0 for t in trades):
        return {"mint": mint, "skip": "non-SOL quote or instant full-curve buy", "launch_ts": launch_ts,
                "curve_txs_to_grad": len(pre), "secs_to_grad": grad_ts - launch_ts}
    trades = [t for t in trades if t["vs"] > 0]
    early = snapshot(trades, creator, create_slot)
    secs_to_grad = max(grad_ts - launch_ts, 1)
    lite = {"secs_to_grad": secs_to_grad, "curve_txs_to_grad": len(pre),
            "txs_per_min": 60 * len(pre) / secs_to_grad,
            "early_secs": early["secs"], "early_uniq_buyers": early["uniq_buyers"],
            "early_sell_ratio": early["sell_ratio"], "early_top1_pct": early["top1_pct"],
            "early_top5_pct": early["top5_pct"], "early_mcap_sol": early["mcap_sol"],
            "dev_buy_sol": early["dev_buy_sol"], "dev_sold_early": early["dev_sold"],
            "first_slot_buys": early["first_slot_buys"], "first_slot_sol": early["first_slot_sol"],
            "early_avg_buy_sol": early["avg_buy_sol"], "early_max_buy_sol": early["max_buy_sol"],
            "launch_hour_utc": time.gmtime(launch_ts).tm_hour}
    return {"mint": mint, "launch_ts": launch_ts, "grad_ts": grad_ts, "complete_history": complete_history,
            "lite": lite}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--entries", default="5000,8000,12000,16000,20000")
    ap.add_argument("--sol-usd", type=float, default=57.3)
    ap.add_argument("--rpc", default="https://api.mainnet-beta.solana.com")
    ap.add_argument("--rps", type=float, default=3)
    ap.add_argument("--max-txs", type=int, default=900)
    a = ap.parse_args()
    coins = json.load(open(os.path.join(DATA, "gt_pumpswap.json")))
    out_path = os.path.join(DATA, "boomer_features.jsonl")
    done = set()
    if os.path.exists(out_path):
        done = {json.loads(l)["mint"] for l in open(out_path)}
    todo = [(m, c) for m, c in coins.items() if m.endswith("pump") and c["quote"] == SOL_MINT and m not in done]
    # boomers first, then duds, skip the ambiguous middle
    todo = [x for x in todo if x[1]["fdv"] >= 1e6] + [x for x in todo if x[1]["fdv"] < 1e5]
    rpc = Rpc(a.rpc, a.rps)
    thr = {str(int(float(x))): float(x) / a.sol_usd for x in a.entries.split(",")}
    print(f"{len(todo)} coins to study; entry points (USD -> SOL mcap): "
          + ", ".join(f"${k}->{v:.0f}" for k, v in thr.items()), flush=True)
    for i, (mint, c) in enumerate(todo, 1):
        t = time.time()
        try:
            row = study(rpc, mint, thr, a.max_txs)
        except Exception as e:  # noqa: BLE001
            row = {"mint": mint, "error": repr(e)[:200]}
        row.update({"name": c["name"], "fdv_now": c["fdv"], "label": "boomer" if c["fdv"] >= 1e6 else "dud"})
        with open(out_path, "a") as f:
            f.write(json.dumps(row) + "\n")
        if "error" in row:
            info = "ERR " + row["error"]
        else:
            info = (f"curve txs {row['curve_txs_total']} fetched trades {row['trades_fetched']} "
                    f"crossed {sorted(row['at'], key=int)} " + " ".join(
                        f"${k}@{v['secs']}s/{v['uniq_buyers']}b" for k, v in sorted(row['at'].items(), key=lambda kv: int(kv[0]))))
        print(f"[{i}/{len(todo)}] {c['name'][:22]:22s} {row['label']:6s} fdv ${c['fdv']:,.0f} {info}"
              f" ({time.time() - t:.0f}s)", flush=True)


if __name__ == "__main__":
    main()
