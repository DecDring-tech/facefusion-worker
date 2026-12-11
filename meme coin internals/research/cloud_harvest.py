"""Hourly cloud harvest: find recent pump.fun coins, rebuild their launch trades, label boomers, report.

Designed to run for a bounded time (default 40 min) in a fresh cloud session each hour, saving
everything under research/cloud_data/ (committed to git, so data survives between sessions).

Each run:
  1. Lists recent pump.fun coins with real trading from GeckoTerminal (official free API):
     graduated (PumpSwap) and still-on-curve (pump-fun), mint ending in "pump", quoted in SOL.
  2. For coins not studied yet, rebuilds every trade from launch (free Solana RPC) and snapshots
     what each coin looked like when it first crossed $5k/$8k/$12k/$16k/$20k market cap
     (speed, buyers, creator buy/sell, first-block bundle, holder concentration, buy sizes...).
  3. Re-labels coins from DexScreener: boomer = peak >= $300k and not a fake cap (mcap/liquidity > 50).
  4. Tests every signal on older coins, checks it on newer coins (out-of-sample), and writes
     cloud_data/REPORT.md with a VERDICT line: PROMISING only if a rule beats break-even out-of-sample
     with enough boomers behind it.
Read-only: never trades.
"""
import argparse
import datetime as dt
import json
import os
import statistics as st
import sys
import time

import requests

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import boomer_study as B  # noqa: E402

OUT = os.path.join(HERE, "cloud_data")
STUDIES = os.path.join(OUT, "studies.jsonl")
LABELS = os.path.join(OUT, "labels.json")
REPORT = os.path.join(OUT, "REPORT.md")
GT = "https://api.geckoterminal.com/api/v2"
SOL = "So11111111111111111111111111111111111111112"
ENTRIES = (5000, 8000, 12000, 16000, 20000)


def log(*a):
    print(time.strftime("%H:%M:%S"), *a, flush=True)


def gt_get(path, **params):
    for i in range(6):
        try:
            r = requests.get(GT + path, params=params, timeout=25, headers={"Accept": "application/json"})
            if r.status_code == 429:
                time.sleep(20 + 15 * i)
                continue
            time.sleep(2.5)
            return r.json()
        except Exception:  # noqa: BLE001
            time.sleep(5)
    return {}


def sol_price():
    try:
        q = requests.get("https://lite-api.jup.ag/swap/v1/quote", timeout=15, params={
            "inputMint": SOL, "outputMint": "EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v",
            "amount": "1000000000", "slippageBps": "50"}).json()
        return int(q["outAmount"]) / 1e6
    except Exception:  # noqa: BLE001
        return None


def candidates():
    out = {}
    plans = [("pumpswap", 10), ("pump-fun", 6)]
    for dex, pages in plans:
        for sort in ("h24_volume_usd_desc", "h24_tx_count_desc"):
            for page in range(1, pages + 1):
                d = gt_get(f"/networks/solana/dexes/{dex}/pools", page=page, sort=sort)
                for p in d.get("data", []):
                    try:
                        mint = p["relationships"]["base_token"]["data"]["id"].split("_", 1)[1]
                        quote = p["relationships"]["quote_token"]["data"]["id"].split("_", 1)[1]
                    except (KeyError, IndexError):
                        continue
                    if not mint.endswith("pump") or quote != SOL:
                        continue
                    a = p["attributes"]
                    prev = out.get(mint)
                    rec = {"dex": dex, "pool_created": a.get("pool_created_at"),
                           "fdv": float(a.get("fdv_usd") or 0), "name": a.get("name")}
                    if not prev or dex == "pumpswap":
                        out[mint] = rec
        log(f"candidates after {dex}: {len(out)}")
    return out


def load_studies():
    rows = {}
    if os.path.exists(STUDIES):
        for line in open(STUDIES, encoding="utf-8"):
            try:
                r = json.loads(line)
                rows[r["mint"]] = r
            except (ValueError, KeyError):
                pass
    return rows


def relabel(studies):
    labels = json.load(open(LABELS)) if os.path.exists(LABELS) else {}
    now = time.time()
    mints = [m for m, r in studies.items() if "error" not in r and now - r.get("launch_ts", now) < 10 * 86400]
    s = requests.Session()
    for i in range(0, len(mints), 30):
        chunk = mints[i:i + 30]
        try:
            pairs = s.get("https://api.dexscreener.com/tokens/v1/solana/" + ",".join(chunk), timeout=20).json()
        except Exception:  # noqa: BLE001
            continue
        best = {}
        for p in pairs or []:
            m = p.get("baseToken", {}).get("address")
            cap = p.get("marketCap") or p.get("fdv") or 0
            liq = (p.get("liquidity") or {}).get("usd") or 0
            if m in chunk and liq >= best.get(m, (0, 0))[1]:
                best[m] = (cap, liq)
        for m in chunk:
            r = studies[m]
            lab = labels.setdefault(m, {"max_seen_usd": 0, "fake": False})
            curve_peak = (r.get("max_mcap_sol_seen") or 0) * (r.get("sol_usd") or 0)
            lab["max_seen_usd"] = max(lab["max_seen_usd"], curve_peak)
            if m in best:
                cap, liq = best[m]
                if liq and cap / liq > 50:
                    lab["fake"] = True
                else:
                    lab["max_seen_usd"] = max(lab["max_seen_usd"], cap)
            lab["checked"] = now
        time.sleep(1.1)
    json.dump(labels, open(LABELS, "w"), indent=0)
    return labels


FEATS = ["secs", "trades", "buys", "sells", "uniq_buyers", "dev_buy_sol", "top1_pct", "top5_pct", "top10_pct",
         "first_slot_buys", "first_slot_sol", "avg_buy_sol", "median_buy_sol", "max_buy_sol", "sell_ratio",
         "volume_sol", "dev_sold"]


def rule_stats(rows, feat, op, v):
    sub = [r for r in rows if r[feat] is not None and (r[feat] <= v if op == "<=" else r[feat] >= v)]
    hits = sum(r["boomer"] for r in sub)
    return len(sub), hits


def report(studies, labels, entry=12000, boomer_usd=300000, min_age_h=12):
    now = time.time()
    rows = []
    for m, r in studies.items():
        snap = (r.get("at") or {}).get(str(entry))
        lab = labels.get(m)
        if not snap or not lab or now - r.get("launch_ts", now) < min_age_h * 3600:
            continue
        row = {k: (float(snap[k]) if snap.get(k) is not None else None) for k in FEATS}
        row["boomer"] = int(lab["max_seen_usd"] >= boomer_usd and not lab["fake"])
        row["boomer_1m"] = int(lab["max_seen_usd"] >= 1e6 and not lab["fake"])
        row["launch_ts"] = r["launch_ts"]
        rows.append(row)
    rows.sort(key=lambda x: x["launch_ts"])
    lines = [f"# Boomer research report", "",
             f"_Updated {dt.datetime.now(dt.timezone.utc):%Y-%m-%d %H:%M} UTC_", "",
             f"- Coins studied: **{len(studies)}** (errors: {sum('error' in r for r in studies.values())})",
             f"- Crossed ${entry:,} and old enough to label (≥{min_age_h}h): **{len(rows)}**",
             f"- Boomers (≥${boomer_usd:,}, not fake): **{sum(r['boomer'] for r in rows)}** · "
             f"$1M+: **{sum(r['boomer_1m'] for r in rows)}**"]
    verdict = "NOT YET — not enough data"
    if len(rows) >= 40 and sum(r["boomer"] for r in rows) >= 5:
        cut = int(len(rows) * 0.6)
        train, test = rows[:cut], rows[cut:]
        base_tr = sum(r["boomer"] for r in train) / len(train)
        base_te = sum(r["boomer"] for r in test) / len(test) if test else 0
        payoff = boomer_usd / entry * 0.5           # assume you capture half the move on a boomer
        breakeven = 1 / payoff
        lines += ["", f"- Base boomer rate at ${entry:,}: train {100 * base_tr:.1f}% · test {100 * base_te:.1f}%",
                  f"- Break-even hit rate (capturing half of a ${boomer_usd:,} move ≈ {payoff:.1f}x): "
                  f"**{100 * breakeven:.1f}%**", "",
                  "| Rule (chosen on older coins) | Train: coins / boomers / hit | Test (newer, unseen): coins / boomers / hit | Beats break-even on test? |",
                  "|---|---|---|---|"]
        best_ok = None
        for f in FEATS:
            vals = sorted({r[f] for r in train if r[f] is not None})
            best = None
            for v in vals:
                for op in ("<=", ">="):
                    n, h = rule_stats(train, f, op, v)
                    if n < max(10, 0.15 * len(train)):
                        continue
                    lift = (h / n) / base_tr if base_tr else 0
                    if not best or lift > best[0]:
                        best = (lift, op, v, n, h)
            if not best:
                continue
            _, op, v, n, h = best
            tn, th = rule_stats(test, f, op, v)
            thit = th / tn if tn else 0
            ok = tn >= 20 and th >= 3 and thit >= 1.25 * breakeven
            lines.append(f"| {f} {op} {v:g} | {n} / {h} / {100 * h / n:.1f}% | {tn} / {th} / {100 * thit:.1f}% | "
                         f"{'✅' if ok else '—'} |")
            if ok and (not best_ok or thit > best_ok[1]):
                best_ok = (f"{f} {op} {v:g}", thit, tn, th)
        total_boomers = sum(r["boomer"] for r in rows)
        if best_ok and total_boomers >= 30:
            verdict = (f"PROMISING — rule `{best_ok[0]}` hit {100 * best_ok[1]:.1f}% on {best_ok[2]} unseen coins "
                       f"({best_ok[3]} boomers) vs break-even {100 * breakeven:.1f}%")
        elif best_ok:
            verdict = f"EARLY SIGN — `{best_ok[0]}` beats break-even on test, but only {total_boomers} boomers so far (need 30)"
        else:
            verdict = "NO EDGE YET — no rule beats break-even on unseen coins"
    lines += ["", f"## VERDICT: {verdict}", ""]
    open(REPORT, "w").write("\n".join(lines))
    log("REPORT:", verdict)
    return verdict


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--minutes", type=float, default=40)
    ap.add_argument("--rps", type=float, default=3)
    ap.add_argument("--max-txs", type=int, default=900)
    ap.add_argument("--rpc", default="https://api.mainnet-beta.solana.com")
    a = ap.parse_args()
    deadline = time.time() + a.minutes * 60
    os.makedirs(OUT, exist_ok=True)
    sol_usd = sol_price() or 57.0
    log(f"SOL ≈ ${sol_usd:.2f}")
    studies = load_studies()
    cands = candidates()
    todo = [m for m in cands if m not in studies]
    todo.sort(key=lambda m: (cands[m]["dex"] != "pumpswap", -cands[m]["fdv"]))
    log(f"{len(todo)} new coins to study (already studied: {len(studies)})")
    rpc = B.Rpc(a.rpc, a.rps)
    thr = {str(e): e / sol_usd for e in ENTRIES}
    n = 0
    for mint in todo:
        if time.time() > deadline - 8 * 60:
            break
        t = time.time()
        try:
            row = B.study(rpc, mint, thr, a.max_txs)
        except Exception as e:  # noqa: BLE001
            row = {"mint": mint, "error": repr(e)[:200]}
        if row.get("curve_txs_total", 0) > 20000:
            row["note"] = "very old/busy curve; launch may be incomplete"
        row.update({"sol_usd": sol_usd, "gt": cands[mint], "studied_at": time.time()})
        with open(STUDIES, "a", encoding="utf-8") as f:
            f.write(json.dumps(row) + "\n")
        studies[mint] = row
        n += 1
        log(f"studied {mint[:8]}… {cands[mint]['name']} ({time.time() - t:.0f}s) "
            f"{'ERR ' + row['error'] if 'error' in row else 'crossed ' + ','.join(sorted(row['at'], key=int))}")
    log(f"studied this run: {n}")
    labels = relabel(studies)
    report(studies, labels)


if __name__ == "__main__":
    main()
