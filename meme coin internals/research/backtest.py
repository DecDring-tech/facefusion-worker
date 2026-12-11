"""Backtester: replays strategies over recorded launches (data/research/tokens.jsonl).

Realism choices (all conservative on purpose):
  - You DECIDE at `decision_at` seconds using only what was visible then.
  - You are FILLED at the next recorded sample (≈3–15s later), on the real curve,
    with fees + priority fee + an extra adverse slippage haircut.
  - Exits happen at sampled prices, so gaps/rugs between samples hurt you, as in reality.
  - After graduation, value follows the DEX market cap (DexScreener samples).
  - Tuning is done on the EARLIEST part of the data; results are then checked on
    the LATER part (out-of-sample), which the tuning never saw.

Run:  python backtest.py [--train 0.6] [--buy 0.05]
"""
import argparse
import itertools
import json
import math
import os
import random
import statistics as st

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(os.path.dirname(HERE), "data", "research", "tokens.jsonl")

FEE = 0.0175          # pump fee + PumpPortal fee per side (approx) ⏳
PRIO = 0.0005         # SOL priority fee per transaction ⏳
SLIP = 0.03           # extra adverse slippage on each fill (latency, competing bots)
LAMPORTS = 1e9

EXITS = {
    "default":  {"ladder": [(2, .5), (5, .25), (20, .15)], "stop": .5, "trail": .4, "arm": 2, "time": (600, 1.3)},
    "scalp15":  {"ladder": [(1.5, 1.0)], "stop": .7, "trail": None, "arm": 99, "time": (180, 1.0)},
    "fast2x":   {"ladder": [(2, 1.0)], "stop": .6, "trail": None, "arm": 99, "time": (300, 1.0)},
    "initride": {"ladder": [(2, .5)], "stop": .5, "trail": .5, "arm": 2, "time": (900, 1.2)},
    "moon":     {"ladder": [(3, .25), (10, .25)], "stop": .4, "trail": .6, "arm": 3, "time": (1200, 1.0)},
    "hold":     {"ladder": [], "stop": 0, "trail": None, "arm": 99, "time": None},
}
DECISIONS = [5, 10, 20, 30, 60]


def load():
    toks = []
    with open(DATA, encoding="utf-8") as f:
        for line in f:
            try:
                toks.append(json.loads(line))
            except ValueError:
                pass
    toks.sort(key=lambda t: t["t0"])
    return toks


def mc_sol(vs, vt):
    return (vs / LAMPORTS) / (vt / 1e6) * 1e9


def tokens_for(vs, vt, sol):
    net = sol * (1 - FEE) * (1 - SLIP) * LAMPORTS
    return vt - vs * vt / (vs + net)


def sol_for(vs, vt, tok):
    gross = (vs - vs * vt / (vt + tok)) / LAMPORTS
    return max(gross * (1 - FEE) * (1 - SLIP), 0)


def sample_at(t, off):
    for s in t["samples"]:
        if s[1] >= off:
            return s
    return None


def simulate(t, decision, ex, buy):
    """Returns (pnl_sol, multiple_realised, peak) or None if no fill possible."""
    dec = sample_at(t, decision)
    if not dec or dec[4]:
        return None
    fill = None
    for s in t["samples"]:
        if s[1] > dec[1]:
            fill = s
            break
    if not fill or fill[4]:
        return None
    tok0 = tokens_for(fill[2], fill[3], buy)
    if tok0 <= 0:
        return None
    cost = buy + PRIO
    entry_px = cost / tok0
    fill_mc_sol = mc_sol(fill[2], fill[3])
    fill_spot = fill[2] / fill[3] / LAMPORTS        # SOL per raw token at fill (spot)
    sol_usd = t.get("sol_usd") or 150
    left, banked, peak, rungs = tok0, 0.0, 1.0, set()

    def sell(frac_of_orig=None, all_=False, value=None):
        nonlocal left, banked
        amt = left if all_ else min(left, tok0 * frac_of_orig)
        if amt <= 0:
            return
        banked += max(value * (amt / left) - PRIO, 0)
        left -= amt

    path = [(s[1], s[2], s[3], s[4]) for s in t["samples"] if s[1] > fill[1]]
    pts = []
    for off, vs, vt, comp in path:
        if comp:
            break
        pts.append((off, "curve", vs, vt))
    if t.get("graduated_at"):
        for off, cap, liq in t.get("dex", []):
            pts.append((off, "dex", cap, liq))
    for off, kind, a, b in pts:
        if left <= tok0 * 1e-3:
            break
        if kind == "curve":
            value = sol_for(a, b, left)
        else:
            if not a:
                continue
            px_mult = a / (fill_mc_sol * sol_usd)          # DEX price relative to fill price
            value = left * fill_spot * px_mult * (1 - FEE) * (1 - SLIP)
        mult = (value / left) / entry_px if left else 0
        peak = max(peak, mult)
        if ex["stop"] and mult <= ex["stop"]:
            sell(all_=True, value=value)
            break
        for i, (at, frac) in enumerate(ex["ladder"]):
            if i not in rungs and mult >= at:
                rungs.add(i)
                sell(frac, value=value)
                value = value * (left / (left + tok0 * frac)) if left else 0
        if left <= tok0 * 1e-3:
            break
        if ex["trail"] and peak >= ex["arm"] and mult <= peak * (1 - ex["trail"]):
            sell(all_=True, value=value)
            break
        if ex["time"] and off >= ex["time"][0] and mult < ex["time"][1]:
            sell(all_=True, value=value)
            break
    if left > tok0 * 1e-3:     # end of data: exit at last known value
        last = pts[-1] if pts else None
        if last:
            if last[1] == "curve":
                v = sol_for(last[2], last[3], left)
            else:
                v = left * fill_spot * (last[2] / (fill_mc_sol * sol_usd)) * (1 - FEE) * (1 - SLIP)
            banked += max(v - PRIO, 0)
    return banked - cost, banked / cost, peak


def features(t, decision):
    c = t["create"]
    dec = sample_at(t, decision)
    if not dec:
        return None
    mc0 = c.get("marketCapSol") or mc_sol(c["vSolInBondingCurve"] * LAMPORTS, c["vTokensInBondingCurve"] * 1e6)
    txs = None
    for at in (60, 30, 10):
        if at <= decision and t["txs"].get(str(at)) is not None:
            txs = t["txs"][str(at)]
            break
    return {"dev_sol": c.get("solAmount") or 0, "dev_pct": 100 * (c.get("initialBuy") or 0) / 1e9,
            "mayhem": bool(c.get("is_mayhem_mode")), "growth": 100 * (mc_sol(dec[2], dec[3]) / mc0 - 1),
            "txs": txs, "complete": dec[4]}


def summarise(results):
    if not results:
        return {"n": 0}
    pnl = [r[0] for r in results]
    xs = [r[1] for r in results]
    best = max(pnl)
    return {"n": len(pnl), "pnl": sum(pnl), "per_trade": sum(pnl) / len(pnl),
            "win": sum(p > 0 for p in pnl) / len(pnl), "median_x": st.median(xs),
            "best": best, "pnl_wo_best": sum(pnl) - best,
            "graduated_peak_ge10": sum(r[2] >= 10 for r in results)}


def bootstrap_ci(pnls, n=2000, seed=7):
    if len(pnls) < 5:
        return (float("nan"), float("nan"))
    rnd = random.Random(seed)
    means = sorted(sum(rnd.choice(pnls) for _ in pnls) / len(pnls) for _ in range(n))
    return means[int(.05 * n)], means[int(.95 * n)]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--train", type=float, default=0.6)
    ap.add_argument("--buy", type=float, default=0.05)
    ap.add_argument("--min-trades", type=int, default=12)
    a = ap.parse_args()
    toks = load()
    cut = int(len(toks) * a.train)
    train, test = toks[:cut], toks[cut:]
    span_h = (toks[-1]["t0"] - toks[0]["t0"]) / 3600 if len(toks) > 1 else 0
    print(f"Tokens: {len(toks)} over {span_h:.2f}h | train {len(train)} | test {len(test)} | buy {a.buy} SOL")
    grads = sum(1 for t in toks if t.get("graduated_at"))
    print(f"Graduated during tracking: {grads} ({100 * grads / max(len(toks), 1):.2f}%)")
    caps = [max([d[1] for d in t.get("dex", [])] or [0]) for t in toks]
    print(f"Reached ≥$100k mcap: {sum(c >= 1e5 for c in caps)} · ≥$1M: {sum(c >= 1e6 for c in caps)}")

    # precompute simulations: (token idx, decision, exit) -> result
    sims, feats = {}, {}
    for i, t in enumerate(toks):
        for d in DECISIONS:
            feats[(i, d)] = features(t, d)
            for name, ex in EXITS.items():
                sims[(i, d, name)] = simulate(t, d, ex, a.buy)

    grid = {
        "decision": DECISIONS,
        "gmin": [-100, 0, 10, 25, 50, 100],
        "gmax": [50, 100, 200, 400, 10_000],
        "txmin": [0, 10, 20, 40, 80],
        "devmax": [0.5, 1.5, 5, 1e9],
        "exit": list(EXITS),
    }
    keys = list(grid)
    rows = []
    for combo in itertools.product(*grid.values()):
        p = dict(zip(keys, combo))
        if p["gmin"] >= p["gmax"]:
            continue

        def run(idxs):
            out = []
            for i in idxs:
                f = feats[(i, p["decision"])]
                if not f or f["complete"] or f["mayhem"] or f["dev_sol"] > p["devmax"]:
                    continue
                if not (p["gmin"] <= f["growth"] <= p["gmax"]):
                    continue
                if p["txmin"] and (f["txs"] is None or f["txs"] < p["txmin"]):
                    continue
                r = sims[(i, p["decision"], p["exit"])]
                if r:
                    out.append(r)
            return out
        tr = run(range(cut))
        if len(tr) < a.min_trades:
            continue
        te = run(range(cut, len(toks)))
        rows.append((p, summarise(tr), summarise(te), te))

    rows.sort(key=lambda r: r[1]["per_trade"], reverse=True)
    print(f"\nConfigs evaluated: {len(rows)} (with ≥{a.min_trades} training trades)")
    pos_train = sum(1 for r in rows if r[1]["per_trade"] > 0)
    pos_test = sum(1 for r in rows if r[2].get("n", 0) and r[2]["per_trade"] > 0)
    print(f"Profitable in TRAIN: {pos_train}/{len(rows)} · profitable in TEST: {pos_test}/{len(rows)}")

    def fmt(s):
        if not s.get("n"):
            return "n=0"
        return (f"n={s['n']:>4} pnl={s['pnl']:+.3f} per={s['per_trade']:+.4f} win={100 * s['win']:4.1f}% "
                f"medx={s['median_x']:.2f} best={s['best']:+.3f} w/o_best={s['pnl_wo_best']:+.3f}")
    print("\nTop 15 by TRAIN profit per trade → how they did on unseen TEST data")
    for p, tr, te, te_raw in rows[:15]:
        lo, hi = bootstrap_ci([r[0] for r in te_raw])
        print(f"{p}\n   TRAIN {fmt(tr)}\n   TEST  {fmt(te)}  90%CI per-trade [{lo:+.4f},{hi:+.4f}]")

    # baselines
    print("\nBaselines on ALL data (no filters, decision at 10s):")
    for name in EXITS:
        res = [sims[(i, 10, name)] for i in range(len(toks)) if sims[(i, 10, name)]]
        print(f"  {name:9s} {fmt(summarise(res))}")
    json.dump([{"params": p, "train": tr, "test": te} for p, tr, te, _ in rows[:50]],
              open(os.path.join(os.path.dirname(DATA), "backtest_top50.json"), "w"), indent=1, default=str)


if __name__ == "__main__":
    main()
