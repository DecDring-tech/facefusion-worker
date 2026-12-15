"""LIVE practice trading of lead 2 on real coins with fake money (no wallet, nothing is ever sent).

Every second: look for new pump.fun graduations. For each one: check how much SOL was bought in its launch block.
If it fits (>= 21.9 SOL, dev < 50 SOL, not a non-SOL quote), take a REAL Jupiter quote for buying STAKE SOL of it
right now -> that is the true price we would have paid (pool fee + price impact included).
Then re-quote every few seconds what selling the whole bag would return: take profit at 3x, stop at -50%, 16h limit.
Network tip costs are added on top (TIP_SOL per transaction).

State survives restarts: cloud_data/live_paper.json.  Report: cloud_data/LIVE_PAPER.md
Run:  python live_paper.py --minutes 115
"""
import argparse
import json
import os
import statistics as st
import sys
import threading
import time

import requests

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import cloud_harvest as H  # noqa: E402
import lead2_test as L  # noqa: E402
from backfill import FastRpc  # noqa: E402

STATE = os.path.join(H.OUT, "live_paper.json")
REPORT = os.path.join(H.OUT, "LIVE_PAPER.md")
SOL = "So11111111111111111111111111111111111111112"
JUP = "https://lite-api.jup.ag/swap/v1/quote"
STAKES = [0.5, 1.0, 3.0]          # SOL per coin: test small, medium and larger bets (price impact grows with size)
TIP_SOL = 0.002                   # priority fee + tip per transaction (buy and sell each pay it)
TP, STOP, TMAX = 3.0, 0.5, 16 * 3600
GRAD_PX = H.GRAD_MCAP_SOL / 1e9   # SOL per token at graduation


def log(*a):
    H.log(*a)


class Jup:
    def __init__(self, gap=1.05):
        self.s = requests.Session()
        self.gap = gap
        self.last = 0
        self.lock = threading.Lock()

    def quote(self, inp, out, amount):
        for i in range(4):
            with self.lock:
                w = self.last + self.gap - time.time()
                if w > 0:
                    time.sleep(w)
                self.last = time.time()
            try:
                r = self.s.get(JUP, params={"inputMint": inp, "outputMint": out, "amount": str(int(amount)),
                                            "slippageBps": "2000", "restrictIntermediateTokens": "true"}, timeout=10)
                if r.status_code == 429:
                    time.sleep(2 + 2 * i)
                    continue
                j = r.json()
                if "outAmount" in j:
                    return int(j["outAmount"]), j
                return None, j
            except Exception:  # noqa: BLE001
                time.sleep(1)
        return None, {}


def load():
    if os.path.exists(STATE):
        return json.load(open(STATE))
    return {"seen": {}, "open": {}, "closed": [], "checked": 0, "fits": 0, "missed": [], "started": time.time()}


def save(s):
    tmp = STATE + ".tmp"
    json.dump(s, open(tmp, "w"))
    os.replace(tmp, STATE)


def report(s):
    cl = s["closed"]
    lines = ["# Live practice trading — lead 2 (real coins, real live prices, fake money)", "",
             f"_Updated {time.strftime('%Y-%m-%d %H:%M:%S', time.gmtime())} UTC · running since "
             f"{time.strftime('%Y-%m-%d %H:%M', time.gmtime(s['started']))} UTC_", "",
             f"- Graduations checked live: **{s['checked']}** · fit the pattern: **{s['fits']}** · "
             f"open now: **{len(s['open'])}** · closed: **{len(cl)}** · fits we could not quote: {len(s['missed'])}",
             f"- Costs included: real Jupiter quotes (pool fee + price impact) + {TIP_SOL} SOL tip per transaction.", ""]
    ent = [p["entry_vs_grad"] for p in list(s["open"].values()) + cl if p.get("entry_vs_grad")]
    lat = [p["delay_s"] for p in list(s["open"].values()) + cl if p.get("delay_s") is not None]
    if ent:
        lines += [f"- Price we actually got vs graduation price: median **{100 * (st.median(ent) - 1):+.1f}%** "
                  f"(backtest assumed about +4% incl. costs) · median delay after graduation: {st.median(lat):.0f}s", ""]
    lines += ["| Bet size | Closed trades | Avg return/trade (after all costs) | Win rate | Total profit (SOL) |",
              "|---|---|---|---|---|"]
    for k in STAKES:
        rs = [c["ret"][str(k)] for c in cl if c.get("ret", {}).get(str(k)) is not None]
        if rs:
            lines.append(f"| {k} SOL | {len(rs)} | {100 * st.mean(rs):+.1f}% | {100 * sum(r > 0 for r in rs) / len(rs):.0f}% | "
                         f"{sum(r * k for r in rs):+.2f} |")
        else:
            lines.append(f"| {k} SOL | 0 | — | — | — |")
    lines += ["", "## Closed trades", "", "| Coin | Bought (UTC) | Exit | Held | Return @1 SOL |", "|---|---|---|---|---|"]
    for c in cl[-60:][::-1]:
        r = c.get("ret", {}).get("1.0")
        lines.append(f"| {c['mint'][:8]} | {time.strftime('%m-%d %H:%M', time.gmtime(c['t_buy']))} | {c['why']} | "
                     f"{(c['t_exit'] - c['t_buy']) / 60:.0f} min | {'—' if r is None else f'{100 * r:+.0f}%'} |")
    lines += ["", "## Open positions", "", "| Coin | Bought (UTC) | Now (x of cost, 1 SOL bag) |", "|---|---|---|"]
    for m, p in s["open"].items():
        lines.append(f"| {m[:8]} | {time.strftime('%m-%d %H:%M', time.gmtime(p['t_buy']))} | {p.get('last_x', 0):.2f}x |")
    open(REPORT, "w").write("\n".join(lines) + "\n")


def handle_grad(rpc, jup, s, sig, ts):
    tx = rpc("getTransaction", [sig, {"encoding": "json", "maxSupportedTransactionVersion": 1, "commitment": "confirmed"}])
    if not tx:
        return
    # every migration sends 2 txs; and newer coins don't always end in "pump" -> take any non-SOL mint, once
    mints = sorted({b["mint"] for b in (tx["meta"].get("postTokenBalances") or []) if b["mint"].endswith("pump")})
    done = s.setdefault("seen_mints", [])
    for m in mints:
        if m in done:
            continue
        done.append(m)
        del done[:-3000]
        s["checked"] += 1
        row = L.scan_one(rpc, m, ts)
        ok = ("error" not in row and not row.get("skip") and row.get("first_slot_sol", 0) >= L.THRESH
              and row.get("dev_buy_sol", 0) < 50 and row.get("secs_to_grad", 0) <= 7 * 86400)
        if not ok:
            continue
        s["fits"] += 1
        bag, ret = {}, {}
        t_buy = time.time()
        for attempt in range(4):                   # a brand-new pool can take a few seconds to be routable
            for k in STAKES:
                out, _ = jup.quote(SOL, m, k * 1e9)
                if out:
                    bag[str(k)] = out
            if bag:
                break
            time.sleep(3)
        t_buy = time.time()
        if not bag:
            s["missed"].append({"mint": m, "t": t_buy})
            log(f"LIVE: fit {m[:8]} but no quote yet")
            continue
        px = 1e9 / bag["1.0"] * 1e6 / 1e9 if "1.0" in bag else None   # SOL per token for the 1 SOL buy
        s["open"][m] = {"mint": m, "sig": sig, "grad_ts": ts, "t_buy": t_buy, "delay_s": round(t_buy - ts, 1),
                        "bag": bag, "first_slot_sol": row["first_slot_sol"],
                        "entry_vs_grad": (px / GRAD_PX) if px else None, "last_x": 1.0}
        log(f"LIVE BUY {m[:8]} launch-block {row['first_slot_sol']:.1f} SOL · {t_buy - ts:.0f}s after graduation · "
            f"price vs graduation {100 * ((px / GRAD_PX) - 1) if px else 0:+.1f}%")


def check_positions(jup, s, now):
    for m in list(s["open"]):
        p = s["open"][m]
        if now - p.get("t_chk", 0) < 4:
            continue
        p["t_chk"] = now
        vals = {}
        lead = "1.0" if "1.0" in p["bag"] else sorted(p["bag"], key=float)[0]   # bag that decides exits
        for k, raw in p["bag"].items():
            if k != lead and now - p["t_buy"] < TMAX:
                continue                      # other bags are valued at exit
            out, _ = jup.quote(m, SOL, raw)
            vals[k] = out
        v1 = vals.get(lead)
        if v1 is None:
            continue
        kk = float(lead)
        x = (v1 / 1e9 - TIP_SOL) / (kk + TIP_SOL)
        p["last_x"] = x
        why = None
        if x >= TP:
            why = "take profit 3x"
        elif x <= STOP:
            why = "stop -50%"
        elif now - p["t_buy"] >= TMAX:
            why = "16h limit"
        if why:
            ret = {}
            for k, raw in p["bag"].items():
                out = vals.get(k)
                if out is None:
                    out, _ = jup.quote(m, SOL, raw)
                kk = float(k)
                ret[k] = None if out is None else (out / 1e9 - 2 * TIP_SOL - kk) / kk
            p.update({"t_exit": now, "why": why, "ret": ret})
            s["closed"].append(p)
            del s["open"][m]
            log(f"LIVE EXIT {m[:8]} {why} after {(now - p['t_buy']) / 60:.0f} min: "
                + ", ".join(f"{k} SOL {100 * r:+.0f}%" for k, r in ret.items() if r is not None))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--minutes", type=float, default=115)
    a = ap.parse_args()
    deadline = time.time() + a.minutes * 60
    rpc = FastRpc(3.0)
    jup = Jup()
    s = load()
    # mark everything already on chain as seen on first start (we only trade what graduates while we watch)
    first = not s["seen"]
    lock = threading.Lock()
    last_rep = 0

    def watcher():
        while time.time() < deadline:
            res = rpc("getSignaturesForAddress", [H.MIGRATION_AUTH, {"limit": 25, "commitment": "confirmed"}])
            new = []
            with lock:
                for x in res or []:
                    if x["signature"] not in s["seen"]:
                        s["seen"][x["signature"]] = x.get("blockTime") or int(time.time())
                        if not first or s.get("primed"):
                            if not x.get("err"):
                                new.append((x["signature"], x.get("blockTime") or int(time.time())))
                s["primed"] = True
            for sig, ts in new:
                if time.time() - ts > 600:
                    continue                  # came back after a gap: don't pretend we bought late coins on time
                try:
                    with lock:
                        handle_grad(rpc, jup, s, sig, ts)
                except Exception as e:  # noqa: BLE001
                    log("LIVE grad error", repr(e)[:100])
            time.sleep(1)

    t = threading.Thread(target=watcher, daemon=True)
    t.start()
    while time.time() < deadline:
        with lock:
            check_positions(jup, s, time.time())
            if time.time() - last_rep > 30:
                if len(s["seen"]) > 5000:
                    s["seen"] = dict(sorted(s["seen"].items(), key=lambda kv: -kv[1])[:2000])
                save(s)
                report(s)
                last_rep = time.time()
        time.sleep(1)
    with lock:
        save(s)
        report(s)
    log(f"LIVE: checked {s['checked']}, fits {s['fits']}, open {len(s['open'])}, closed {len(s['closed'])}")


if __name__ == "__main__":
    main()
