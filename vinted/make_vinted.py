#!/usr/bin/env python3
"""Build "trying vinted reselling" profit-counter videos.

Format (copied from @knight.resells): a hook clip with small white caption,
then quick ~1s lifestyle cuts, each with a big red (loss) or green (profit)
running total in the middle of the screen. Sound comes from the reference video.

Usage: python3 make_vinted.py videos.json out_dir
"""
import json
import subprocess
import sys
from pathlib import Path

W, H, FPS = 1080, 1920, 24
FONT_CAP = "/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"
FONT_NUM = "/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
RED, GREEN = "0xF0222B", "0x35E03A"


def esc(t):
    return t.replace("\\", "\\\\").replace(":", "\\:").replace("'", "’").replace("%", "\\%")


def wrap(text, n=30):
    words, lines, cur = text.split(), [], ""
    for w in words:
        if len(cur) + len(w) + 1 > n and cur:
            lines.append(cur)
            cur = w
        else:
            cur = (cur + " " + w).strip()
    lines.append(cur)
    return lines


def build(video, clips, sound, out):
    inputs, filters, labels = [], [], []
    srcs = {}
    for seg in video["segments"]:
        c = clips[seg["clip"]]
        if c["file"] not in srcs:
            srcs[c["file"]] = len(srcs)
            inputs += ["-i", c["file"]]
    sound_idx = len(srcs)
    inputs += ["-i", sound]

    total = 0.0
    for i, seg in enumerate(video["segments"]):
        c = clips[seg["clip"]]
        dur = seg.get("dur", c["end"] - c["start"])
        start = c["start"] + seg.get("offset", 0)
        zoom = seg.get("zoom", 1.0)
        f = (f"[{srcs[c['file']]}:v]trim={start}:{start + dur},setpts=PTS-STARTPTS,fps={FPS},"
             f"scale={int(W * zoom)}:{int(H * zoom)}:force_original_aspect_ratio=increase,"
             f"crop={W}:{H}:(iw-{W})*{c.get('x', 0.5)}:(ih-{H})/2,setsar=1")
        if "wipe" in c:  # cover text burned into the source footage
            x, y, w, h = c["wipe"]
            f = f.replace(f"setpts=PTS-STARTPTS,", f"setpts=PTS-STARTPTS,delogo=x={x}:y={y}:w={w}:h={h},", 1)
        if seg.get("flip"):
            f += ",hflip"
        if "caption" in seg:
            lines = wrap(seg["caption"])
            top = 886 - (len(lines) * 58) // 2
            for j, line in enumerate(lines):
                y = top + j * 58
                f += (f",drawtext=fontfile={FONT_CAP}:text='{esc(line)}':fontsize=46:fontcolor=white:"
                      f"borderw=3:bordercolor=black@0.85:x=(w-text_w)/2:y={y}")
        if "amount" in seg:
            a = seg["amount"]
            txt = (f"+{a}£" if a > 0 else f"-{abs(a)}£")
            col = GREEN if a > 0 else RED
            f += (f",drawtext=fontfile={FONT_NUM}:text='{txt}':fontsize=110:fontcolor={col}:"
                  f"borderw=7:bordercolor=0x111111:x=(w-text_w)/2:y=884-text_h/2")
        filters.append(f + f"[v{i}]")
        labels.append(f"[v{i}]")
        total += dur

    filters.append("".join(labels) + f"concat=n={len(labels)}:v=1:a=0[vout]")
    filters.append(f"[{sound_idx}:a]aloop=loop=-1:size=2e9,atrim=0:{total},asetpts=PTS-STARTPTS,"
                   f"afade=t=out:st={max(total - 0.3, 0)}:d=0.3[aout]")
    cmd = ["ffmpeg", "-y", "-v", "error", *inputs, "-filter_complex", ";".join(filters),
           "-map", "[vout]", "-map", "[aout]", "-c:v", "libx264", "-preset", "medium", "-crf", "18",
           "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(out)]
    subprocess.run(cmd, check=True)
    return total


def main():
    cfg = json.load(open(sys.argv[1]))
    out_dir = Path(sys.argv[2])
    out_dir.mkdir(parents=True, exist_ok=True)
    for v in cfg["videos"]:
        out = out_dir / f"{v['name']}.mp4"
        t = build(v, cfg["clips"], cfg["sound"], out)
        print(f"{out.name}: {t:.1f}s")


if __name__ == "__main__":
    main()
