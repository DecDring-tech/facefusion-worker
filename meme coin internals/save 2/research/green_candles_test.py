"""SAVE 2 — "just catch green candles" test, on every graduate's minute candles.

Rule family: after N green candles in a row (each closing at least MINUP above its open), buy at the NEXT
candle's open; sell at the next candle's open after the first red candle closes (or after MAXHOLD minutes).
Strict: decisions only on closed candles; fills at the next traded minute's open; 1.25% fee + 3% slippage
each way. The first minute after graduation is skipped (it contains the graduation jump).
Only the first WINDOW hours after graduation are traded. Three gates by graduation time
(TRAIN oldest 50% / CHECK next 25% / FINAL newest 25%); all must average > 0.
"""
import glob
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
COST = 0.0125 + 0.03


def load():
    coins = []
    for f in glob.glob(os.path.join(HERE, "data", "paths", "*.json")):
        try:
            p = json.load(open(f))
        except (ValueError, OSError):
            continue
        c = p.get("candles") or []
        if len(c) > 5 and p.get("grad_ts"):
            coins.append((p["grad_ts"], c[1:]))
    coins.sort(key=lambda x: x[0])
    return coins


def run(candles, n, minup, maxhold, window_h):
    end = candles[0][0] + window_h * 3600
    out, i, streak = [], 0, 0
    while i < len(candles) - 1:
        t, o, h, l, c, v = candles[i]
        if t > end:
            break
        streak = streak + 1 if (o > 0 and c >= o * (1 + minup)) else 0
        if streak >= n:
            entry = candles[i + 1][1] * (1 + COST)
            j = i + 1
            while j < len(candles) - 1:
                tj, oj, hj, lj, cj, vj = candles[j]
                if cj < oj or (j - (i + 1)) + 1 >= maxhold:
                    break
                j += 1
            exit_px = candles[j + 1][1] if j + 1 < len(candles) else candles[j][4]
            out.append(exit_px * (1 - COST) / entry - 1)
            i, streak = j + 1, 0
            continue
        i += 1
    return out


def main():
    coins = load()
    n = len(coins)
    a, b = n // 2, (3 * n) // 4
    gates = {"TRAIN": coins[:a], "CHECK": coins[a:b], "FINAL": coins[b:]}
    print(f"coins: {n}")
    rows = []
    for N in (1, 2, 3, 4):
        for minup in (0.0, 0.05, 0.10, 0.20):
            for maxhold in (1, 3, 10, 60):
                for window in (1, 6, 24):
                    res = {}
                    for g, gc in gates.items():
                        r = []
                        for _, cd in gc:
                            r += run(cd, N, minup, maxhold, window)
                        res[g] = (len(r), sum(r) / len(r) if r else 0.0, sum(x > 0 for x in r))
                    ok = all(v[0] >= 50 and v[1] > 0 for v in res.values())
                    rows.append((ok, N, minup, maxhold, window, res))
    passed = [r for r in rows if r[0]]
    print(f"rules tested: {len(rows)}  passed all three gates: {len(passed)}")
    best = sorted(rows, key=lambda r: min(v[1] for v in r[5].values()), reverse=True)[:10]
    for ok, N, minup, maxhold, window, res in best:
        s = "  ".join(f"{k} n={v[0]} avg={100 * v[1]:+.1f}% win={100 * v[2] / max(v[0], 1):.0f}%"
                      for k, v in res.items())
        print(f"{'PASS' if ok else '    '} {N} green (each +{int(minup * 100)}%), hold<= {maxhold}m, "
              f"first {window}h: {s}")


if __name__ == "__main__":
    main()
