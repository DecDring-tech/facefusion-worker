"""Zone recovery ("hedge and recover") on XAU/USD one-minute bid/ask data — honest test.

Mechanics (as sold in gold EAs):
  - Start a cycle with a BUY of BASE oz at the ask; upper line U = entry, lower line L = U - ZONE.
  - Take-profit lines: TP_up = U + TP, TP_dn = L - TP.
  - If the bid falls to L while the last leg is a buy -> open a SELL sized so that if price then reaches TP_dn
    the whole basket nets +TARGET (TARGET = BASE x TP, i.e. what the first trade alone would have made).
  - If the ask rises back to U while the last leg is a sell -> open a BUY sized the same way for TP_up.
  - Basket closes when TP_up (bid) or TP_dn (ask) is reached. A new cycle starts on the next minute.
  - If the next leg would exceed MAX_LEGS, or margin (5% of gross notional, FCA 20:1 retail) exceeds equity,
    the basket is closed at market = a "blow-up" loss.
Costs: real bid/ask spread, $0.05/oz slippage per fill, overnight financing on EVERY open leg (hedging accounts
charge both sides) at FIN_RATE per year on notional, charged when a leg is held past 22:00 UK.
Fill granularity: one-minute bars; within a bar, adverse levels are checked before favourable ones.
"""
import glob
import json
import math
import os
import sys
from datetime import datetime, timezone
from zoneinfo import ZoneInfo

UK = ZoneInfo("Europe/London")
HERE = os.path.dirname(os.path.abspath(__file__))
SLIP = 0.05
FIN_RATE = float(os.environ.get("FIN", "0.065"))   # ~ base rate + 2.5% broker mark-up ⏳
START_EQUITY = 10_000.0
BASE = 1.0                                          # oz (≈ 0.01 lot on most CFD platforms)
FIXED = os.environ.get("FIXED") == "1"
# optional filter: only start a new cycle at these UK times (HH:MM list, e.g. "07:00,13:30")
PCT = float(os.environ.get("PCT", "0"))             # if >0: zone and TP = PCT% of the price at cycle start
STARTS = [tuple(map(int, x.split(":"))) for x in os.environ.get("STARTS", "").split(",") if x]              # every hedge leg the same size (no multiplier)


def load():
    rows = []
    for f in sorted(glob.glob(os.path.join(HERE, "data", "m1", "*.json"))):
        rows += json.load(open(f))
    rows.sort()
    lo = os.environ.get("FROM"); hi = os.environ.get("TO")   # optional date window, YYYY-MM-DD (TO exclusive)
    if lo or hi:
        lo_t = datetime.fromisoformat(lo).replace(tzinfo=timezone.utc).timestamp() if lo else 0
        hi_t = datetime.fromisoformat(hi).replace(tzinfo=timezone.utc).timestamp() if hi else 9e18
        rows = [r for r in rows if lo_t <= r[0] < hi_t]
    return rows


def run(rows, zone, tp, max_legs):
    eq = START_EQUITY
    peak = eq
    mdd = 0.0
    cycles = wins = blowups = 0
    worst_cycle = 0.0
    legs = []                 # (side, oz, entry)
    U = L = None
    last_day = None
    target = BASE * tp

    def basket_pnl(px_bid, px_ask):
        p = 0.0
        for s, oz, e in legs:
            p += oz * ((px_bid - e) if s > 0 else (e - px_ask))
        return p

    def size_for(side, entry, exit_px):
        # existing basket value at exit_px (approx. ignoring spread at exit) + new leg = target
        cur = sum(oz * ((exit_px - e) if s > 0 else (e - exit_px)) for s, oz, e in legs)
        per = (exit_px - entry) if side > 0 else (entry - exit_px)
        if FIXED:
            return BASE
        return max((target - cur) / per, BASE) if per > 0 else None

    cycle_start_eq = eq
    for t, bo, bh, bl, bc, ao, ah, al, ac, v in rows:
        uk = datetime.fromtimestamp(t, timezone.utc).astimezone(UK)
        # financing: once per UK day, at the first bar at/after 22:00
        day_key = (uk.date(), uk.hour >= 22)
        if legs and uk.hour >= 22 and last_day != uk.date():
            last_day = uk.date()
            eq -= sum(oz * e for _, oz, e in legs) * FIN_RATE / 365
        if not legs:
            if STARTS and (uk.hour, uk.minute) not in STARTS:
                continue
            e = ao + SLIP
            legs = [(1, BASE, e)]
            if PCT > 0:
                zone = tp = e * PCT / 100
                target = BASE * tp
            U, L = e, e - zone
            cycle_start_eq = eq
            continue
        tp_up, tp_dn = U + tp, L - tp
        side_last = legs[-1][0]
        closed = False
        # adverse-first ordering inside the bar
        for check in ("down", "up") if side_last > 0 else ("up", "down"):
            if check == "down":
                if al <= tp_dn:                      # basket target hit on the way down (sells profit)
                    eq += basket_pnl(tp_dn - 0.0, tp_dn + SLIP)
                    closed = True
                    break
                if side_last > 0 and bl <= L:       # need a hedge sell
                    if len(legs) >= max_legs:
                        eq += basket_pnl(L - SLIP, L + (ao - bo) + SLIP)
                        blowups += 1
                        closed = True
                        break
                    e = L - SLIP
                    oz = size_for(-1, e, tp_dn)
                    legs.append((-1, oz, e))
                    side_last = -1
            else:
                if bh >= tp_up:
                    eq += basket_pnl(tp_up - SLIP, tp_up)
                    closed = True
                    break
                if side_last < 0 and ah >= U:
                    if len(legs) >= max_legs:
                        eq += basket_pnl(U - (ao - bo) - SLIP, U + SLIP)
                        blowups += 1
                        closed = True
                        break
                    e = U + SLIP
                    oz = size_for(1, e, tp_up)
                    legs.append((1, oz, e))
                    side_last = 1
        if not closed:
            gross = sum(oz * e for _, oz, e in legs)
            floating = basket_pnl(bc, ac)
            if gross * 0.05 * 0.5 > eq + floating:   # 50% margin close-out rule
                eq += floating
                blowups += 1
                closed = True
        if closed:
            cycles += 1
            res = eq - cycle_start_eq
            wins += res > 0
            worst_cycle = min(worst_cycle, res)
            legs = []
            peak = max(peak, eq)
            mdd = min(mdd, eq / peak - 1)
            if eq <= 0:
                break
    return {"eq": eq, "cycles": cycles, "wins": wins, "blowups": blowups, "mdd": mdd, "worst": worst_cycle}


def main():
    rows = load()
    if not rows:
        print("no data")
        return
    d0 = datetime.fromtimestamp(rows[0][0], timezone.utc).date()
    d1 = datetime.fromtimestamp(rows[-1][0], timezone.utc).date()
    print("MODE: fixed size every leg" if FIXED else "MODE: classic zone recovery (growing sizes)",
          "| cycles start only at UK " + ",".join(f"{h:02d}:{m:02d}" for h, m in STARTS) if STARTS else "| cycles back to back")
    print(f"XAU/USD M1 {d0}..{d1} ({len(rows)} bars). Start equity ${START_EQUITY:,.0f}, base {BASE} oz, "
          f"financing {FIN_RATE*100:.1f}%/yr on every leg")
    print(f"{'zone$':>6} {'TP$':>5} {'legs':>4} | {'end equity':>11} {'cycles':>6} {'win%':>6} {'blow-ups':>8} {'worst cycle':>12} {'max DD':>7}")
    for zone in (3, 5, 10, 20):
        for mult in (1, 2):
            for ml in (5, 7, 9):
                r = run(rows, zone, zone * mult, ml)
                wr = r["wins"] / r["cycles"] * 100 if r["cycles"] else 0
                print(f"{zone:6} {zone*mult:5} {ml:4} | {r['eq']:11,.0f} {r['cycles']:6} {wr:6.1f} {r['blowups']:8} "
                      f"{r['worst']:12,.0f} {r['mdd']*100:6.0f}%")


if __name__ == "__main__":
    main()
