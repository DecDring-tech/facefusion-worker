"""Strategy lab: many classic intraday and swing strategies on one-minute bid/ask data, tested strictly.

Market: M1DIR env (data/<M1DIR>/*.json; default gold "m1"). Same fill rules as ict_backtest.py:
decisions on closed bars only; entries at the next bar's open at the ask (buy) / bid (sell) plus SLIP; limit/stop-entry
orders fill only when a later bar trades through; stops fill at the stop or worse on gaps; a bar touching stop and target
= loss; flat at the cut-off. Swing strategies (H1) hold positions across days: P&L from H1 closes, every position change
pays the real spread at the next M1 bar plus SLIP.
Results are shown as % of price per trade (comparable across markets) and in R for intraday trades.
Three periods by date. With this many tests, a PASS needs: positive in all three periods AND overall t-stat > 3
(the stricter bar used for multiple testing, Harvey-Liu-Zhu 2016).
"""
import math
import os
import sys
from datetime import timedelta

import ict_backtest as ib
from ict_backtest import m, resample, rng, simulate, ny_day

SLIP_FRAC = 0.00001  # extra slippage as a fraction of price per side (on top of the real spread)


def load():
    bars = ib.load()
    for i, b in enumerate(bars):
        b["i"] = i
    ib.SLIP = (bars[len(bars) // 2]["c"] * SLIP_FRAC) if bars else 0.05
    days = ib.by_day(bars)
    return bars, days


def daily_bars(bars, days):
    out = {}
    for d, idx in days.items():
        xs = [bars[i] for i in idx]
        out[d] = {"o": xs[0]["o"], "h": max(x["h"] for x in xs), "l": min(x["l"] for x in xs), "c": xs[-1]["c"]}
    return out


def atr_series(rows, n=14):
    out, prev, a = [], None, None
    for x in rows:
        tr = x["h"] - x["l"] if prev is None else max(x["h"] - x["l"], abs(x["h"] - prev), abs(x["l"] - prev))
        a = tr if a is None else (a * (n - 1) + tr) / n
        out.append(a)
        prev = x["c"]
    return out


def pct(res, px):
    return (res[1] / px) if res else None


# ---------------------------------------------------------------- intraday families (one trade a day at most)
def orb(bars, days, rng_win, trade_win, rr, exit_min, fade=False):
    out = []
    for d, idx in days.items():
        r = rng(bars, idx, *rng_win)
        if not r:
            continue
        hi, lo = r
        sel = [bars[i] for i in idx if trade_win[0] <= bars[i]["min"] < trade_win[1]]
        broke = 0
        for x in resample(sel, 5):
            ei = x["i1"] + 1
            if ei >= len(bars):
                break
            if not fade:
                if x["c"] > hi or x["c"] < lo:
                    side = 1 if x["c"] > hi else -1
                    e = bars[ei]["ao"] if side > 0 else bars[ei]["bo"]
                    stop = lo if side > 0 else hi
                    res = simulate(bars, ei, side, e, stop, e + side * rr * abs(e - stop), exit_min, False)
                    if res:
                        out.append((d, res[0], pct(res, e)))
                    break
            else:
                if not broke and (x["h"] > hi or x["l"] < lo):
                    broke = 1 if x["h"] > hi else -1
                    ext = x["h"] if broke > 0 else x["l"]
                if broke:
                    ext = max(ext, x["h"]) if broke > 0 else min(ext, x["l"])
                    if (broke > 0 and x["c"] < hi) or (broke < 0 and x["c"] > lo):
                        side = -broke
                        e = bars[ei]["ao"] if side > 0 else bars[ei]["bo"]
                        tgt = lo if side < 0 else hi
                        res = simulate(bars, ei, side, e, ext, tgt, exit_min, False)
                        if res:
                            out.append((d, res[0], pct(res, e)))
                        break
    return out


def vwap_rev(bars, days, k, start, win, exit_min):
    out = []
    for d, idx in days.items():
        sel = [bars[i] for i in idx if start <= bars[i]["min"] < exit_min]
        if len(sel) < 60:
            continue
        pv = vv = 0.0
        devs = []
        done = False
        for x in resample(sel, 5):
            typ = (x["h"] + x["l"] + x["c"]) / 3
            pv += typ
            vv += 1          # tick volume is unreliable across feeds: equal-weight bars (TWAP-style)
            vw = pv / vv
            devs.append(x["c"] - vw)
            if len(devs) < 12 or not (win[0] <= x["min"] < win[1]) or done:
                continue
            sd = math.sqrt(sum(z * z for z in devs) / len(devs)) or 1e-9
            dev = x["c"] - vw
            if abs(dev) > k * sd:
                side = -1 if dev > 0 else 1
                ei = x["i1"] + 1
                if ei >= len(bars):
                    break
                e = bars[ei]["ao"] if side > 0 else bars[ei]["bo"]
                stop = e - side * 1.5 * k * sd
                res = simulate(bars, ei, side, e, stop, vw, exit_min, False)
                if res:
                    out.append((d, res[0], pct(res, e)))
                done = True
    return out


def intraday_momentum(bars, days, sig_win, hold_win):
    out = []
    for d, idx in days.items():
        if sig_win[0] < sig_win[1]:
            a = [bars[i] for i in idx if sig_win[0] <= bars[i]["min"] < sig_win[1]]
        else:   # window wraps past midnight (e.g. 18:00 -> 08:20 NY)
            a = [bars[i] for i in idx if bars[i]["min"] >= sig_win[0]] + [bars[i] for i in idx if bars[i]["min"] < sig_win[1]]
        h = [i for i in idx if hold_win[0] <= bars[i]["min"] < hold_win[1]]
        if len(a) < 20 or len(h) < 20:
            continue
        side = 1 if a[-1]["c"] > a[0]["o"] else -1
        ei = h[0]
        e = bars[ei]["ao"] if side > 0 else bars[ei]["bo"]
        stop = e * (1 - side * 0.02)
        res = simulate(bars, ei, side, e, stop, e * (1 + side * 0.5), hold_win[1], False)
        if res:
            out.append((d, res[0], pct(res, e)))
    return out


def pd_break(bars, days, rr, cont=True):
    out = []
    keys = sorted(days)
    dly = daily_bars(bars, days)
    dl = [dly[k] for k in keys]
    at = atr_series(dl)
    for j in range(15, len(keys)):
        d, p = keys[j], dly[keys[j - 1]]
        a = at[j - 1]
        sel = [bars[i] for i in days[d] if m(3) <= bars[i]["min"] < m(12)]
        for x in resample(sel, 15):
            ei = x["i1"] + 1
            if ei >= len(bars):
                break
            up, dn = x["c"] > p["h"], x["c"] < p["l"]
            if up or dn:
                side = (1 if up else -1) * (1 if cont else -1)
                e = bars[ei]["ao"] if side > 0 else bars[ei]["bo"]
                stop = e - side * 0.5 * a
                res = simulate(bars, ei, side, e, stop, e + side * rr * 0.5 * a, m(16), False)
                if res:
                    out.append((d, res[0], pct(res, e)))
                break
    return out


def narrow_day_breakout(bars, days, kind):
    out = []
    keys = sorted(days)
    dly = daily_bars(bars, days)
    for j in range(7, len(keys)):
        y = dly[keys[j - 1]]
        rngs = [dly[keys[k]]["h"] - dly[keys[k]]["l"] for k in range(j - 7, j)]
        if kind == "NR7" and (y["h"] - y["l"]) > min(rngs) + 1e-12:
            continue
        if kind == "INSIDE":
            yy = dly[keys[j - 2]]
            if not (y["h"] < yy["h"] and y["l"] > yy["l"]):
                continue
        d = keys[j]
        for i in days[d]:
            b = bars[i]
            if b["min"] < m(0) or b["min"] >= m(14):
                continue
            if b["ah"] >= y["h"] or b["bl"] <= y["l"]:
                side = 1 if b["ah"] >= y["h"] else -1
                ei = i + 1
                if ei >= len(bars):
                    break
                e = bars[ei]["ao"] if side > 0 else bars[ei]["bo"]
                stop = y["l"] if side > 0 else y["h"]
                res = simulate(bars, ei, side, e, stop, e + side * 2 * abs(e - stop), m(16), False)
                if res:
                    out.append((d, res[0], pct(res, e)))
                break
    return out


def raschke_8020(bars, days):
    out = []
    keys = sorted(days)
    dly = daily_bars(bars, days)
    for j in range(1, len(keys)):
        y = dly[keys[j - 1]]
        r = y["h"] - y["l"]
        if r <= 0:
            continue
        side = 0
        if (y["o"] - y["l"]) / r > 0.8 and (y["c"] - y["l"]) / r < 0.2:
            side = 1           # down day closing near low -> look for failed breakdown
        elif (y["o"] - y["l"]) / r < 0.2 and (y["c"] - y["l"]) / r > 0.8:
            side = -1
        if not side:
            continue
        d = keys[j]
        below = False
        ext = None
        for i in days[d]:
            b = bars[i]
            if b["min"] >= m(14) or b["min"] < m(0):
                continue
            if side > 0:
                if b["l"] < y["l"]:
                    below = True
                    ext = min(ext or b["l"], b["l"])
                if below and b["c"] > y["l"]:
                    ei = i + 1
                    e = bars[ei]["ao"]
                    res = simulate(bars, ei, 1, e, ext, e + 2 * (e - ext), m(16), False)
                    if res:
                        out.append((d, res[0], pct(res, e)))
                    break
            else:
                if b["h"] > y["h"]:
                    below = True
                    ext = max(ext or b["h"], b["h"])
                if below and b["c"] < y["h"]:
                    ei = i + 1
                    e = bars[ei]["bo"]
                    res = simulate(bars, ei, -1, e, ext, e - 2 * (ext - e), m(16), False)
                    if res:
                        out.append((d, res[0], pct(res, e)))
                    break
    return out


def asian_bb(bars, days, k):
    out = []
    for d, idx in days.items():
        sel = [bars[i] for i in idx if bars[i]["min"] >= m(18) or bars[i]["min"] < m(2)]
        m15 = resample(sel, 15)
        closes = []
        for x in m15:
            closes.append(x["c"])
            if len(closes) < 20 or not (x["min"] >= m(19) or x["min"] < m(1)):
                continue
            w = closes[-20:]
            mu = sum(w) / 20
            sd = math.sqrt(sum((c - mu) ** 2 for c in w) / 20)
            if sd <= 0:
                continue
            if x["c"] < mu - k * sd or x["c"] > mu + k * sd:
                side = 1 if x["c"] < mu else -1
                ei = x["i1"] + 1
                if ei >= len(bars):
                    break
                e = bars[ei]["ao"] if side > 0 else bars[ei]["bo"]
                cutoff = 1440 if bars[ei]["min"] >= m(18) else m(2)
                res = simulate(bars, ei, side, e, e - side * 2 * sd, mu, cutoff, False)
                if res:
                    out.append((d, res[0], pct(res, e)))
                break
    return out


# ---------------------------------------------------------------- swing families on H1 (position series)
def h1_series(bars):
    h1 = resample(bars, 60)
    return h1


def ema(vals, n):
    out, e = [], None
    k = 2 / (n + 1)
    for v in vals:
        e = v if e is None else e + k * (v - e)
        out.append(e)
    return out


def run_positions(bars, h1, pos):
    """pos[j] = desired position after H1 bar j closes; executed at the next M1 bar open. Returns per-trade % list."""
    trades = []
    cur, entry, d0 = 0, None, None
    for j in range(len(h1) - 1):
        want = pos[j]
        if want == cur:
            continue
        ei = h1[j]["i1"] + 1
        if ei >= len(bars):
            break
        b = bars[ei]
        if cur != 0:   # close current
            exit_px = (b["bo"] - ib.SLIP) if cur > 0 else (b["ao"] + ib.SLIP)
            trades.append((d0, None, cur * (exit_px - entry) / entry))
        if want != 0:
            entry = (b["ao"] + ib.SLIP) if want > 0 else (b["bo"] - ib.SLIP)
            d0 = ny_day(b)
        cur = want
    return trades


def ema_cross(h1, f, s):
    c = [x["c"] for x in h1]
    a, b = ema(c, f), ema(c, s)
    return [0 if j < s else (1 if a[j] > b[j] else -1) for j in range(len(h1))]


def supertrend(h1, n, mult):
    at = atr_series(h1, n)
    pos, trend, up, dn = [], 1, None, None
    for j, x in enumerate(h1):
        mid = (x["h"] + x["l"]) / 2
        bu, bd = mid - mult * at[j], mid + mult * at[j]
        up = bu if up is None or h1[j - 1]["c"] < up else max(bu, up)
        dn = bd if dn is None or h1[j - 1]["c"] > dn else min(bd, dn)
        if x["c"] > dn:
            trend = 1
        elif x["c"] < up:
            trend = -1
        pos.append(trend if j > n else 0)
    return pos


def macd_cross(h1):
    c = [x["c"] for x in h1]
    mac = [a - b for a, b in zip(ema(c, 12), ema(c, 26))]
    sig = ema(mac, 9)
    return [0 if j < 35 else (1 if mac[j] > sig[j] else -1) for j in range(len(h1))]


def donchian(h1, n):
    pos, cur = [], 0
    for j in range(len(h1)):
        if j > n:
            hh = max(x["h"] for x in h1[j - n:j])
            ll = min(x["l"] for x in h1[j - n:j])
            if h1[j]["c"] > hh:
                cur = 1
            elif h1[j]["c"] < ll:
                cur = -1
        pos.append(cur)
    return pos


def rsi2(h1, lo=10, hi=90):
    c = [x["c"] for x in h1]
    e200, e5 = ema(c, 200), ema(c, 5)
    pos, cur, g, l = [], 0, 0.0, 0.0
    for j in range(len(c)):
        if j > 0:
            ch = c[j] - c[j - 1]
            g = (g * 1 + max(ch, 0)) / 2
            l = (l * 1 + max(-ch, 0)) / 2
        r = 100 if l == 0 else 100 - 100 / (1 + g / l)
        if j < 200:
            pos.append(0)
            continue
        if cur == 0:
            if c[j] > e200[j] and r < lo:
                cur = 1
            elif c[j] < e200[j] and r > hi:
                cur = -1
        elif cur > 0 and c[j] > e5[j]:
            cur = 0
        elif cur < 0 and c[j] < e5[j]:
            cur = 0
        pos.append(cur)
    return pos


def bb_squeeze(h1, n=20, look=120):
    c = [x["c"] for x in h1]
    pos, cur, bws = [], 0, []
    for j in range(len(c)):
        if j < n:
            pos.append(0)
            bws.append(None)
            continue
        w = c[j - n + 1:j + 1]
        mu = sum(w) / n
        sd = math.sqrt(sum((v - mu) ** 2 for v in w) / n)
        bw = 4 * sd / mu
        bws.append(bw)
        hist = [b for b in bws[max(0, j - look):j] if b is not None]
        squeezed = len(hist) > look // 2 and bws[j - 1] is not None and bws[j - 1] <= min(hist)
        if cur == 0 and squeezed:
            if c[j] > mu + 2 * sd:
                cur = 1
            elif c[j] < mu - 2 * sd:
                cur = -1
        elif cur > 0 and c[j] < mu:
            cur = 0
        elif cur < 0 and c[j] > mu:
            cur = 0
        pos.append(cur)
    return pos


# ---------------------------------------------------------------- report
def report(name, trades):
    trades = [t for t in trades if t[2] is not None]
    if len(trades) < 40:
        print(f"     {name:46s} n={len(trades)} (too few)")
        return 0
    trades.sort(key=lambda t: t[0])
    n = len(trades)
    P = [t[2] for t in trades]
    mean = sum(P) / n
    sd = math.sqrt(sum((x - mean) ** 2 for x in P) / n) or 1e-12
    tst = mean / (sd / math.sqrt(n))
    g = [P[:n // 2], P[n // 2:3 * n // 4], P[3 * n // 4:]]
    gm = [sum(x) / len(x) for x in g]
    win = sum(x > 0 for x in P) / n
    ok = all(x > 0 for x in gm) and tst > 3
    near = all(x > 0 for x in gm) and tst > 2
    tag = "PASS" if ok else ("near" if near else "    ")
    print(f"{tag} {name:46s} n={n:4d} win {win*100:4.1f}% avg {mean*100:+.3f}%/trade t={tst:+.2f}  "
          f"periods {gm[0]*100:+.3f} {gm[1]*100:+.3f} {gm[2]*100:+.3f}  ({trades[0][0]}..{trades[-1][0]})")
    return ok


def main():
    bars, days = load()
    print(f"market {os.environ.get('M1DIR', 'm1')}: {len(bars)} M1 bars, {len(days)} days, slip {ib.SLIP:.5f}/side + real spread")
    tests = []
    for rr in (1.0, 2.0):
        tests += [(f"ORB NY 08:20-08:35 RR{rr}", lambda rr=rr: orb(bars, days, (m(8, 20), m(8, 35)), (m(8, 35), m(11)), rr, m(16))),
                  (f"ORB NY 09:30-10:00 RR{rr}", lambda rr=rr: orb(bars, days, (m(9, 30), m(10)), (m(10), m(12)), rr, m(16))),
                  (f"ORB London 03:00-03:30 NY RR{rr}", lambda rr=rr: orb(bars, days, (m(3), m(3, 30)), (m(3, 30), m(6)), rr, m(11))),
                  (f"PDH/PDL breakout RR{rr}", lambda rr=rr: pd_break(bars, days, rr, True)),
                  (f"PDH/PDL fade RR{rr}", lambda rr=rr: pd_break(bars, days, rr, False))]
    tests += [("ORB NY failed-break fade", lambda: orb(bars, days, (m(8, 20), m(8, 35)), (m(8, 35), m(11)), 1, m(16), True)),
              ("ORB London failed-break fade", lambda: orb(bars, days, (m(3), m(3, 30)), (m(3, 30), m(6)), 1, m(11), True)),
              ("VWAP/TWAP reversion k=2", lambda: vwap_rev(bars, days, 2, m(8, 20), (m(9, 30), m(14)), m(15))),
              ("VWAP/TWAP reversion k=3", lambda: vwap_rev(bars, days, 3, m(8, 20), (m(9, 30), m(14)), m(15))),
              ("Intraday momentum 1st hr -> 12:30-13:30", lambda: intraday_momentum(bars, days, (m(8, 20), m(9, 20)), (m(12, 30), m(13, 30)))),
              ("Intraday momentum Asia+London -> NY", lambda: intraday_momentum(bars, days, (m(18), m(8, 20)), (m(8, 20), m(13, 30)))),
              ("NR7 breakout", lambda: narrow_day_breakout(bars, days, "NR7")),
              ("Inside-day breakout", lambda: narrow_day_breakout(bars, days, "INSIDE")),
              ("Raschke 80-20", lambda: raschke_8020(bars, days)),
              ("Asian session BB reversion k=2", lambda: asian_bb(bars, days, 2)),
              ("Asian session BB reversion k=2.5", lambda: asian_bb(bars, days, 2.5))]
    passed = 0
    for name, fn in tests:
        passed += report(name, fn())
    h1 = h1_series(bars)
    swing = [("H1 EMA 9/21 SAR", ema_cross(h1, 9, 21)), ("H1 EMA 20/50 SAR", ema_cross(h1, 20, 50)),
             ("H1 EMA 50/200 SAR", ema_cross(h1, 50, 200)), ("H1 Supertrend 10/3", supertrend(h1, 10, 3)),
             ("H1 MACD 12/26/9 cross", macd_cross(h1)), ("H1 Donchian 20", donchian(h1, 20)),
             ("H1 Donchian 55", donchian(h1, 55)), ("H1 RSI(2) + EMA200 filter", rsi2(h1)),
             ("H1 Bollinger squeeze breakout", bb_squeeze(h1))]
    for name, pos in swing:
        passed += report(name, run_positions(bars, h1, pos))
    print(f"strategies tested: {len(tests) + len(swing)}, PASS (all periods + t>3): {passed}")


if __name__ == "__main__":
    main()
