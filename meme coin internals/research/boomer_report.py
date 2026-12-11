"""Boomer report: which early signals make a coin more likely to become a boomer?

1. Labels every recorded coin (data/research/tokens.jsonl) older than --min-age-hours:
   boomer = peak market cap >= --boomer-usd (default $300k), excluding fake caps
   (market cap / liquidity > --fake-ratio). Peak = max of what the recorder saw and every
   DexScreener check so far (kept in labels.json, so re-running keeps improving the labels).
2. Takes the coins that crossed the entry market cap (--entry, default $12k).
3. For each early signal, finds the rule that most raises the boomer rate ("lift") and shows
   whether that would beat the break-even hit rate for buying at entry.

Run any time:  python boomer_report.py [--entry 12000] [--boomer-usd 300000]
With few boomers the numbers are noise. The report says so.
"""
import argparse
import json
import os
import statistics as st
import time

import requests

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(os.path.dirname(HERE), "data", "research")
TOKENS = os.path.join(DATA, "tokens.jsonl")
LABELS = os.path.join(DATA, "labels.json")


def load_tokens():
    out = {}
    if not os.path.exists(TOKENS):
        return out
    for line in open(TOKENS, encoding="utf-8"):
        try:
            t = json.loads(line)
            out[t["mint"]] = t
        except (ValueError, KeyError):
            pass
    return out


def mc_sol(vs, vt):
    return (vs / 1e9) / (vt / 1e6) * 1e9


def tracked_peak_usd(t):
    sol = t.get("sol_usd") or 0
    peak = max((mc_sol(s[2], s[3]) for s in t.get("samples", []) if s[3]), default=0) * sol
    dex = [(d[1], d[2]) for d in t.get("dex", []) if d[2] and d[1] / d[2] <= 50]
    return max([peak] + [c for c, _ in dex])


def refresh_labels(tokens, min_age_h, fake_ratio):
    labels = json.load(open(LABELS)) if os.path.exists(LABELS) else {}
    now = time.time()
    due = [m for m, t in tokens.items() if now - t["t0"] >= min_age_h * 3600]
    s = requests.Session()
    for i in range(0, len(due), 30):
        chunk = due[i:i + 30]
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
            lab = labels.setdefault(m, {"max_seen_usd": 0, "fake": False, "checks": 0})
            lab["checks"] += 1
            lab["max_seen_usd"] = max(lab["max_seen_usd"], tracked_peak_usd(tokens[m]))
            if m in best:
                cap, liq = best[m]
                if liq and cap / liq > fake_ratio:
                    lab["fake"] = True
                else:
                    lab["max_seen_usd"] = max(lab["max_seen_usd"], cap)
            lab["last_check"] = now
        time.sleep(1.1)
    json.dump(labels, open(LABELS, "w"), indent=0)
    return labels


def entry_features(t, entry):
    """Features visible when the coin first crossed `entry` USD (None if it never did)."""
    c = t["create"]
    snap = (t.get("entry") or {}).get(str(int(entry)))
    sol = t.get("sol_usd") or 0
    if not snap:
        if not sol:
            return None
        for s in t.get("samples", []):
            if s[3] and mc_sol(s[2], s[3]) * sol >= entry and not s[4]:
                snap = {"secs": s[0]}
                break
    if not snap:
        return None
    f = {"secs_to_entry": snap["secs"],
         "dev_buy_sol": c.get("solAmount") or 0,
         "dev_pct": 100 * (c.get("initialBuy") or 0) / 1e9,
         "txs_at_10s": t.get("txs", {}).get("10"),
         "txs_at_30s": t.get("txs", {}).get("30"),
         "txs_at_60s": t.get("txs", {}).get("60"),
         "txs_at_entry": snap.get("txs"),
         "top1_pct": snap.get("top1_pct"),
         "top10_pct": snap.get("top10_pct"),
         "name_len": len(c.get("name") or ""),
         "has_socials_uri": 1 if c.get("uri") else 0}
    if f["txs_at_entry"] and snap["secs"]:
        f["txs_per_min_to_entry"] = 60 * f["txs_at_entry"] / max(snap["secs"], 1)
    return f


def best_rule(rows, feat, base):
    vals = sorted({r[feat] for r in rows if r[feat] is not None})
    best = None
    for v in vals[1:-1] if len(vals) > 2 else vals:
        for op in ("<=", ">="):
            sub = [r for r in rows if r[feat] is not None and (r[feat] <= v if op == "<=" else r[feat] >= v)]
            if len(sub) < max(10, 0.1 * len(rows)):
                continue
            hit = sum(r["boomer"] for r in sub) / len(sub)
            lift = hit / base if base else 0
            if not best or lift > best[0]:
                best = (lift, f"{feat} {op} {v:g}", len(sub), hit)
    return best


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--entry", type=float, default=12000)
    ap.add_argument("--boomer-usd", type=float, default=300000)
    ap.add_argument("--min-age-hours", type=float, default=6)
    ap.add_argument("--fake-ratio", type=float, default=50)
    ap.add_argument("--exit-multiple", type=float, default=0.5,
                    help="fraction of the boomer target you realistically capture (0.5 = half)")
    a = ap.parse_args()

    tokens = load_tokens()
    labels = refresh_labels(tokens, a.min_age_hours, a.fake_ratio)
    rows = []
    for m, t in tokens.items():
        lab = labels.get(m)
        if not lab:
            continue
        f = entry_features(t, a.entry)
        if not f:
            continue
        f["boomer"] = int(lab["max_seen_usd"] >= a.boomer_usd and not lab["fake"])
        f["fake"] = lab["fake"]
        rows.append(f)

    n_all = len(tokens)
    n_lab = sum(1 for m in tokens if m in labels)
    boomers = sum(r["boomer"] for r in rows)
    print(f"Recorded coins: {n_all} | old enough to label (>= {a.min_age_hours}h): {n_lab}")
    print(f"Crossed ${a.entry:,.0f}: {len(rows)} | boomers (>= ${a.boomer_usd:,.0f}, not fake): {boomers}"
          f" | fake-cap flagged: {sum(r['fake'] for r in rows)}")
    if not rows:
        print("Not enough labelled data yet. Let the recorder run longer (coins need to be >= "
              f"{a.min_age_hours}h old to label).")
        return
    base = boomers / len(rows)
    payoff = a.boomer_usd / a.entry * a.exit_multiple
    breakeven = 1 / payoff
    print(f"Base boomer rate at entry: {100 * base:.2f}% | payoff if caught ≈ {payoff:.0f}x "
          f"→ break-even hit rate ≈ {100 * breakeven:.2f}% (needs lift ≥ {breakeven / base:.1f}x)"
          if base else "No boomers yet among coins that crossed the entry.")
    if boomers < 20:
        print(f"⚠️  Only {boomers} boomers so far — every result below is mostly noise until ~20–50.")

    feats = [k for k in rows[0] if k not in ("boomer", "fake")]
    print("\nSignal                    median(boomers)  median(others)   best rule (lift, coins, hit rate)")
    for k in feats:
        b = [r[k] for r in rows if r["boomer"] and r[k] is not None]
        o = [r[k] for r in rows if not r["boomer"] and r[k] is not None]
        rule = best_rule(rows, k, base) if base else None
        rs = f"{rule[1]}  lift {rule[0]:.2f}x  n={rule[2]}  hit {100 * rule[3]:.1f}%" if rule else "—"
        print(f"{k:24s} {st.median(b) if b else float('nan'):>14.2f} {st.median(o) if o else float('nan'):>15.2f}   {rs}")
    print("\nLift = how many times more often boomers appear when the rule is true. A rule only helps if its "
          "hit rate beats the break-even above, on enough coins, and keeps working on new days.")


if __name__ == "__main__":
    main()
