"""Render the 10 motivation videos (silent) + a voice-over script with timings for each."""
import sys
from multiprocessing import Pool
from pathlib import Path

from engine import render
from scripts import VIDEOS

OUT = Path(__file__).parent / "out"


def one(name):
    timings, total = render(VIDEOS[name], str(OUT / f"{name}.mp4"))
    lines = [f"{name}  ({total:.1f}s, no sound - add your voice-over)", ""]
    for a, b, text in timings:
        lines.append(f"{a:5.1f}s - {b:5.1f}s   {text}")
    (OUT / f"{name}.txt").write_text("\n".join(lines) + "\n")
    return name, total


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    names = sys.argv[1:] or list(VIDEOS)
    with Pool(4) as p:
        for name, total in p.imap_unordered(one, names):
            print(f"{name}: {total:.1f}s", flush=True)
