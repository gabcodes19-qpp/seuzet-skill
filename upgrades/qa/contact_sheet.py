#!/usr/bin/env python3
"""Seuzet upgrades / qa / contact_sheet.py

Dependency-free contact sheets and keyframe strips, built on FFmpeg's tile
filter. Upgrade over the numpy-based source harness: no numpy, no PIL, one file.

Examples
--------
    python3 contact_sheet.py out.mp4                       # 2 fps, 8x6, 320px
    python3 contact_sheet.py out.mp4 --fps 12 --start 3 --duration 2 -o morph.png
    python3 contact_sheet.py out.mp4 --center 0.5          # 50% center crop
    python3 contact_sheet.py out.mp4 --frames 0,45,90 -o keys.png

Exit codes: 0 ok, 2 bad input / ffmpeg failure.
"""
from __future__ import annotations

import argparse
import json
import os
import shutil
import subprocess
import sys


def die(msg: str) -> "NoReturn":
    print(f"contact_sheet.py: {msg}", file=sys.stderr)
    raise SystemExit(2)


def probe(path: str) -> dict:
    if not shutil.which("ffprobe"):
        die("ffprobe not found")
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-show_entries", "stream=width,height,r_frame_rate,codec_type",
         "-of", "json", path],
        capture_output=True, text=True,
    )
    if out.returncode != 0:
        die(f"ffprobe failed: {out.stderr.strip()[:300]}")
    return json.loads(out.stdout or "{}")


def build_filter(args, width: int, height: int, is_sheet: bool) -> str:
    parts = []
    if args.start:
        parts.append(f"trim=start={args.start}")
        parts.append("setpts=PTS-STARTPTS")
    if args.duration:
        parts.append(f"trim=duration={args.duration}")
        parts.append("setpts=PTS-STARTPTS")
    if args.frames:
        # select exact frames (comma separated)
        expr = "+".join(f"eq(n\\,{int(f)})" for f in args.frames.split(","))
        parts.append(f"select='{expr}'")
        parts.append("setpts=N/FRAME_RATE/TB")
    else:
        parts.append(f"fps={args.fps}")
    if args.center:
        cw = int(width * args.center)
        ch = int(height * args.center)
        parts.append(f"crop={cw}:{ch}:{(width-cw)//2}:{(height-ch)//2}")
    parts.append(f"scale={args.width}:-2:flags=lanczos")
    if is_sheet:
        parts.append(f"tile={args.cols}x{args.rows}:padding={args.padding}:margin={args.margin}")
    parts.append("format=rgb24")
    return ",".join(parts)


def main() -> int:
    ap = argparse.ArgumentParser(description="Contact sheets and keyframe strips")
    ap.add_argument("input")
    ap.add_argument("-o", "--output", default=None)
    ap.add_argument("--fps", type=float, default=2.0, help="sampling fps (default 2, use 6-12 for morphs)")
    ap.add_argument("--cols", type=int, default=8)
    ap.add_argument("--rows", type=int, default=6)
    ap.add_argument("--width", type=int, default=320, help="per-tile width")
    ap.add_argument("--start", type=float, default=0.0)
    ap.add_argument("--duration", type=float, default=0.0)
    ap.add_argument("--center", type=float, default=0.0, help="crop to center fraction, e.g. 0.5")
    ap.add_argument("--frames", default="", help="explicit frame numbers, comma separated")
    ap.add_argument("--padding", type=int, default=4)
    ap.add_argument("--margin", type=int, default=8)
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()

    if not shutil.which("ffmpeg"):
        die("ffmpeg not found")
    if not os.path.isfile(args.input):
        die(f"input not found: {args.input}")

    meta = probe(args.input)
    stream = next((s for s in meta.get("streams", []) if s.get("codec_type") == "video"), None)
    if not stream:
        die("no video stream")
    w, h = int(stream["width"]), int(stream["height"])
    duration = float(meta.get("format", {}).get("duration", 0) or 0)

    is_sheet = not args.frames
    out = args.output
    if not out:
        tag = f"keys" if args.frames else f"{args.fps:g}fps"
        out = f"{os.path.splitext(os.path.basename(args.input))[0]}-{tag}.png"

    vf = build_filter(args, w, h, is_sheet)
    cmd = ["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", args.input,
           "-vf", vf, "-frames:v", "1", out]
    res = subprocess.run(cmd, capture_output=True, text=True)
    if res.returncode != 0:
        die(f"ffmpeg failed: {res.stderr.strip()[:500]}")

    tiles = (args.cols * args.rows) if is_sheet else len([f for f in args.frames.split(",") if f])
    report = {
        "input": args.input,
        "output": out,
        "source": {"width": w, "height": h, "duration": duration},
        "sampling_fps": None if args.frames else args.fps,
        "frames": args.frames or None,
        "center_crop": args.center or None,
        "tiles": tiles,
        "note": "2 fps for structure, 6-12 fps over transitions; always inspect the center crop too.",
    }
    print(json.dumps(report, indent=2) if args.json else
          f"wrote {out}  ({tiles} tiles, {args.fps if not args.frames else 'explicit'} sampling)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
