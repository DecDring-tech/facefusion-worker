"""Download XAU/USD one-minute candles (BID and ASK) from Dukascopy's public datafeed, newest first, with a few
parallel workers and polite pacing. Raw day files are cached in data/m1_raw/, then merged into data/m1/YYYY-MM.json:
rows = [unix_time, bid_open, bid_high, bid_low, bid_close, ask_open, ask_high, ask_low, ask_close, volume].
Usage: python dukascopy_m1.py START_DATE [WORKERS]"""
import datetime as dt
import json
import lzma
import os
import struct
import sys
import threading
import time
from concurrent.futures import ThreadPoolExecutor

import requests

HERE = os.path.dirname(os.path.abspath(__file__))
SYMBOL = os.environ.get("SYMBOL", "XAUUSD")
SCALE = float(os.environ.get("SCALE", "1000"))     # Dukascopy integer price scale (XAUUSD 1000, EURUSD 100000, USDJPY 1000)
SUF = "" if SYMBOL == "XAUUSD" else "_" + SYMBOL
RAW = os.path.join(HERE, "data", "m1_raw" + SUF)
OUT = os.path.join(HERE, "data", "m1" + SUF)
os.makedirs(RAW, exist_ok=True)
os.makedirs(OUT, exist_ok=True)
START = dt.date.fromisoformat(sys.argv[1] if len(sys.argv) > 1 else "2023-01-01")
WORKERS = int(sys.argv[2]) if len(sys.argv) > 2 else 4
local = threading.local()


def sess():
    if not hasattr(local, "s"):
        local.s = requests.Session()
        local.s.headers["User-Agent"] = "Mozilla/5.0"
    return local.s


def fetch(d, side):
    path = os.path.join(RAW, f"{d}_{side}.bin")
    if os.path.exists(path):
        return True
    u = f"https://datafeed.dukascopy.com/datafeed/{SYMBOL}/{d.year}/{d.month-1:02d}/{d.day:02d}/{side}_candles_min_1.bi5"
    for k in range(6):
        try:
            r = sess().get(u, timeout=40)
            if r.status_code == 404:
                open(path, "wb").close()
                return True
            if r.status_code != 200:
                time.sleep(10 * (k + 1))
                continue
            raw = lzma.decompress(r.content) if r.content else b""
            open(path, "wb").write(raw)
            time.sleep(1.5)
            return True
        except Exception:
            time.sleep(4 * (k + 1))
    return False


def job(d):
    ok = fetch(d, "BID") and fetch(d, "ASK")
    return d, ok


def merge():
    months = {}
    for f in sorted(os.listdir(RAW)):
        if not f.endswith("_BID.bin"):
            continue
        ds = f[:10]
        a_path = os.path.join(RAW, ds + "_ASK.bin")
        if not os.path.exists(a_path):
            continue
        d = dt.date.fromisoformat(ds)
        base = int(dt.datetime(d.year, d.month, d.day, tzinfo=dt.timezone.utc).timestamp())
        b = list(struct.iter_unpack(">5if", open(os.path.join(RAW, f), "rb").read()))
        a = {t: (o, c, l, h) for t, o, c, l, h, v in struct.iter_unpack(">5if", open(a_path, "rb").read())}
        rows = months.setdefault(d.strftime("%Y-%m"), [])
        for t, o, c, l, h, v in b:
            x = a.get(t)
            if x and v > 0:
                ao, ac, al, ah = x
                rows.append([base + t, o / SCALE, h / SCALE, l / SCALE, c / SCALE, ao / SCALE, ah / SCALE, al / SCALE, ac / SCALE, round(v, 2)])
    for mth, rows in months.items():
        rows.sort()
        json.dump(rows, open(os.path.join(OUT, mth + ".json"), "w"))
    return {k: len(v) for k, v in months.items()}


if __name__ == "__main__":
    days = []
    d = dt.date.today() - dt.timedelta(days=1)
    while d >= START:
        if d.weekday() != 5:
            days.append(d)
        d -= dt.timedelta(days=1)
    done = fail = 0
    with ThreadPoolExecutor(WORKERS) as ex:
        for d, ok in ex.map(job, days):
            done += ok
            fail += not ok
            if (done + fail) % 25 == 0:
                print(f"{dt.datetime.now():%H:%M:%S} {done} days ok, {fail} failed, at {d}", flush=True)
    print("merging...", flush=True)
    m = merge()
    print("done", sum(m.values()), "bars in", len(m), "months; failed days:", fail, flush=True)
