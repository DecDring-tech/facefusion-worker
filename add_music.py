#!/usr/bin/env python3
"""Put a music track under a video, starting the track at its first loud section (the drop).

Usage: add_music.py video.mp4 track.mp3 out.mp4 [loudness_LUFS]
"""
import subprocess
import sys

import numpy as np


def drop_offset(track, max_start=40.0):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", track, "-t", str(max_start + 10), "-ac", "1", "-ar", "8000",
                          "-f", "s16le", "-"], capture_output=True).stdout
    x = np.frombuffer(raw, np.int16).astype(np.float32)
    win = 4000  # 0.5s
    rms = np.array([np.sqrt(np.mean(x[i:i + win] ** 2)) for i in range(0, len(x) - win, win)])
    if not len(rms):
        return 0.0
    thr = 0.8 * rms.max()
    idx = int(np.argmax(rms >= thr))
    return min(idx * 0.5, max_start)


def main():
    video, track, out = sys.argv[1:4]
    lufs = float(sys.argv[4]) if len(sys.argv) > 4 else -14
    dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", video],
                               capture_output=True, text=True).stdout)
    off = drop_offset(track)
    af = (f"atrim=start={off}:duration={dur},asetpts=PTS-STARTPTS,loudnorm=I={lufs}:TP=-1.5:LRA=11,"
          f"afade=t=in:d=0.05,afade=t=out:st={max(dur - 0.8, 0)}:d=0.8")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", video, "-i", track, "-filter_complex", f"[1:a]{af}[a]",
                    "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest",
                    "-movflags", "+faststart", out], check=True)
    print(f"{out}: music from {off:.1f}s")


if __name__ == "__main__":
    main()
