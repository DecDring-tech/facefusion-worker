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
    import glob
    rows = {}
    for path in [STUDIES] + sorted(glob.glob(os.path.join(OUT, "studies_w*.jsonl"))):
        if not os.path.exists(path):
            continue
        for line in open(path, encoding="utf-8"):
            try:
                r = json.loads(line)
                if r.get("error") in RETRYABLE and r["mint"] not in rows:
                    continue                    # rate-limited before: study it again
                if r.get("error") in RETRYABLE and "error" not in rows.get(r["mint"], {"error": 1}):
                    continue                    # keep an earlier successful study
                rows[r["mint"]] = r
            except (ValueError, KeyError):
                pass
    return rows


RETRYABLE = {"tx fetch failed", "no trade events decoded"}
WORKER = None   # (i, n) when running as one of several parallel study workers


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
                if (liq and cap / liq > 30) or liq < 20000:
                    lab["fake"] = True
                else:
                    lab["max_seen_usd"] = max(lab["max_seen_usd"], cap)
            lab["checked"] = now
        time.sleep(1.1)
    json.dump(labels, open(LABELS, "w"), indent=0)
    return labels


MIGRATION_AUTH = "39azUYFWPz3VHgKCf3VChUwbpURdCHRxjWVowf5jUJjg"   # pump.fun graduation (Migrate) signer ⏳
GRAD_INDEX = os.path.join(OUT, "grad_index.json")
GRADS = os.path.join(OUT, "graduates.jsonl")


def index_graduations(rpc, days, deadline):
    """Page the migration account's history back `days` days; store non-failed signatures."""
    st_ = json.load(open(GRAD_INDEX)) if os.path.exists(GRAD_INDEX) else {"sigs": {}, "oldest": None, "done": False}
    # 1) pick up NEW graduations since the last run (page from newest until we meet known signatures)
    if st_["sigs"]:
        before, added = None, 0
        while time.time() < deadline:
            p = {"limit": 1000}
            if before:
                p["before"] = before
            res = rpc("getSignaturesForAddress", [MIGRATION_AUTH, p])
            if not res:
                break
            known_hit = False
            for x in res:
                if x["signature"] in st_["sigs"]:
                    known_hit = True
                    continue
                if not x.get("err") and x.get("blockTime"):
                    st_["sigs"][x["signature"]] = x["blockTime"]
                    added += 1
            before = res[-1]["signature"]
            if known_hit or len(res) < 1000:
                break
        log(f"new migration txs since last run: {added}")
        json.dump(st_, open(GRAD_INDEX, "w"))
    cutoff = time.time() - days * 86400
    oldest_ts = min(st_["sigs"].values()) if st_["sigs"] else None
    if st_["done"] and oldest_ts is not None and oldest_ts > cutoff + 3600:
        st_["done"] = False                     # window was widened: keep paging further back
    if st_["done"]:
        return st_
    before = st_["oldest"]
    while time.time() < deadline:
        p = {"limit": 1000}
        if before:
            p["before"] = before
        res = rpc("getSignaturesForAddress", [MIGRATION_AUTH, p])
        if not res:
            break
        for x in res:
            if not x.get("err") and x.get("blockTime"):
                st_["sigs"][x["signature"]] = x["blockTime"]
        before = res[-1]["signature"]
        st_["oldest"] = before
        if res[-1].get("blockTime", 0) < cutoff or len(res) < 1000:
            st_["done"] = True
            break
    json.dump(st_, open(GRAD_INDEX, "w"))
    log(f"graduation index: {len(st_['sigs'])} migration txs, complete={st_['done']}")
    return st_


def load_grads():
    """Main graduates file plus any worker files (graduates_<tag>.jsonl written by a parallel backfill worker)."""
    import glob
    g = {}
    for path in [GRADS] + sorted(glob.glob(os.path.join(OUT, "graduates_*.jsonl"))):
        if not os.path.exists(path):
            continue
        for line in open(path, encoding="utf-8"):
            try:
                r = json.loads(line)
                g[r["sig"]] = r
            except (ValueError, KeyError):
                pass
    return g


def resolve_graduates(rpc, index, deadline, days=None):
    """Fetch each migration tx once to learn which coin graduated (only within the last `days`)."""
    done = load_grads()
    cutoff = time.time() - days * 86400 if days else 0
    window = {k: v for k, v in index["sigs"].items() if v >= cutoff}
    # oldest first: older coins have had time to boom or die, so they can be labelled now
    todo = [s_ for s_ in sorted(window, key=lambda k: window[k]) if s_ not in done]
    n = 0
    for sig in todo:
        if time.time() > deadline:
            break
        tx = rpc("getTransaction", [sig, {"encoding": "json", "maxSupportedTransactionVersion": 1}])
        mints = []
        if tx:
            mints = sorted({b["mint"] for b in (tx["meta"].get("postTokenBalances") or [])
                            if b["mint"].endswith("pump")})
        rec = {"sig": sig, "ts": index["sigs"][sig], "mints": mints}
        with open(GRADS, "a", encoding="utf-8") as f:
            f.write(json.dumps(rec) + "\n")
        done[sig] = rec
        n += 1
    mints = {m: r["ts"] for r in done.values() for m in r["mints"] if r["ts"] >= cutoff}
    log(f"resolved {n} migration txs this run; known graduates: {len(mints)} "
        f"({len(todo) - n} txs left in window)")
    return mints


def label_mints(mints_ts, labels, deadline=None):
    """DexScreener current cap/liquidity for every graduate (boomer = >= $300k genuine).
    Young coins are re-checked every 6h, coins older than 2 days every 24h; stops at `deadline`."""
    s = requests.Session()
    now = time.time()

    def due(m):
        age = now - mints_ts[m]
        every = 6 * 3600 if age < 2 * 86400 else 24 * 3600
        return now - labels.get(m, {}).get("checked", 0) > every
    todo = sorted((m for m in mints_ts if due(m)), key=lambda m: -mints_ts[m])   # newest first
    for i in range(0, len(todo), 30):
        if deadline and time.time() > deadline:
            break
        chunk = todo[i:i + 30]
        try:
            pairs = s.get("https://api.dexscreener.com/tokens/v1/solana/" + ",".join(chunk), timeout=20).json()
        except Exception:  # noqa: BLE001
            continue
        best = {}
        for p in pairs or []:
            m = p.get("baseToken", {}).get("address")
            cap = p.get("marketCap") or p.get("fdv") or 0
            liq = (p.get("liquidity") or {}).get("usd") or 0
            if m in chunk and liq >= best.get(m, (0, 0, None, 0))[1]:
                best[m] = (cap, liq, p.get("pairAddress"), (p.get("volume") or {}).get("h24") or 0)
        for m in chunk:
            lab = labels.setdefault(m, {"max_seen_usd": 0, "fake": False})
            if m in best:
                cap, liq, pair, vol = best[m]
                lab["pair"], lab["liq"], lab["vol24"] = pair, liq, vol
                if (liq and cap / liq > 30) or liq < 20000:
                    lab["fake_now"] = True
                else:
                    lab["max_seen_usd"] = max(lab["max_seen_usd"], cap)
                lab["fake"] = bool(liq and cap / liq > 30 and liq > 0)
            lab["checked"] = time.time()
            lab["graduated_ts"] = mints_ts[m]
        time.sleep(1.1)
    json.dump(labels, open(LABELS, "w"), indent=0)
    return labels


def peak_labels(labels, deadline, max_calls=60):
    """Peak market cap from GeckoTerminal hourly candles, so coins that ran and then crashed still count.
    Only checks coins that plausibly ran (some liquidity or volume left) and haven't been checked in 24h."""
    cands = [m for m, l in labels.items() if l.get("pair") and not l.get("fake")
             and time.time() - l.get("peak_checked", 0) > 86400
             and (l.get("liq", 0) >= 5000 or l.get("vol24", 0) >= 20000)]
    cands.sort(key=lambda m: -(labels[m].get("vol24", 0)))
    n = 0
    for m in cands[:max_calls]:
        if time.time() > deadline:
            break
        lab = labels[m]
        d = gt_get(f"/networks/solana/pools/{lab['pair']}/ohlcv/hour", aggregate=4, limit=1000, currency="usd")
        candles = ((d.get("data") or {}).get("attributes") or {}).get("ohlcv_list") or []
        if candles:
            hi = max(c[2] for c in candles)
            lab["peak_usd"] = hi * 1e9                       # pump.fun supply = 1B
            lab["max_seen_usd"] = max(lab["max_seen_usd"], lab["peak_usd"])
        lab["peak_checked"] = time.time()
        n += 1
    json.dump(labels, open(LABELS, "w"), indent=0)
    log(f"peak check: {n} coins via GeckoTerminal ({len(cands) - n} candidates left)")
    return labels


FEATS = ["secs", "trades", "buys", "sells", "uniq_buyers", "dev_buy_sol", "top1_pct", "top5_pct", "top10_pct",
         "first_slot_buys", "first_slot_sol", "avg_buy_sol", "median_buy_sol", "max_buy_sol", "sell_ratio",
         "volume_sol", "dev_sold"]


LITE_FEATS = ["secs_to_grad", "curve_txs_to_grad", "txs_per_min", "early_secs", "early_uniq_buyers",
              "early_sell_ratio", "early_top1_pct", "early_top5_pct", "early_mcap_sol", "dev_buy_sol",
              "dev_sold_early", "first_slot_buys", "first_slot_sol", "early_avg_buy_sol", "early_max_buy_sol",
              "launch_hour_utc"]
GRAD_MCAP_SOL = 411.0     # pump.fun curve completes at ~411 SOL market cap ⏳


def build_lite_rows(studies, labels, boomer_usd, min_age_h, grads_total):
    now = time.time()
    rows = []
    for m, r in studies.items():
        lite, lab = r.get("lite"), labels.get(m)
        if not lite or not lab or now - r.get("grad_ts", now) < min_age_h * 3600:
            continue
        row = {k: (float(lite[k]) if lite.get(k) is not None else None) for k in LITE_FEATS}
        scripted = (lite.get("secs_to_grad", 999) <= 5 and lite.get("early_top1_pct", 0) >= 50) or \
            lite.get("dev_buy_sol", 0) >= 50
        if scripted:            # creator bought the whole curve: engineered fake-cap template, never a real boomer
            continue
        row["boomer"] = int(lab["max_seen_usd"] >= boomer_usd and not lab["fake"])
        row["launch_ts"] = r["grad_ts"]
        rows.append(row)
    rows.sort(key=lambda x: x["launch_ts"])
    b_lab, d_lab = grads_total
    d_studied = sum(1 for r in rows if not r["boomer"])
    b_studied = sum(1 for r in rows if r["boomer"])
    for r in rows:
        r["w"] = (d_lab / d_studied if d_studied else 1.0) if not r["boomer"] else \
                 (b_lab / b_studied if b_studied else 1.0)
    return rows


def rule_stats(rows, feat, op, v):
    """Weighted (coins, boomers) for rows matching the rule. Duds carry weight = duds they represent."""
    sub = [r for r in rows if r[feat] is not None and (r[feat] <= v if op == "<=" else r[feat] >= v)]
    return sum(r["w"] for r in sub), sum(r["w"] for r in sub if r["boomer"]), len(sub)


def build_rows(studies, labels, entry, boomer_usd, min_age_h, grads_total=None):
    now = time.time()
    rows = []
    for m, r in studies.items():
        snap = (r.get("at") or {}).get(str(entry))
        lab = labels.get(m)
        if not snap or not lab or now - r.get("launch_ts", now) < min_age_h * 3600:
            continue
        if grads_total is not None and r.get("source") != "history":
            continue
        row = {k: (float(snap[k]) if snap.get(k) is not None else None) for k in FEATS}
        row["boomer"] = int(lab["max_seen_usd"] >= boomer_usd and not lab["fake"])
        row["launch_ts"] = r["launch_ts"]
        rows.append(row)
    rows.sort(key=lambda x: x["launch_ts"])
    # weights: in history mode, duds were sampled; each studied dud stands for several real ones
    for r in rows:
        r["w"] = 1.0
    if grads_total:
        b_lab, d_lab = grads_total
        d_studied = sum(1 for r in rows if not r["boomer"])
        if d_studied:
            for r in rows:
                if not r["boomer"]:
                    r["w"] = d_lab / d_studied
    return rows


def evaluate(rows, entry, boomer_usd, feats=None, entry_label=None):
    feats = feats or FEATS
    entry_label = entry_label or f"${entry:,}"
    lines, best_ok = [], None
    n_boom = sum(r["boomer"] for r in rows)
    wsum = sum(r["w"] for r in rows)
    if len(rows) < 40 or n_boom < 5:
        return lines + [f"Not enough data at {entry_label} yet ({len(rows)} coins, {n_boom} boomers).", ""], None
    cut = int(len(rows) * 0.6)
    train, test = rows[:cut], rows[cut:]
    base_tr = sum(r["w"] for r in train if r["boomer"]) / sum(r["w"] for r in train)
    base_te = sum(r["w"] for r in test if r["boomer"]) / max(sum(r["w"] for r in test), 1e-9)
    payoff = boomer_usd / entry * 0.5
    breakeven = 1 / payoff
    lines += [f"### Entry {entry_label}", "",
              f"- Studied coins: {len(rows)} ({n_boom} boomers); represents ~{wsum:,.0f} real coins",
              f"- Base boomer rate: older coins {100 * base_tr:.2f}% · newer coins {100 * base_te:.2f}%",
              f"- Break-even hit rate (capturing half of a ${boomer_usd:,} move ≈ {payoff:.1f}x): **{100 * breakeven:.1f}%**",
              "", "| Rule (picked on older coins) | Older: hit rate (boomers) | Newer, unseen: hit rate (boomers / coins) | Beats break-even on unseen? |",
              "|---|---|---|---|"]
    for f in feats:
        vals = sorted({r[f] for r in train if r[f] is not None})
        best = None
        for v in vals:
            for op in ("<=", ">="):
                w, h, n = rule_stats(train, f, op, v)
                if n < 10 or w < 0.1 * sum(r["w"] for r in train) or h < 2:
                    continue
                lift = (h / w) / base_tr if base_tr else 0
                if not best or lift > best[0]:
                    best = (lift, op, v, w, h)
        if not best:
            continue
        _, op, v, w, h = best
        tw, th, tn = rule_stats(test, f, op, v)
        thit = th / tw if tw else 0
        tb = sum(1 for r in test if r["boomer"] and r[f] is not None and (r[f] <= v if op == "<=" else r[f] >= v))
        ok = tn >= 20 and tb >= 3 and thit >= 1.25 * breakeven
        lines.append(f"| {f} {op} {v:g} | {100 * h / w:.2f}% ({int(h)}) | {100 * thit:.2f}% ({tb} / {tn}) | "
                     f"{'✅' if ok else '—'} |")
        if ok and (not best_ok or thit > best_ok[1]):
            best_ok = (f"{f} {op} {v:g}", thit, tn, tb, breakeven, entry_label)
    return lines + [""], best_ok


def report(studies, labels, boomer_usd=300000, min_age_h=12, grads_total=None, sol_usd=57.0,
           history_complete=False):
    lines = ["# Boomer research report", "",
             f"_Updated {dt.datetime.now(dt.timezone.utc):%Y-%m-%d %H:%M} UTC_", "",
             f"- Coins studied: **{len(studies)}** (errors: {sum('error' in r for r in studies.values())})",
             f"- History mode: {'graduates — ' + str(grads_total[0]) + ' boomers / ' + str(grads_total[1]) + ' duds labelled' if grads_total else 'off'}",
             f"- Boomer = peak ≥ ${boomer_usd:,} with real liquidity (fake caps excluded)",
             f"- History pass: {'COMPLETE' if history_complete else 'in progress'}", ""]
    best = None
    if grads_total:
        rows = build_lite_rows(studies, labels, boomer_usd, min_age_h, grads_total)
        grad_usd = GRAD_MCAP_SOL * sol_usd
        l, ok = evaluate(rows, grad_usd, boomer_usd, LITE_FEATS, f"at graduation (≈${grad_usd:,.0f})")
        lines += l
        if ok and sum(r["boomer"] for r in rows) >= 30:
            best = ok
    for entry in (12000, 20000):
        rows = build_rows(studies, labels, entry, boomer_usd, min_age_h, grads_total)
        l, ok = evaluate(rows, entry, boomer_usd)
        lines += l
        total_boom = sum(r["boomer"] for r in rows)
        if ok and total_boom >= 30 and (not best or ok[1] / ok[4] > best[1] / best[4]):
            best = ok
    if best:
        verdict = (f"PROMISING — entry {best[5]}, rule `{best[0]}` hit {100 * best[1]:.1f}% on {best[2]} unseen "
                   f"coins ({best[3]} boomers) vs break-even {100 * best[4]:.1f}%")
    elif any("✅" in x for x in lines):
        verdict = "EARLY SIGN — a rule beats break-even on unseen coins, but fewer than 30 boomers behind it yet"
    else:
        verdict = "NO EDGE YET — no rule beats break-even on unseen coins (or not enough data)"
    lines += [f"## VERDICT: {verdict}", ""]
    open(REPORT, "w").write("\n".join(lines))
    log("REPORT:", verdict)
    return verdict


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--minutes", type=float, default=40)
    ap.add_argument("--rps", type=float, default=5)
    ap.add_argument("--resolve-minutes", type=float, default=None)
    ap.add_argument("--worker", default=None, help="i/n: study only this slice, write studies_w<i>.jsonl")
    ap.add_argument("--no-report", action="store_true")
    ap.add_argument("--dud-sample", type=int, default=300)
    ap.add_argument("--peak-minutes", type=float, default=2.5)
    ap.add_argument("--early-txs", type=int, default=20)
    ap.add_argument("--max-txs", type=int, default=900)
    ap.add_argument("--history-days", type=float, default=7)
    ap.add_argument("--duds-per-boomer", type=float, default=3)
    ap.add_argument("--rpc", default="https://api.mainnet-beta.solana.com")
    a = ap.parse_args()
    deadline = time.time() + a.minutes * 60
    os.makedirs(OUT, exist_ok=True)
    sol_usd = sol_price() or 57.0
    log(f"SOL ≈ ${sol_usd:.2f}")
    rpc = B.Rpc(a.rpc, a.rps)
    thr = {str(e): e / sol_usd for e in ENTRIES}
    studies = load_studies()
    labels = json.load(open(LABELS)) if os.path.exists(LABELS) else {}

    # 1) historical graduates: index -> resolve coin -> label
    index = index_graduations(rpc, a.history_days, deadline - 2 * 60)
    rmin = a.resolve_minutes if a.resolve_minutes is not None else a.minutes * 0.45
    grads = resolve_graduates(rpc, index, min(deadline - 2 * 60, time.time() + rmin * 60), a.history_days)
    labels = label_mints(grads, labels, deadline=time.time() + 2.5 * 60)
    if a.peak_minutes > 0:
        labels = peak_labels(labels, min(deadline - 60, time.time() + a.peak_minutes * 60))
    old = {m: ts for m, ts in grads.items() if time.time() - ts > 12 * 3600}
    boomers = [m for m in old if labels.get(m, {}).get("max_seen_usd", 0) >= 3e5 and not labels[m].get("fake")]
    duds = [m for m in old if m not in boomers and not labels.get(m, {}).get("fake")]
    log(f"labelled graduates (>12h old): {len(boomers)} boomers, {len(duds)} duds")

    # 2) study queue: every boomer, plus a random sample of duds
    import hashlib
    duds.sort(key=lambda m: hashlib.sha1(m.encode()).hexdigest())   # stable random sample as the list grows
    dud_sample = duds[:max(a.dud_sample, int(len(boomers) * a.duds_per_boomer))]
    # forward test: study EVERY graduate after the lead rule was chosen (not a sample)
    FWD_START = 1797206400
    fwd = [m for m in duds if grads.get(m, 0) >= FWD_START and m not in dud_sample]
    dud_sample = dud_sample + fwd
    queue = [m for m in boomers if m not in studies] + [m for m in dud_sample if m not in studies]
    out_path = STUDIES
    if a.worker:
        wi, wn = (int(x) for x in a.worker.split("/"))
        queue = [m for k, m in enumerate(queue) if k % wn == wi]
        out_path = os.path.join(OUT, f"studies_w{wi}.jsonl")
    log(f"study queue: {len(queue)} (boomers first)")

    # 3) if history is exhausted, add fresh coins from GeckoTerminal
    if not queue and time.time() < deadline - 12 * 60:
        cands = candidates()
        queue = [m for m in cands if m not in studies]
    n = 0
    for mint in queue:
        if time.time() > deadline - 1.5 * 60:
            break
        t = time.time()
        try:
            row = B.lite_study(rpc, mint, grads[mint], early_txs=a.early_txs) if mint in grads \
                else B.study(rpc, mint, thr, a.max_txs)
        except Exception as e:  # noqa: BLE001
            row = {"mint": mint, "error": repr(e)[:200]}
        row.update({"sol_usd": sol_usd, "studied_at": time.time(),
                    "source": "history" if mint in grads else "live"})
        with open(out_path, "a", encoding="utf-8") as f:
            f.write(json.dumps(row) + "\n")
        studies[mint] = row
        n += 1
        log(f"studied {mint[:8]}… ({time.time() - t:.0f}s) "
            f"{'ERR ' + row['error'] if 'error' in row else ('SKIP ' + row['skip'] if 'skip' in row else ('lite ok' if 'lite' in row else 'crossed ' + ','.join(sorted(row['at'], key=int))))}")
    log(f"studied this run: {n}")
    labels = relabel(studies) if not grads else labels
    if a.no_report:
        return
    cutoff = time.time() - a.history_days * 86400
    known = load_grads()
    unresolved = sum(1 for k, v in index["sigs"].items() if v >= cutoff and k not in known)
    remaining = [m for m in boomers + dud_sample if m not in studies]
    complete = bool(index.get("done")) and unresolved == 0 and not remaining
    log(f"history: unresolved migration txs {unresolved}, unstudied labelled graduates {len(remaining)}")
    report(studies, labels, grads_total=(len(boomers), len(duds)) if grads else None, sol_usd=sol_usd,
           history_complete=complete)


if __name__ == "__main__":
    main()
