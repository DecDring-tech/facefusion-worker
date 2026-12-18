"""ICT / intraday "snipe" setups on XAU/USD one-minute data (Dukascopy bid/ask), tested strictly.

Fills: buys at the ASK, sells at the BID (real spread), plus SLIP dollars per side of extra slippage.
Entries are limit orders at the stated level (filled only if a LATER bar trades through it) or market at
the next bar's open. Stops fill at the stop price, or at the bar's open if the bar opens beyond it (gap).
If one bar touches both stop and target, the STOP is assumed (conservative). Open trades are closed at
the session cut-off time. One trade per model per day. Times are New York time (ICT convention) with DST.
Results in R (risk multiples) and $/oz. Three gates by date: TRAIN oldest 50% / CHECK 25% / FINAL 25%.
A variant PASSES if average R > 0 in all three gates AND overall t-stat > 2.

Models (each a precise, mechanical reading of the ICT idea):
  SB    Silver Bullet: in 10:00-11:00 NY, after price sweeps the 08:30-10:00 high (low), the first
        bearish (bullish) M1 fair value gap -> limit entry at the FVG's near edge, stop beyond the sweep
        extreme, target = RR x risk (or the opposite side of the 08:30-10:00 range if RR=0).
  LRAID London raid: Asian range = 19:00-00:00 NY (00:00-05:00 UK in winter). In 02:00-05:00 NY
        (London killzone), a sweep of the Asian high (low) then an M5 close back inside the range and a
        break of the last M5 swing low (high) = market structure shift -> market entry next bar open,
        stop beyond the sweep extreme, target RR x risk.
  JUDAS NY reversal / Judas swing: in 08:30-11:00 NY, a sweep of the London session (02:00-05:00 NY)
        high (low) followed by an M5 MSS -> entry next open, stop beyond extreme, target RR x risk.
  TSOUP Turtle soup on previous day: price trades beyond the previous NY-day high (low) and an M15 bar
        closes back inside -> entry next open, stop beyond the extreme, target RR x risk. 03:00-12:00 NY.
  FVGB  FVG continuation with bias: daily bias = sign of previous day close-open; in 08:30-11:00 NY,
        first M5 FVG in the bias direction -> limit at near edge, stop beyond the FVG's first candle,
        target RR x risk.
"""
import glob
import json
import math
import os
import sys
from datetime import datetime, timezone
from zoneinfo import ZoneInfo

NY = ZoneInfo("America/New_York")
HERE = os.path.dirname(os.path.abspath(__file__))
SLIP = float(os.environ.get("SLIP", "0.05"))       # extra $ per side
EXTRA_SPREAD = float(os.environ.get("XSPREAD", "0.0"))  # extra $ spread per round trip (retail broker mark-up)


def load():
    rows = []
    for f in sorted(glob.glob(os.path.join(HERE, "data", os.environ.get("M1DIR", "m1"), "*.json"))):
        rows += json.load(open(f))
    rows.sort()
    lo = os.environ.get("FROM"); hi = os.environ.get("TO")   # optional date window, YYYY-MM-DD (TO exclusive)
    if lo or hi:
        lo_t = datetime.fromisoformat(lo).replace(tzinfo=timezone.utc).timestamp() if lo else 0
        hi_t = datetime.fromisoformat(hi).replace(tzinfo=timezone.utc).timestamp() if hi else 9e18
        rows = [r for r in rows if lo_t <= r[0] < hi_t]
    out = []
    for r in rows:
        t, bo, bh, bl, bc, ao, ah, al, ac, v = r
        d = datetime.fromtimestamp(t, timezone.utc).astimezone(NY)
        out.append({"t": t, "ny": d, "min": d.hour * 60 + d.minute,
                    "o": (bo + ao) / 2, "h": (bh + ah) / 2, "l": (bl + al) / 2, "c": (bc + ac) / 2,
                    "bo": bo, "bh": bh, "bl": bl, "bc": bc, "ao": ao, "ah": ah, "al": al, "ac": ac})
    return out


def ny_day(b):
    """Trading day label: NY calendar date, with bars from 18:00 NY onward belonging to the next day."""
    d = b["ny"]
    from datetime import timedelta
    return (d + timedelta(hours=6)).date()


def resample(bars, n):
    """Group consecutive M1 bars into n-minute bars aligned to the clock."""
    out, cur = [], None
    for b in bars:
        k = b["t"] // (60 * n)
        if cur is None or cur["k"] != k:
            if cur:
                out.append(cur)
            cur = {"k": k, "t": b["t"], "ny": b["ny"], "min": b["min"], "o": b["o"], "h": b["h"], "l": b["l"],
                   "c": b["c"], "i0": b["i"], "i1": b["i"]}
        else:
            cur["h"] = max(cur["h"], b["h"])
            cur["l"] = min(cur["l"], b["l"])
            cur["c"] = b["c"]
            cur["i1"] = b["i"]
    if cur:
        out.append(cur)
    return out


def m(hh, mm=0):
    return hh * 60 + mm


def simulate(bars, i_entry, side, entry, stop, target, cutoff_min, limit):
    """Run a trade from bar index i_entry. side=+1 long, -1 short. Returns R or None if never filled."""
    risk = abs(entry - stop)
    if risk <= 0:
        return None
    filled = not limit
    fill_px = None
    day = ny_day(bars[i_entry])
    for j in range(i_entry, len(bars)):
        b = bars[j]
        if ny_day(b) != day or b["min"] >= cutoff_min:
            if not filled:
                return None
            exit_px = b["bo"] if side > 0 else b["ao"]          # flat at the cut-off: sell at bid / buy at ask
            break
        if not filled:
            # limit fills when price trades through the level on the relevant side
            if side > 0 and b["al"] <= entry:
                filled, fill_px = True, min(entry, b["ao"]) + SLIP
            elif side < 0 and b["bh"] >= entry:
                filled, fill_px = True, max(entry, b["bo"]) - SLIP
            if not filled:
                continue
            # same-bar stop check after a limit fill (conservative)
            if side > 0 and b["bl"] <= stop:
                exit_px = stop - SLIP
                break
            if side < 0 and b["ah"] >= stop:
                exit_px = stop + SLIP
                break
            continue
        if fill_px is None:      # market entry at this bar's open
            fill_px = (b["ao"] + SLIP) if side > 0 else (b["bo"] - SLIP)
            if (side > 0 and fill_px <= stop) or (side < 0 and fill_px >= stop):
                return None
        if side > 0:
            if b["bo"] <= stop:
                exit_px = b["bo"] - SLIP
                break
            if b["bl"] <= stop:
                exit_px = stop - SLIP
                break
            if b["bh"] >= target:
                exit_px = max(target, b["bo"]) - SLIP
                break
        else:
            if b["ao"] >= stop:
                exit_px = b["ao"] + SLIP
                break
            if b["ah"] >= stop:
                exit_px = stop + SLIP
                break
            if b["al"] <= target:
                exit_px = min(target, b["ao"]) + SLIP
                break
    else:
        return None
    if fill_px is None:
        return None
    pnl = side * (exit_px - fill_px) - EXTRA_SPREAD
    return pnl / risk, pnl


def by_day(bars):
    days = {}
    for b in bars:
        days.setdefault(ny_day(b), []).append(b["i"])
    return days


def rng(bars, idx, a, b_):
    sel = [bars[i] for i in idx if a <= bars[i]["min"] < b_]
    if not sel:
        return None
    return max(x["h"] for x in sel), min(x["l"] for x in sel)


def swing_last(m5, upto, kind, k=2):
    """Most recent confirmed M5 swing low/high before index upto (needs k bars each side, all < upto)."""
    for j in range(upto - k - 1, k - 1, -1):
        w = m5[j - k:j + k + 1]
        if kind == "low" and m5[j]["l"] == min(x["l"] for x in w):
            return m5[j]["l"]
        if kind == "high" and m5[j]["h"] == max(x["h"] for x in w):
            return m5[j]["h"]
    return None


def model_SB(bars, days, rr):
    out = []
    for d, idx in days.items():
        r = rng(bars, idx, m(8, 30), m(10))
        if not r:
            continue
        hi, lo = r
        win = [i for i in idx if m(10) <= bars[i]["min"] < m(11)]
        swept_hi = swept_lo = None
        for k, i in enumerate(win):
            b = bars[i]
            if swept_hi is None and b["h"] > hi:
                swept_hi = b["h"]
            if swept_lo is None and b["l"] < lo:
                swept_lo = b["l"]
            if swept_hi is not None:
                swept_hi = max(swept_hi, b["h"])
            if swept_lo is not None:
                swept_lo = min(swept_lo, b["l"])
            if k < 2:
                continue
            a, c = bars[win[k - 2]], b
            if swept_hi is not None and a["l"] > c["h"]:          # bearish FVG after BSL sweep
                entry = c["h"]
                stop = swept_hi
                tgt = entry - rr * (stop - entry) if rr else lo
                res = simulate(bars, i + 1, -1, entry, stop, tgt, m(16), True)
                if res:
                    out.append((d, *res))
                break
            if swept_lo is not None and a["h"] < c["l"]:          # bullish FVG after SSL sweep
                entry = c["l"]
                stop = swept_lo
                tgt = entry + rr * (entry - stop) if rr else hi
                res = simulate(bars, i + 1, 1, entry, stop, tgt, m(16), True)
                if res:
                    out.append((d, *res))
                break
    return out


def sweep_mss(bars, days, rr, ref, window, cutoff):
    """Generic: sweep of a reference range's high/low inside `window`, then M5 close back inside and
    break of the last M5 swing (MSS) -> enter next M1 bar open."""
    out = []
    for d, idx in days.items():
        r = rng(bars, idx, *ref)
        if not r:
            continue
        hi, lo = r
        sel = [i for i in idx if window[0] <= bars[i]["min"] < window[1]]
        if len(sel) < 20:
            continue
        m5 = resample([bars[i] for i in idx if bars[i]["min"] < window[1] or bars[i]["min"] >= m(18)], 5)
        m5 = [x for x in m5 if x["min"] < window[1] and ny_day(bars[x["i0"]]) == d]
        ext_hi = ext_lo = None
        for j, x in enumerate(m5):
            if x["min"] < window[0]:
                continue
            if x["h"] > hi:
                ext_hi = max(ext_hi or x["h"], x["h"])
            if x["l"] < lo:
                ext_lo = min(ext_lo or x["l"], x["l"])
            if ext_hi is not None and x["c"] < hi:
                sw = swing_last(m5, j, "low")
                if sw is not None and x["c"] < sw:
                    entry_i = x["i1"] + 1
                    if entry_i < len(bars):
                        e = bars[entry_i]["bo"]
                        tgt = e - rr * (ext_hi - e)
                        res = simulate(bars, entry_i, -1, e, ext_hi, tgt, cutoff, False)
                        if res:
                            out.append((d, *res))
                    break
            if ext_lo is not None and x["c"] > lo:
                sw = swing_last(m5, j, "high")
                if sw is not None and x["c"] > sw:
                    entry_i = x["i1"] + 1
                    if entry_i < len(bars):
                        e = bars[entry_i]["ao"]
                        tgt = e + rr * (e - ext_lo)
                        res = simulate(bars, entry_i, 1, e, ext_lo, tgt, cutoff, False)
                        if res:
                            out.append((d, *res))
                    break
    return out


def model_TSOUP(bars, days, rr):
    out = []
    keys = sorted(days)
    for a, d in zip(keys, keys[1:]):
        prev = [bars[i] for i in days[a]]
        ph, pl = max(x["h"] for x in prev), min(x["l"] for x in prev)
        idx = [i for i in days[d] if m(3) <= bars[i]["min"] < m(12)]
        m15 = resample([bars[i] for i in idx], 15)
        ext_hi = ext_lo = None
        for x in m15:
            if x["h"] > ph:
                ext_hi = max(ext_hi or x["h"], x["h"])
            if x["l"] < pl:
                ext_lo = min(ext_lo or x["l"], x["l"])
            if ext_hi is not None and x["c"] < ph:
                ei = x["i1"] + 1
                e = bars[ei]["bo"]
                res = simulate(bars, ei, -1, e, ext_hi, e - rr * (ext_hi - e), m(16), False)
                if res:
                    out.append((d, *res))
                break
            if ext_lo is not None and x["c"] > pl:
                ei = x["i1"] + 1
                e = bars[ei]["ao"]
                res = simulate(bars, ei, 1, e, ext_lo, e + rr * (e - ext_lo), m(16), False)
                if res:
                    out.append((d, *res))
                break
    return out


def model_FVGB(bars, days, rr):
    out = []
    keys = sorted(days)
    for a, d in zip(keys, keys[1:]):
        prev = [bars[i] for i in days[a]]
        bias = 1 if prev[-1]["c"] > prev[0]["o"] else -1
        idx = [i for i in days[d] if m(8, 30) <= bars[i]["min"] < m(11)]
        m5 = resample([bars[i] for i in idx], 5)
        for k in range(2, len(m5)):
            x0, x2 = m5[k - 2], m5[k]
            if bias > 0 and x0["h"] < x2["l"]:
                entry, stop = x2["l"], x0["l"]
                res = simulate(bars, x2["i1"] + 1, 1, entry, stop, entry + rr * (entry - stop), m(16), True)
                if res:
                    out.append((d, *res))
                break
            if bias < 0 and x0["l"] > x2["h"]:
                entry, stop = x2["h"], x0["h"]
                res = simulate(bars, x2["i1"] + 1, -1, entry, stop, entry - rr * (stop - entry), m(16), True)
                if res:
                    out.append((d, *res))
                break
    return out


def model_LBO(bars, days, rr, stop_mode):
    """London breakout of the Asian range (19:00-00:00 NY): first M5 close beyond the range during 02:00-05:00 NY
    -> enter next M1 open in the breakout direction. Stop: other side of range ('range') or range midpoint ('mid').
    Target RR x risk; flat at 11:00 NY."""
    out = []
    for d, idx in days.items():
        r = rng(bars, idx, m(19), m(24))
        if not r:
            continue
        hi, lo = r
        mid = (hi + lo) / 2
        sel = [bars[i] for i in idx if m(2) <= bars[i]["min"] < m(5)]
        for x in resample(sel, 5):
            ei = x["i1"] + 1
            if ei >= len(bars):
                break
            if x["c"] > hi:
                e = bars[ei]["ao"]
                stop = lo if stop_mode == "range" else mid
                res = simulate(bars, ei, 1, e, stop, e + rr * (e - stop), m(11), False)
                if res:
                    out.append((d, *res))
                break
            if x["c"] < lo:
                e = bars[ei]["bo"]
                stop = hi if stop_mode == "range" else mid
                res = simulate(bars, ei, -1, e, stop, e - rr * (stop - e), m(11), False)
                if res:
                    out.append((d, *res))
                break
    return out


def report(name, trades):
    if len(trades) < 30:
        print(f"     {name:28s} n={len(trades)} (too few)")
        return False
    trades.sort()
    n = len(trades)
    a, b = n // 2, 3 * n // 4
    R = [x[1] for x in trades]
    mean = sum(R) / n
    sd = math.sqrt(sum((x - mean) ** 2 for x in R) / n) or 1e-9
    t = mean / (sd / math.sqrt(n))
    gs = [trades[:a], trades[a:b], trades[b:]]
    gm = [sum(x[1] for x in g) / len(g) for g in gs]
    win = sum(r > 0 for r in R) / n
    usd = sum(x[2] for x in trades) / n
    ok = all(x > 0 for x in gm) and t > 2
    print(f"{'PASS' if ok else '    '} {name:28s} n={n:4d} win {win*100:4.1f}% avgR {mean:+.3f} t={t:+.2f} "
          f"$/oz/trade {usd:+.2f}  gates R: {gm[0]:+.3f} {gm[1]:+.3f} {gm[2]:+.3f}  "
          f"({trades[0][0]}..{trades[-1][0]})")
    return ok


def main():
    bars = load()
    for i, b in enumerate(bars):
        b["i"] = i
    days = by_day(bars)
    print(f"{len(bars)} M1 bars, {len(days)} trading days, slip ${SLIP}/side, extra spread ${EXTRA_SPREAD}")
    tested = passed = 0
    for rr in (1.0, 1.5, 2.0, 3.0):
        runs = [
            (f"SilverBullet RR{rr}", model_SB(bars, days, rr)),
            (f"LondonRaid RR{rr}", sweep_mss(bars, days, rr, (m(19) - 1440 if False else m(19), m(24)), (m(2), m(5)), m(11))),
            (f"Judas/NYrev RR{rr}", sweep_mss(bars, days, rr, (m(2), m(5)), (m(8, 30), m(11)), m(16))),
            (f"TurtleSoup PDH/PDL RR{rr}", model_TSOUP(bars, days, rr)),
            (f"FVG+bias RR{rr}", model_FVGB(bars, days, rr)),
            (f"LondonBreakout stop=mid RR{rr}", model_LBO(bars, days, rr, "mid")),
            (f"LondonBreakout stop=range RR{rr}", model_LBO(bars, days, rr, "range")),
        ]
        for name, tr in runs:
            tested += 1
            passed += report(name, tr)
    tr = model_SB(bars, days, 0)
    tested += 1
    passed += report("SilverBullet target=range", tr)
    print(f"variants tested {tested}, passed {passed}")


if __name__ == "__main__":
    main()
