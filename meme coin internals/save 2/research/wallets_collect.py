"""SAVE 2 — smart-wallet search, step 1: who bought each coin FIRST.

For every coin we have prices for (Save 1 + Save 2 price files), read its pump.fun bonding-curve history back to
the launch and decode the first EARLY_TXS successful trades: buyer wallet, SOL spent, seconds after launch, and
whether it was in the launch block. Public Solana RPC only (never the user's Helius key).
Output: save 2/research/data/early_buyers.jsonl   (one line per coin)
Run:   python wallets_collect.py <minutes> [--part k/n]   (several workers can split the coins with --part)
"""
import glob
import hashlib
import json
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
S1 = os.path.join(HERE, "..", "..", "research")
sys.path.insert(0, S1)
os.environ.pop("HELIUS_API_KEY", None)                 # public RPC only
import boomer_study as B                                # noqa: E402  (trade-event decoder, read-only use)
from backfill import FastRpc                            # noqa: E402
from solders.pubkey import Pubkey                       # noqa: E402

OUT_DIR = os.path.join(HERE, "data")
OUT = os.path.join(OUT_DIR, "early_buyers_0.jsonl")          # set per worker part in main()
EARLY_TXS = 12          # launch block + the earliest buyers (keeps it to ~13 calls per coin)


def done_set():
    s = set()
    for path in glob.glob(os.path.join(OUT_DIR, "early_buyers_*.jsonl")):
        for line in open(path):
            try:
                s.add(json.loads(line)["mint"])
            except (ValueError, KeyError):
                pass
    return s


def early_buyers(rpc, mint, max_pages=8):          # coins with >8k pre-graduation trades are skipped (too slow)
    curve, _ = Pubkey.find_program_address([b"bonding-curve", bytes(Pubkey.from_string(mint))], B.PUMP)
    sigs, before = [], None
    for _ in range(max_pages):
        p = {"limit": 1000}
        if before:
            p["before"] = before
        r = rpc("getSignaturesForAddress", [str(curve), p])
        if r is None:
            return None
        if not r:
            break
        sigs += r
        before = r[-1]["signature"]
        if len(r) < 1000:
            break
    else:
        return {"error": "history too long"}
    ok = [x for x in sigs[::-1] if not x.get("err") and x.get("blockTime")]
    if not ok:
        return {"error": "no curve txs"}
    slot0, t0 = ok[0]["slot"], ok[0]["blockTime"]
    buys, creator = [], None
    for x in ok[:EARLY_TXS]:
        tx = rpc("getTransaction", [x["signature"], {"encoding": "json", "maxSupportedTransactionVersion": 1}])
        if not tx:
            continue
        for e in B.trade_events(tx):
            if e["mint"] != mint:
                continue
            if creator is None:
                creator = e["user"]
            buys.append([e["user"], round(e["sol"], 4), int(e["buy"]), x["blockTime"] - t0, int(x["slot"] == slot0)])
    return {"creator": creator, "launch_ts": t0, "early": buys}


def main(minutes, part):
    global OUT
    k, n = (int(v) for v in part.split("/"))
    OUT = os.path.join(OUT_DIR, f"early_buyers_{k}.jsonl")
    mints = {}
    for d in (os.path.join(S1, "cloud_data", "paths"), os.path.join(HERE, "data", "paths")):
        for f in glob.glob(os.path.join(d, "*.json")):
            m = os.path.basename(f)[:-5]
            if int(hashlib.sha1(m.encode()).hexdigest(), 16) % n == k:
                mints[m] = f
    done = done_set()
    gts = {}
    for m, f in mints.items():
        try:
            gts[m] = json.load(open(f)).get("grad_ts") or 0
        except ValueError:
            gts[m] = 0
    todo = sorted((m for m in mints if m not in done), key=lambda m: -gts[m])   # newest first, unbroken stretch
    rpc = FastRpc(float(os.environ.get("WALLET_RPS", "2.5")))
    deadline = time.time() + minutes * 60
    c = 0
    for m in todo:
        if time.time() > deadline:
            break
        try:
            g = json.load(open(mints[m])).get("grad_ts")
        except ValueError:
            continue
        r = early_buyers(rpc, m)
        if r is None:
            continue                                  # RPC trouble: try again next run
        with open(OUT, "a") as f:
            f.write(json.dumps({"mint": m, "grad_ts": g, **r}) + "\n")
        c += 1
    print(time.strftime("%H:%M:%S"), f"wallets: {c} coins this run, {len(done) + c} total, {len(todo) - c} left (part {part})",
          flush=True)


if __name__ == "__main__":
    mins = float(sys.argv[1]) if len(sys.argv) > 1 else 9
    part = sys.argv[sys.argv.index("--part") + 1] if "--part" in sys.argv else "0/1"
    main(mins, part)
