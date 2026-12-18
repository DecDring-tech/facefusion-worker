"""Background research runner: works through gold-research/queue.json non-stop, one experiment at a time.

queue.json = [{"id": "...", "cmd": "shell command run from gold-research/", "done": false}, ...]
Each finished experiment's output is saved to results/<id>.txt and the item is marked done (with timestamps).
A heartbeat line is appended to runner_heartbeat.log every minute so the hourly check can prove there were no gaps.
When the queue is empty it waits and re-reads the file (new work can be added at any time).
Usage: python research_runner.py MAX_MINUTES
"""
import datetime as dt
import json
import os
import subprocess
import sys
import threading
import time

HERE = os.path.dirname(os.path.abspath(__file__))
QUEUE = os.path.join(HERE, "queue.json")
RES = os.path.join(HERE, "results")
HEART = os.path.join(HERE, "runner_heartbeat.log")
os.makedirs(RES, exist_ok=True)
END = time.time() + float(sys.argv[1] if len(sys.argv) > 1 else 110) * 60
state = {"current": "idle"}


def now():
    return dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d %H:%M:%S")


def heartbeat():
    while time.time() < END + 60:
        with open(HEART, "a") as f:
            f.write(f"{now()} alive, working on: {state['current']}\n")
        time.sleep(60)


def load():
    try:
        return json.load(open(QUEUE))
    except (OSError, ValueError):
        return []


def save(q):
    tmp = QUEUE + ".tmp"
    json.dump(q, open(tmp, "w"), indent=1)
    os.replace(tmp, QUEUE)


threading.Thread(target=heartbeat, daemon=True).start()
while time.time() < END:
    q = load()
    item = next((x for x in q if not x.get("done") and not x.get("running")), None)
    if not item:
        state["current"] = "idle (queue empty)"
        time.sleep(30)
        continue
    item["running"] = True
    item["started"] = now()
    save(q)
    state["current"] = item["id"]
    left = max(60, END - time.time())
    try:
        out = subprocess.run(item["cmd"], shell=True, cwd=HERE, capture_output=True, text=True, timeout=left)
        text = out.stdout + ("\nSTDERR:\n" + out.stderr[-3000:] if out.returncode else "")
        status = "ok" if out.returncode == 0 else f"exit {out.returncode}"
    except subprocess.TimeoutExpired:
        text, status = "TIMEOUT (runner time limit) — will be retried next run", "timeout"
    open(os.path.join(RES, f"{item['id']}.txt"), "w").write(f"# {item['id']}\n# cmd: {item['cmd']}\n# {status}, finished {now()}\n\n{text}")
    q = load()
    for x in q:
        if x["id"] == item["id"]:
            x.pop("running", None)
            if status != "timeout":
                x["done"] = True
                x["finished"] = now()
                x["status"] = status
    save(q)
state["current"] = "stopped (time limit)"
