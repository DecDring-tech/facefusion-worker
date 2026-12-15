"""All-in test of lead 2: heavy first-block buying -> buy at graduation, TP 3x, stop -50%, 16h limit.

Instead of a weighted sample, this checks EVERY resolved graduate (cloud_data/graduates.jsonl):
  scan:     page each coin's bonding-curve history, find its launch slot, sum the SOL bought in that slot
            (cheap: only transactions in the launch slot are opened)        -> cloud_data/lead2_scan.jsonl
  paths:    minute candles (canonical pump.fun pool) for every qualifying coin -> cloud_data/paths/
  evaluate: the rule on ALL qualifying coins (no weights), plus stress tests: nearby thresholds, other exits,
            5% / 10% slippage, day-by-day, top-3 trades removed            -> cloud_data/LEAD2_REPORT.md
Run:  python lead2_test.py scan --minutes 9 | paths --minutes 7 | evaluate
"""
import argparse
import json
import os
import statistics as st
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import boomer_study as B  # noqa: E402
import cloud_harvest as H  # noqa: E402
import paths_backtest as P  # noqa: E402
from solders.pubkey import Pubkey  # noqa: E402

SCAN = os.path.join(H.OUT, "lead2_scan.jsonl")
REPORT = os.path.join(H.OUT, "LEAD2_REPORT.md")
THRESH = 21.8568
UNSEEN_BEFORE = 1796564400   # 2026-12-06 13:40 UTC: coins before this were never used to choose the rule


def load_scan():
    import glob
    out = {}
    for path in [SCAN] + sorted(glob.glob(os.path.join(H.OUT, "lead2_scan_*.jsonl"))):
        if not os.path.exists(path):
            continue
        for line in open(path):
                try:
                    r = json.loads(line)
                    if r.get("error") in ("tx fetch failed", "rpc failed"):
                        continue                                  # retry later
                    out[r["mint"]] = r
                except ValueError:
                    pass
    return out


def scan_one(rpc, mint, grad_ts, max_pages=300):
    curve, _ = Pubkey.find_program_address([b"bonding-curve", bytes(Pubkey.from_string(mint))], B.PUMP)
    sigs, before, pages = [], None, 0
    while pages < max_pages:
        p = {"limit": 1000}
        if before:
            p["before"] = before
        r = rpc("getSignaturesForAddress", [str(curve), p])
        pages += 1
        if r is None:
            return {"mint": mint, "error": "rpc failed"}
        if not r:
            break
        sigs += r
        before = r[-1]["signature"]
        if len(r) < 1000:
            break
    ok = [x for x in sigs[::-1] if not x.get("err") and x.get("blockTime")]
    if not ok:
        return {"mint": mint, "error": "no curve txs"}
    launch_slot, launch_ts = ok[0]["slot"], ok[0]["blockTime"]
    first = [x for x in ok if x["slot"] == launch_slot]
    pre = [x for x in ok if x["blockTime"] <= grad_ts]
    row = {"mint": mint, "grad_ts": grad_ts, "launch_ts": launch_ts, "secs_to_grad": grad_ts - launch_ts,
           "curve_txs_to_grad": len(pre), "first_slot_txs": len(first), "complete_history": pages < max_pages}
    sol, dev, creator, fails = 0.0, 0.0, None, 0
    for x in first[:40]:
        tx = rpc("getTransaction", [x["signature"], {"encoding": "json", "maxSupportedTransactionVersion": 1}])
        if not tx:
            fails += 1
            continue
        for e in B.trade_events(tx):
            if e["mint"] != mint:
                continue
            if creator is None:
                creator = e["user"]
                if abs((e["vs"] - e["sol"] * 1e9) - 30e9) > 3e9:
                    row["skip"] = "non-SOL quote"
            if e["buy"]:
                sol += e["sol"]
                if e["user"] == creator:
                    dev += e["sol"]
    if fails and fails >= len(first[:40]) / 2:
        return {"mint": mint, "error": "tx fetch failed"}
    row.update({"first_slot_sol": sol, "dev_buy_sol": dev})
    return row


def scan(minutes, rps):
    grads = {}
    for r in H.load_grads().values():
        for m in r["mints"]:
            grads[m] = r["ts"]
    done = load_scan()
    todo = sorted((m for m in grads if m not in done and time.time() - grads[m] > 600),   # launch-block data is final right away
                  key=lambda m: grads[m])
    rpc = B.Rpc("https://api.mainnet-beta.solana.com", rps, extra=())   # PublicNode lacks old history: skip it
    deadline = time.time() + minutes * 60
    n = q = 0
    for m in todo:
        if time.time() > deadline:
            break
        try:
            row = scan_one(rpc, m, grads[m])
        except Exception as e:  # noqa: BLE001
            row = {"mint": m, "error": repr(e)[:120]}
        with open(SCAN, "a") as f:
            f.write(json.dumps(row) + "\n")
        n += 1
        q += int(row.get("first_slot_sol", 0) >= THRESH)
    H.log(f"lead2 scan: {n} coins this run ({q} qualify); scanned total {len(load_scan())}, "
          f"{len(todo) - n} left (of {len(grads)} graduates)")


def qualifying(scan_rows, thresh=THRESH):
    return {m: r for m, r in scan_rows.items()
            if "error" not in r and not r.get("skip") and r.get("first_slot_sol", 0) >= thresh
            and r.get("dev_buy_sol", 0) < 50 and r.get("secs_to_grad", 0) <= 7 * 86400}


def paths(minutes, scope="all"):
    """Keeps going until the deadline, re-reading the scan so it keeps up with a scan/backfill running alongside."""
    deadline = time.time() + minutes * 60
    n, left = 0, 0
    os.makedirs(P.PATHS, exist_ok=True)
    while time.time() < deadline:
        rows = load_scan()
        q = qualifying(rows, thresh=15)          # a wider band so nearby thresholds (15-30) can be stress-tested
        # price paths need ~16.7h of candles after graduation, so only collect once a coin is 17h old
        todo = [m for m in q if time.time() - q[m]["grad_ts"] > 17 * 3600 and P._needs_path(m)
                and (scope == "all" or (scope == "old") == (q[m]["grad_ts"] < UNSEEN_BEFORE))]
        # new coins first (newest first); older coins in a fixed RANDOM order, so whatever gets priced is a fair
        # spread across every day rather than only the most recent days
        import hashlib
        todo.sort(key=lambda m: (0, -q[m]["grad_ts"]) if q[m]["grad_ts"] >= UNSEEN_BEFORE
                  else (1, hashlib.sha1(m.encode()).hexdigest()))
        left = len(todo)
        if not todo:
            time.sleep(20)
            continue
        for m in todo[:20]:
            if time.time() > deadline:
                break
            pool = P.canonical_pool(m)
            g = q[m]["grad_ts"]
            # older coins: prices in SOL (the SOL/$ rate moved over the weeks; graduation is always ~411 SOL cap)
            unit = "sol" if g < UNSEEN_BEFORE else "usd"
            d = H.gt_get(f"/networks/solana/pools/{pool}/ohlcv/minute", aggregate=1, limit=1000,
                         currency="token" if unit == "sol" else "usd", before_timestamp=int(g) + 1000 * 60)
            if not d:
                continue                              # rate-limited: try this coin again later, don't store a blank
            candles = ((d.get("data") or {}).get("attributes") or {}).get("ohlcv_list") or []
            candles = sorted(c for c in candles if c[0] >= g - 120)
            json.dump({"mint": m, "grad_ts": g, "pool": pool, "candles": candles, "unit": unit},
                      open(os.path.join(P.PATHS, m + ".json"), "w"))
            n += 1
            left -= 1
    H.log(f"lead2 paths: {n} collected ({left} left)")


def evaluate():
    rows = load_scan()
    sol_usd = 57.0
    entry_px = H.GRAD_MCAP_SOL * sol_usd / 1e9

    def results(thresh, tp, stop, tmax, slip):
        old = P.SLIP
        P.SLIP = slip
        out = []
        for m, r in qualifying(rows, thresh).items():
            f = os.path.join(P.PATHS, m + ".json")
            if not os.path.exists(f):
                continue
            p = json.load(open(f))
            if not p.get("pool") or len(p["candles"]) < 5:
                continue
            x = P.simulate(p["candles"], tp, stop, None, tmax,
                           entry_px=H.GRAD_MCAP_SOL / 1e9 if p.get("unit") == "sol" else entry_px)
            if x is not None:
                out.append((r["grad_ts"], x, m))
        P.SLIP = old
        return sorted(out)

    def line(label, res):
        if not res:
            return f"| {label} | 0 | — | — | — | — |"
        xs = [x for _, x, _ in res]
        avg = st.mean(xs) - 1
        wo3 = (st.mean(sorted(xs)[:-3]) - 1) if len(xs) > 5 else float("nan")
        win = sum(x > 1 for x in xs) / len(xs)
        half = len(res) // 2
        a1 = st.mean(xs[:half]) - 1 if half else float("nan")
        a2 = st.mean(xs[half:]) - 1 if half else float("nan")
        return (f"| {label} | {len(xs)} | {100 * avg:+.1f}% | {100 * wo3:+.1f}% | {100 * win:.0f}% | "
                f"{100 * a1:+.1f}% / {100 * a2:+.1f}% |")

    scanned = sum(1 for r in rows.values() if "error" not in r)
    base = results(THRESH, [(3, 1.0)], 0.5, 960, 0.03)
    lines = ["# Lead 2 — all-in test (every graduate checked, no sampling)", "",
             f"_Updated {time.strftime('%Y-%m-%d %H:%M', time.gmtime())} UTC_", "",
             f"- Graduates scanned: **{scanned}** · qualifying (≥ {THRESH:.1f} SOL in launch block, not scripted): "
             f"**{len(qualifying(rows))}** · with price paths: **{len(base)}**",
             "- Rule: buy at graduation (never below first real trade), TP 3×, stop −50%, exit after 16h. "
             "Costs: 1.25% fee + slippage per side.", "",
             "| Test | Trades | Avg return/trade | Without top 3 trades | Win rate | First half / second half |",
             "|---|---|---|---|---|---|",
             line("**Main rule (3% slippage)**", base),
             line("Slippage 5%", results(THRESH, [(3, 1.0)], 0.5, 960, 0.05)),
             line("Slippage 10%", results(THRESH, [(3, 1.0)], 0.5, 960, 0.10)),
             line("Threshold 15 SOL", results(15, [(3, 1.0)], 0.5, 960, 0.03)),
             line("Threshold 18 SOL", results(18, [(3, 1.0)], 0.5, 960, 0.03)),
             line("Threshold 25 SOL", results(25, [(3, 1.0)], 0.5, 960, 0.03)),
             line("Threshold 30 SOL", results(30, [(3, 1.0)], 0.5, 960, 0.03)),
             line("TP 2× stop −50%", results(THRESH, [(2, 1.0)], 0.5, 960, 0.03)),
             line("TP 4× stop −50%", results(THRESH, [(4, 1.0)], 0.5, 960, 0.03)),
             line("TP 3× stop −30%", results(THRESH, [(3, 1.0)], 0.7, 960, 0.03)),
             line("TP 3× stop −60%", results(THRESH, [(3, 1.0)], 0.4, 960, 0.03)),
             line("TP 3× 6h limit", results(THRESH, [(3, 1.0)], 0.5, 360, 0.03))]
    # day by day
    by_day = {}
    for ts, x, _ in base:
        by_day.setdefault(time.strftime("%Y-%m-%d", time.gmtime(ts)), []).append(x)
    lines += ["", "## Day by day (main rule)", "", "| Day (graduation, UTC) | Trades | Avg return/trade |", "|---|---|---|"]
    for d in sorted(by_day):
        lines.append(f"| {d} | {len(by_day[d])} | {100 * (st.mean(by_day[d]) - 1):+.1f}% |")
    # forward test: ONLY coins that graduated after the rule was chosen (2026-12-14 05:30 UTC)
    FWD = 1797226200
    fwd = [x for ts, x, _ in base if ts >= FWD]
    lines += ["", "## Forward test — new coins only (graduated after 2026-12-14 05:30 UTC)", "",
              f"- Trades: **{len(fwd)}** (need 40) · average return per trade: "
              f"**{'—' if not fwd else f'{100 * (st.mean(fwd) - 1):+.1f}%'}** · "
              f"win rate: {'—' if not fwd else f'{100 * sum(x > 1 for x in fwd) / len(fwd):.0f}%'}",
              f"- New coins checked so far: {sum(1 for r in rows.values() if r.get('grad_ts', 0) >= FWD)}; "
              f"fit the pattern: {sum(1 for r in qualifying(rows, THRESH).values() if r['grad_ts'] >= FWD)} "
              f"(each is priced once it is 17h old)"]
    if len(fwd) >= 40:
        fa = st.mean(fwd) - 1
        lines += ["", "## FORWARD VERDICT: " + ("PASSED" if fa > 0.10 else ("FAILED" if fa <= 0 else "INCONCLUSIVE")) +
                  f" — {len(fwd)} new coins, {100 * fa:+.1f}% per trade"]
    # honesty check: coins that fit but could not be scored (no price data / already >3x at the first price)
    unscored = 0
    for m, r in qualifying(rows, THRESH).items():
        f = os.path.join(P.PATHS, m + ".json")
        if os.path.exists(f) and m not in {mm for _, _, mm in base}:
            unscored += 1
    if base:
        wc = [x for _, x, _ in base] + [0.48] * unscored
        lines += ["", f"- Worst case: counting the {unscored} coins that fit but could not be priced as full stop-losses, "
                      f"the main rule averages **{100 * (st.mean(wc) - 1):+.1f}%** per trade over {len(wc)} trades."]
    # unseen older coins: graduated BEFORE the period used to choose the rule -> an honest test available now
    uns = [x for ts, x, _ in base if ts < UNSEEN_BEFORE]
    lines += ["", "## Older-coins test — coins never used to choose the rule (graduated before 2026-12-06 13:40 UTC)", ""]
    if uns:
        ua = st.mean(uns) - 1
        uw = (st.mean(sorted(uns)[:-3]) - 1) if len(uns) > 5 else float("nan")
        uday = {}
        for ts, x, _ in base:
            if ts < UNSEEN_BEFORE:
                uday.setdefault(time.strftime("%Y-%m-%d", time.gmtime(ts)), []).append(x)
        lines += [f"- Trades: **{len(uns)}** · average per trade: **{100 * ua:+.1f}%** · without best 3: {100 * uw:+.1f}% · "
                  f"win rate: {100 * sum(x > 1 for x in uns) / len(uns):.0f}%",
                  "- Days: " + ", ".join(f"{d[5:]} {100 * (st.mean(v) - 1):+.0f}% ({len(v)})" for d, v in sorted(uday.items()))]
        if len(uns) >= 100:
            lines += ["", "## OLDER-COINS VERDICT: " + ("PASSED" if ua > 0.10 and uw > 0.05 else
                                                       ("FAILED" if ua <= 0 else "INCONCLUSIVE")) +
                      f" — {len(uns)} unseen coins, {100 * ua:+.1f}% per trade"]
    else:
        lines += ["- Trades: **0** so far"]
    xs = [x for ts, x, _ in base if ts >= UNSEEN_BEFORE]
    passed = (len(xs) >= 150 and st.mean(xs) - 1 > 0.10 and len(xs) > 5 and st.mean(sorted(xs)[:-3]) - 1 > 0.05
              and all(st.mean(v) - 1 > -0.05 for v in by_day.values() if len(v) >= 10))
    lines += ["", "## VERDICT: " + ("PASSES ALL-IN TEST — " if passed else "NOT PROVEN — ") +
              (f"{len(xs)} trades, {100 * (st.mean(xs) - 1):+.1f}%/trade" if xs else "no trades yet") +
              (" (needs ≥150 trades, > +10%/trade, > +5% without top 3, no losing day with ≥10 trades)"
               if not passed else ""), ""]
    open(REPORT, "w").write("\n".join(lines))
    H.log("LEAD2:", lines[-2])


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["scan", "paths", "evaluate"])
    ap.add_argument("--minutes", type=float, default=9)
    ap.add_argument("--rps", type=float, default=6)
    ap.add_argument("--scope", choices=["all", "new", "old"], default="all",
                    help="paths: only newer coins, only older (pre-rule) coins, or all")
    a = ap.parse_args()
    {"scan": lambda: scan(a.minutes, a.rps), "paths": lambda: paths(a.minutes, a.scope), "evaluate": evaluate}[a.cmd]()
