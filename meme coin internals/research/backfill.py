"""Fast backfill for the lead-2 test: older graduates that were NEVER used to choose the rule.

The rule (>= 21.9 SOL bought in the launch block) was picked on coins that graduated 2026-12-06 .. 12-13.
Coins that graduated before 2026-12-06 13:40 UTC are unseen, so they are as fair a test as brand-new coins,
and they already have their full price history -> no 17h wait.

Speed: many threads share one rate limiter per RPC method (the public endpoint allows ~4 req/s per method),
and each graduate is resolved and scanned in one go.
Run:  python backfill.py --days 30 --minutes 9 --threads 12
"""
import argparse
import concurrent.futures as cf
import json
import os
import sys
import threading
import time

import requests

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import cloud_harvest as H  # noqa: E402
import lead2_test as L  # noqa: E402

URL = "https://api.mainnet-beta.solana.com"
TAG = os.environ.get("BACKFILL_TAG", "").strip()   # set in a parallel worker session: it writes its own files
GRADS_OUT = os.path.join(H.OUT, f"graduates_{TAG}.jsonl") if TAG else H.GRADS
SCAN_OUT = os.path.join(H.OUT, f"lead2_scan_{TAG}.jsonl") if TAG else L.SCAN
INDEX = os.path.join(H.OUT, f"grad_index_{TAG}.json") if TAG else H.GRAD_INDEX
UNSEEN_BEFORE = 1796564400          # 2026-12-06 13:40 UTC: everything earlier was never looked at


class FastRpc:
    """Thread-safe. Each endpoint has its own pacing per method; calls go to whichever endpoint is free soonest.
    Public RPC: ~4 req/s per method. If HELIUS_API_KEY is set, Helius is added (HELIUS_RPS, default 9 req/s total)."""

    def __init__(self, rps):
        self.eps = [{"url": URL, "gap": 1 / rps, "per_method": True}]
        key = os.environ.get("HELIUS_API_KEY", "").strip()
        if key:
            hr = float(os.environ.get("HELIUS_RPS", "9"))
            self.eps.append({"url": f"https://mainnet.helius-rpc.com/?api-key={key}", "gap": 1 / hr,
                             "per_method": False})
        self.next = {}
        self.lock = threading.Lock()
        self.local = threading.local()
        self.calls = 0
        self.r429 = 0

    def _sess(self):
        if not hasattr(self.local, "s"):
            self.local.s = requests.Session()
        return self.local.s

    def _slot(self, method):
        with self.lock:
            now = time.time()
            best = None
            for i, ep in enumerate(self.eps):
                k = (i, method if ep["per_method"] else "*")
                t = max(now, self.next.get(k, 0))
                if best is None or t < best[0]:
                    best = (t, i, k)
            t, i, k = best
            self.next[k] = t + self.eps[i]["gap"]
        if t > now:
            time.sleep(t - now)
        return i, k

    def __call__(self, method, params):
        for attempt in range(8):
            i, k = self._slot(method)
            try:
                r = self._sess().post(self.eps[i]["url"], timeout=30,
                                      json={"jsonrpc": "2.0", "id": 1, "method": method, "params": params})
                self.calls += 1
                if r.status_code == 429:
                    self.r429 += 1
                    with self.lock:                      # back off this endpoint/method
                        self.next[k] = max(self.next.get(k, 0), time.time() + 1.0 + attempt)
                    continue
                j = r.json()
                if "error" in j or (j.get("result") is None and method == "getTransaction"):
                    time.sleep(0.5 * (attempt + 1))
                    continue
                return j.get("result")
            except Exception:  # noqa: BLE001
                time.sleep(0.5 * (attempt + 1))
        return None


def index_back(rpc, days, deadline):
    """Extend the migration-signature index back `days` days (stored in the shared grad index)."""
    st_ = json.load(open(INDEX if os.path.exists(INDEX) else H.GRAD_INDEX))
    cutoff = time.time() - days * 86400
    before = st_.get("oldest_back") or min(st_["sigs"], key=st_["sigs"].get)
    added = 0
    while time.time() < deadline:
        if min(st_["sigs"].values()) < cutoff:
            break
        res = rpc("getSignaturesForAddress", [H.MIGRATION_AUTH, {"limit": 1000, "before": before}])
        if not res:
            break
        for x in res:
            if not x.get("err") and x.get("blockTime"):
                st_["sigs"][x["signature"]] = x["blockTime"]
                added += 1
        before = res[-1]["signature"]
        st_["oldest_back"] = before
        if len(res) < 1000:
            break
    json.dump(st_, open(INDEX, "w"))
    H.log(f"backfill index: +{added} migration txs; oldest now "
          f"{time.strftime('%Y-%m-%d %H:%M', time.gmtime(min(st_['sigs'].values())))} UTC")
    return st_


def work(rpc, sig, ts, lock):
    tx = rpc("getTransaction", [sig, {"encoding": "json", "maxSupportedTransactionVersion": 1}])
    if tx is None:
        return 0, 0
    mints = sorted({b["mint"] for b in (tx["meta"].get("postTokenBalances") or []) if b["mint"].endswith("pump")})
    rows = []
    for m in mints:
        try:
            rows.append(L.scan_one(rpc, m, ts))
        except Exception as e:  # noqa: BLE001
            rows.append({"mint": m, "error": repr(e)[:120]})
    with lock:
        with open(GRADS_OUT, "a", encoding="utf-8") as f:
            f.write(json.dumps({"sig": sig, "ts": ts, "mints": mints}) + "\n")
        with open(SCAN_OUT, "a") as f:
            for r in rows:
                f.write(json.dumps(r) + "\n")
    return len(rows), sum(1 for r in rows if r.get("first_slot_sol", 0) >= L.THRESH)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--days", type=float, default=30)
    ap.add_argument("--minutes", type=float, default=9)
    ap.add_argument("--threads", type=int, default=12)
    ap.add_argument("--rps", type=float, default=3.8)
    a = ap.parse_args()
    t0 = time.time()
    deadline = t0 + a.minutes * 60
    rpc = FastRpc(a.rps)
    idx = index_back(rpc, a.days, min(deadline, t0 + 90))
    done = H.load_grads()
    scanned = L.load_scan()
    todo = sorted(((s, t) for s, t in idx["sigs"].items() if t < UNSEEN_BEFORE and s not in done),
                  key=lambda st_: -st_[1])                  # newest-first: grow a contiguous block back in time
    # also retry unseen-period graduates whose scan failed earlier
    retry = [(r["sig"], r["ts"]) for r in done.values()
             if r["ts"] < UNSEEN_BEFORE and any(m not in scanned for m in r["mints"])]
    todo = retry + todo
    lock = threading.Lock()
    n = q = k = 0
    with cf.ThreadPoolExecutor(a.threads) as ex:
        futs = {}
        it = iter(todo)
        while True:
            while len(futs) < a.threads * 2 and time.time() < deadline - 20:
                try:
                    s, t = next(it)
                except StopIteration:
                    break
                futs[ex.submit(work, rpc, s, t, lock)] = s
            if not futs:
                break
            fin, _ = cf.wait(futs, return_when=cf.FIRST_COMPLETED)
            for f in fin:
                futs.pop(f)
                a_, b_ = f.result()
                n += a_
                q += b_
                k += 1
    mins = (time.time() - t0) / 60
    H.log(f"backfill: {k} graduations, {n} coins scanned ({q} fit) in {mins:.1f} min "
          f"[{rpc.calls} calls, {rpc.r429} rate-limited]; {len(todo) - k} graduations left in window")


if __name__ == "__main__":
    main()
