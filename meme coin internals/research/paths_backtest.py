"""Price-path backtest: buy pump.fun coins at graduation, simulate real exits on minute candles.

1. collect: for every studied graduate (cloud_data/studies*.jsonl) with a DexScreener pool address
   (cloud_data/labels.json), fetch ~16h of 1-minute candles starting at graduation from GeckoTerminal
   (official free API, rate-limited) -> cloud_data/paths/<mint>.json. Resumable.
2. backtest: entry = first candle close after graduation (+ fees + slippage). Exits on candle high/low:
   take-profit ladders, stop-loss, trailing stop, time limit. When stop and target hit in the same candle,
   the STOP is assumed first (conservative). Duds sampled at a lower rate are re-weighted.
   Rules (filters on the launch features) are chosen on the OLDER 60% of coins and checked on the NEWER 40%.
   Writes cloud_data/PATHS_REPORT.md with a VERDICT line.

Run:  python paths_backtest.py collect --minutes 9
      python paths_backtest.py backtest
"""
import argparse
import glob
import hashlib
import itertools
import json
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import cloud_harvest as H  # noqa: E402

OUT = H.OUT
PATHS = os.path.join(OUT, "paths")
REPORT = os.path.join(OUT, "PATHS_REPORT.md")
FEE = 0.0125          # PumpSwap/aggregator fees per side (approx) ⏳
SLIP = 0.03           # slippage + latency per side
SCRIPTED = lambda li: (li.get("secs_to_grad", 999) <= 5 and li.get("early_top1_pct", 0) >= 50) or \
    li.get("dev_buy_sol", 0) >= 50


def canonical_pool(mint):
    """The PumpSwap pool pump.fun itself creates at graduation (scammers add junk pools for the same coin)."""
    import struct
    from solders.pubkey import Pubkey
    pump = Pubkey.from_string("6EF8rrecthR5Dkzon8Nwu78hRvfCKubJ14M5uBEwF6P")
    amm = Pubkey.from_string("pAMMBay6oceH9fJKBRHGP5D4bD4sWpmSwMn52FMfXEA")
    wsol = Pubkey.from_string("So11111111111111111111111111111111111111112")
    m = Pubkey.from_string(mint)
    auth, _ = Pubkey.find_program_address([b"pool-authority", bytes(m)], pump)
    pool, _ = Pubkey.find_program_address([b"pool", struct.pack("<H", 0), bytes(auth), bytes(m), bytes(wsol)], amm)
    return str(pool)


def _needs_path(m):
    f = os.path.join(PATHS, m + ".json")
    if not os.path.exists(f):
        return True
    try:
        return json.load(open(f)).get("pool") != canonical_pool(m)
    except Exception:  # noqa: BLE001
        return True


def studied():
    s = H.load_studies()
    return {m: r for m, r in s.items() if r.get("lite") and not SCRIPTED(r["lite"])}


def collect(minutes):
    os.makedirs(PATHS, exist_ok=True)
    labels = json.load(open(H.LABELS)) if os.path.exists(H.LABELS) else {}
    s = studied()
    todo = [m for m, r in s.items() if m in labels and time.time() - r["grad_ts"] > 17 * 3600 and _needs_path(m)]
    # boomers first so the important paths arrive early
    todo.sort(key=lambda m: -labels[m].get("max_seen_usd", 0))
    deadline = time.time() + minutes * 60
    n = 0
    for m in todo:
        if time.time() > deadline:
            break
        r, lab = s[m], labels[m]
        pool = canonical_pool(m)
        d = H.gt_get(f"/networks/solana/pools/{pool}/ohlcv/minute", aggregate=1, limit=1000,
                     currency="usd", before_timestamp=int(r["grad_ts"]) + 1000 * 60)
        candles = ((d.get("data") or {}).get("attributes") or {}).get("ohlcv_list") or []
        candles = sorted(c for c in candles if c[0] >= r["grad_ts"] - 120)
        json.dump({"mint": m, "grad_ts": r["grad_ts"], "pool": pool, "candles": candles},
                  open(os.path.join(PATHS, m + ".json"), "w"))
        n += 1
    H.log(f"paths collected this run: {n} ({len(todo) - n} left)")


def simulate(candles, tp, stop, trail, tmax_min, entry_px=None):
    """Returns realised multiple on 1 unit invested (after fees/slippage). tp: list of (multiple, fraction)."""
    if len(candles) < 2:
        return None
    base = entry_px or candles[0][4]
    if candles[0][1] > base * 3:                # already trading far above graduation: an old coin, not a fresh graduate
        return None
    if entry_px:
        base = max(base, candles[0][1])         # you can't buy below the first real trade after graduation
    entry = base * (1 + SLIP) / (1 - FEE)       # buy AT graduation price; a first-minute crash counts as a loss
    left, got, peak = 1.0, 0.0, entry
    rungs = set()
    t0 = candles[0][0]
    for c in (candles if entry_px else candles[1:]):
        ts, o, hi, lo, cl = c[0], c[1], c[2], c[3], c[4]
        if stop and lo <= entry * stop:                       # stop first (conservative); gaps fill at the open
            fill = min(entry * stop, o) if o < entry * stop else entry * stop
            got += left * fill * (1 - SLIP) * (1 - FEE) / entry
            return got
        if trail and peak >= entry * 2 and lo <= peak * (1 - trail):
            lvl = peak * (1 - trail)
            fill = o if o < lvl else lvl
            got += left * fill * (1 - SLIP) * (1 - FEE) / entry
            return got
        body_top = max(o, cl)                       # ignore one-candle wicks for profit-taking
        for i, (m, frac) in enumerate(tp):
            if i not in rungs and body_top >= entry * m:
                rungs.add(i)
                sell = min(left, frac)
                got += sell * m * (1 - SLIP) * (1 - FEE)
                left -= sell
        if left <= 1e-9:
            return got
        peak = max(peak, body_top)
        if (ts - t0) / 60 >= tmax_min:
            return got + left * cl * (1 - SLIP) * (1 - FEE) / entry
    return got + left * candles[-1][4] * (1 - SLIP) * (1 - FEE) / entry


STRATS = {
    "tp2_all_stop50":      ([(2, 1.0)], 0.5, None, 960),
    "tp3_all_stop50":      ([(3, 1.0)], 0.5, None, 960),
    "tp5_all_stop50":      ([(5, 1.0)], 0.5, None, 960),
    "tp10_all_stop50":     ([(10, 1.0)], 0.5, None, 960),
    "ladder_2_5_10_s50":   ([(2, .5), (5, .25), (10, .25)], 0.5, None, 960),
    "ladder_2_5_trail40":  ([(2, .5), (5, .25)], 0.5, 0.4, 960),
    "tp3_stop30":          ([(3, 1.0)], 0.7, None, 960),
    "tp5_stop30_6h":       ([(5, 1.0)], 0.7, None, 360),
    "hold16h_stop50":      ([], 0.5, None, 960),
    "tp2_stop30_2h":       ([(2, 1.0)], 0.7, None, 120),
}


def _match(r, flt):
    f, op, v = flt.split(" ")
    v = float(v)
    return r.get(f) is not None and (r[f] <= v if op == "<=" else r[f] >= v)


def _ev_wo_best(sub, strat):
    v = sorted([(r["res"][strat], r["w"]) for r in sub if r["res"][strat] is not None], reverse=True)[1:]
    tw = sum(w for _, w in v)
    return (sum(x * w for x, w in v) / tw - 1) if tw else -1


def backtest():
    labels = json.load(open(H.LABELS))
    s = studied()
    rows = []
    for f in glob.glob(os.path.join(PATHS, "*.json")):
        p = json.load(open(f))
        m = p["mint"]
        if m not in s or len(p["candles"]) < 5:
            continue
        lab = labels.get(m, {})
        row = dict(s[m]["lite"])
        row["mint"], row["grad_ts"], row["candles"] = m, p["grad_ts"], p["candles"]
        if not p.get("pool"):
            continue                                  # old path from a possibly-junk pool: wait for re-collection
        row["entry_px"] = H.GRAD_MCAP_SOL * (s[m].get("sol_usd") or 57.0) / 1e9
        if s[m]["lite"].get("secs_to_grad", 0) > 7 * 86400:
            continue                                  # launched long ago: not a fresh graduate
        row["boomer"] = int(lab.get("max_seen_usd", 0) >= 3e5 and not lab.get("fake"))
        rows.append(row)
    rows.sort(key=lambda r: r["grad_ts"])
    if len(rows) < 60:
        H.log(f"paths backtest: only {len(rows)} coins with paths so far")
        open(REPORT, "w").write(f"# Price-path backtest\n\nOnly {len(rows)} coins with price paths so far.\n\n"
                                "## VERDICT: NOT YET — collecting price paths\n")
        return
    # weights: duds were sampled; boomers studied fully
    b_lab = sum(1 for m, l in labels.items() if l.get("max_seen_usd", 0) >= 3e5 and not l.get("fake"))
    d_lab = sum(1 for m, l in labels.items() if l.get("graduated_ts") and not (l.get("max_seen_usd", 0) >= 3e5))
    nb, nd = sum(r["boomer"] for r in rows), sum(1 - r["boomer"] for r in rows)
    for r in rows:
        r["w"] = (b_lab / nb if nb else 1) if r["boomer"] else (d_lab / nd if nd else 1)
    for r in rows:
        r["res"] = {k: simulate(r["candles"], *v, entry_px=r.get("entry_px")) for k, v in STRATS.items()}
    cut = int(len(rows) * 0.6)
    train, test = rows[:cut], rows[cut:]

    def ev(sub, strat):
        w = [(r["w"], r["res"][strat]) for r in sub if r["res"][strat] is not None]
        tw = sum(x for x, _ in w)
        return (sum(x * y for x, y in w) / tw - 1) if tw else None, len(w)

    lines = ["# Price-path backtest — buy at graduation, minute-candle exits", "",
             f"_Updated {time.strftime('%Y-%m-%d %H:%M', time.gmtime())} UTC_", "",
             f"- Coins with price paths: **{len(rows)}** ({nb} boomers, {nd} duds; weighted to the real mix)",
             f"- Costs: {100 * FEE:.2f}% fee + {100 * SLIP:.0f}% slippage per side; stop assumed to hit before target "
             "inside a candle", "", "## All graduates (no filter)", "",
             "| Strategy | Older coins: avg return/trade | Newer coins: avg return/trade |", "|---|---|---|"]
    for k in STRATS:
        a, na = ev(train, k)
        b, nb_ = ev(test, k)
        lines.append(f"| {k} | {'—' if a is None else f'{100 * a:+.1f}%'} (n={na}) | "
                     f"{'—' if b is None else f'{100 * b:+.1f}%'} (n={nb_}) |")
    # filters: thresholds on key features, chosen on train by EV, checked on test
    feats = ["secs_to_grad", "curve_txs_to_grad", "early_uniq_buyers", "txs_per_min", "early_top1_pct",
             "first_slot_sol", "early_max_buy_sol", "early_sell_ratio", "dev_buy_sol"]
    best = []
    for f in feats:
        vals = sorted({r[f] for r in train if r.get(f) is not None})
        qs = [vals[int(len(vals) * q)] for q in (0.2, 0.4, 0.5, 0.6, 0.8)] if len(vals) > 10 else vals
        for v, op, k in itertools.product(qs, ("<=", ">="), STRATS):
            sel = lambda rr: rr.get(f) is not None and (rr[f] <= v if op == "<=" else rr[f] >= v)
            tr = [r for r in train if sel(r)]
            if len(tr) < 25:
                continue
            a, na = ev(tr, k)
            if a is None:
                continue
            te = [r for r in test if sel(r)]
            b, nb_ = ev(te, k) if te else (None, 0)
            best.append((a, f"{f} {op} {v:g}", k, na, b, nb_))
    best.sort(key=lambda x: -x[0])
    lines += ["", "## Best filter + strategy combos (picked on older coins, checked on newer)", "",
              "| Filter | Strategy | Older: avg/trade (n) | Newer, unseen: avg/trade (n) |", "|---|---|---|---|"]
    verdict = "NO EDGE — nothing profitable on unseen coins after costs"
    for a, flt, k, na, b, nb_ in best[:15]:
        lines.append(f"| {flt} | {k} | {100 * a:+.1f}% ({na}) | "
                     f"{'—' if b is None else f'{100 * b:+.1f}%'} ({nb_}) |")
        robust = False
        if b is not None and a > 0.10 and b > 0.10 and nb_ >= 30:
            sel_ = lambda rr, f_=flt: _match(rr, f_)
            robust = all(_ev_wo_best([r for r in part if sel_(r)], k) > 0 for part in (train, test))
        if robust and verdict.startswith("NO"):
            verdict = (f"PROMISING — filter `{flt}` + `{k}`: {100 * a:+.1f}%/trade on older coins, "
                       f"{100 * b:+.1f}%/trade on {nb_} unseen newer coins (after costs)")
    # forward test of the lead found on 2026-12-14: only coins that graduated AFTER the rule was picked
    FWD_START = 1797206400
    fwd = [r for r in rows if r["grad_ts"] >= FWD_START and r.get("early_uniq_buyers", 0) >= 12]
    fres = [r["res"]["tp5_stop30_6h"] for r in fwd if r["res"]["tp5_stop30_6h"] is not None]
    fa, fn = (sum(fres) / len(fres) - 1, len(fres)) if fres else (None, 0)   # every forward coin studied: no weights
    lines += ["", "## Forward test of the lead (coins graduating after 2026-12-14 00:00 UTC only)", "",
              "Rule: early unique buyers ≥ 12, buy at graduation, take profit 5×, stop −30%, exit after 6h.", "",
              f"- Trades so far: **{fn}** · average return per trade: **{'—' if fa is None else f'{100 * fa:+.1f}%'}**",
              "- Verdict threshold: ≥ 40 forward trades averaging above +10% per trade after costs."]
    # lead 2 (found 2026-12-14 05:30 after all realism fixes): heavy first-block buying, TP 3x, stop -50%
    FWD2 = 1797226200
    fwd2 = [r for r in rows if r["grad_ts"] >= FWD2 and r.get("first_slot_sol", 0) >= 21.8568]
    f2 = [r["res"]["tp3_all_stop50"] for r in fwd2 if r["res"]["tp3_all_stop50"] is not None]
    fa2, fn2 = (sum(f2) / len(f2) - 1, len(f2)) if f2 else (None, 0)
    lines += ["", "## Forward test of lead 2 (coins graduating after 2026-12-14 05:30 UTC only)", "",
              "Rule: ≥ 21.9 SOL bought in the launch block, buy at graduation (never below the first real trade), "
              "take profit 3×, stop −50%, exit after 16h.", "",
              f"- Trades so far: **{fn2}** · average return per trade: **{'—' if fa2 is None else f'{100 * fa2:+.1f}%'}**",
              "- Verdict threshold: ≥ 40 forward trades averaging above +10% per trade after costs."]
    if fa2 is not None and fn2 >= 40 and fa2 > 0.10:
        verdict = (f"CONFIRMED FORWARD — lead 2 averaged {100 * fa2:+.1f}%/trade on {fn2} coins that graduated "
                   f"after the rule was chosen")
    if fa is not None and fn >= 40 and fa > 0.10:
        verdict = (f"PROMISING — forward test: `early_uniq_buyers >= 12` + `tp5_stop30_6h` averaged "
                   f"{100 * fa:+.1f}%/trade on {fn} coins that graduated after the rule was chosen")
    lines += ["", f"## VERDICT: {verdict}", ""]
    open(REPORT, "w").write("\n".join(lines))
    H.log("PATHS REPORT:", verdict)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["collect", "backtest"])
    ap.add_argument("--minutes", type=float, default=9)
    a = ap.parse_args()
    collect(a.minutes) if a.cmd == "collect" else backtest()
