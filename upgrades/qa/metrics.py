#!/usr/bin/env python3
"""Seuzet upgrades / qa / metrics.py

Dependency-free motion metrics for video: mean inter-frame difference,
near-static percentage and mean jerk — on the full frame AND the center crop.
This reproduces the intent of Gainmotion's QA harness without numpy.

Why the center crop matters: slow background gradients, EQ bars and film grain
can keep full-frame metrics "moving" while the actual subject is frozen. The
center 50%x50% is the honest view.

Usage
-----
    python3 metrics.py out.mp4 --fps 10 --center 0.5
    python3 metrics.py out.mp4 --fps 10 --json
    python3 metrics.py out.mp4 --fail-near-static 18 --fail-mean-diff 0.01

Thresholds (center crop, 10 fps) — see playbooks/qa-and-anti-slop.md §4:
    near_static < 8% good, 8-18% warning, > 18% reject for kinetic work
    mean_diff (0..255)  1-60 good; < 0.5 frozen; > 80 chaos
    low_motion < 60% (frames under 2/255)

Exit codes: 0 pass, 1 thresholds failed, 2 tool error.
"""
from __future__ import annotations

import argparse
import json
import math
import shutil
import subprocess
import sys

SAMPLE_W = 96
SAMPLE_H = 54


def die(msg: str) -> "NoReturn":
    print(f"metrics.py: {msg}", file=sys.stderr)
    raise SystemExit(2)


def fetch_gray(path: str, fps: float, w: int, h: int) -> list[bytes]:
    cmd = [
        "ffmpeg", "-v", "error", "-i", path,
        "-vf", f"fps={fps},scale={w}:{h}:flags=area,format=gray",
        "-f", "rawvideo", "-pix_fmt", "gray", "-",
    ]
    res = subprocess.run(cmd, capture_output=True)
    if res.returncode != 0:
        die(f"ffmpeg failed: {res.stderr.decode('utf-8', 'ignore').strip()[:400]}")
    frame = w * h
    data = res.stdout
    return [data[i:i + frame] for i in range(0, len(data) - frame + 1, frame)]


def crop_center(frame: bytes, w: int, h: int, ratio: float) -> bytes:
    cw, ch = int(w * ratio), int(h * ratio)
    x0, y0 = (w - cw) // 2, (h - ch) // 2
    rows = []
    for y in range(y0, y0 + ch):
        start = y * w + x0
        rows.append(frame[start:start + cw])
    return b"".join(rows)


def diffs(frames: list[bytes]) -> list[float]:
    out = []
    for a, b in zip(frames, frames[1:]):
        n = len(a)
        if not n:
            continue
        s = 0
        for i in range(n):
            d = a[i] - b[i]
            s += d if d >= 0 else -d
        out.append(s / n)  # 0..255, same scale as the source harness
    return out


def summarize(ds: list[float], thresh: float = 0.15) -> dict:
    if not ds:
        return {"frames": 0}
    mean = sum(ds) / len(ds)
    near = sum(1 for d in ds if d < thresh) / len(ds) * 100.0
    jerks = [abs(ds[i] - ds[i - 1]) for i in range(1, len(ds))]
    jerk = sum(jerks) / len(jerks) if jerks else 0.0
    sd = math.sqrt(sum((d - mean) ** 2 for d in ds) / len(ds))
    low = sum(1 for d in ds if d < 2.0) / len(ds) * 100.0
    return {
        "frames": len(ds) + 1,
        "pairs": len(ds),
        "mean_diff": round(mean, 3),
        "diff_sd": round(sd, 3),
        "near_static_pct": round(near, 2),
        "low_motion_pct": round(low, 2),
        "mean_jerk": round(jerk, 3),
        "max_diff": round(max(ds), 3),
        "scale": "0..255",
    }


def verdict(c: dict) -> tuple[str, list[str]]:
    notes = []
    if c.get("frames", 0) < 3:
        return "unknown", ["too few frames sampled"]
    if c["near_static_pct"] > 18:
        notes.append(f"center near_static {c['near_static_pct']}% > 18% (duplicate frames / slideshow risk)")
    elif c["near_static_pct"] > 8:
        notes.append(f"center near_static {c['near_static_pct']}% (warning band 8-18%)")
    if c["mean_diff"] < 0.5:
        notes.append(f"center mean_diff {c['mean_diff']} < 0.5/255 (frozen subject)")
    elif c["mean_diff"] > 80:
        notes.append(f"center mean_diff {c['mean_diff']} > 80/255 (chaos / no focal control)")
    if c["mean_jerk"] > 12:
        notes.append(f"center mean_jerk {c['mean_jerk']} is high (jitter without weight)")
    if c.get("low_motion_pct", 0) > 60:
        notes.append(f"center low-motion frames {c['low_motion_pct']}% > 60% (mostly static)")
    return ("fail" if any("risk" in n or "frozen" in n or "chaos" in n or "jitter" in n for n in notes)
            else "warn" if notes else "pass"), notes


def main() -> int:
    ap = argparse.ArgumentParser(description="Motion metrics (near-static %, jerk) without numpy")
    ap.add_argument("input")
    ap.add_argument("--fps", type=float, default=10.0)
    ap.add_argument("--center", type=float, default=0.5)
    ap.add_argument("--threshold", type=float, default=0.15, help="near-static threshold on 0..255 diffs")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--fail-near-static", type=float, default=None)
    ap.add_argument("--fail-mean-diff", type=float, default=None, help="fail if center mean_diff below this (0..255)")
    args = ap.parse_args()

    if not shutil.which("ffmpeg"):
        die("ffmpeg not found")

    frames = fetch_gray(args.input, args.fps, SAMPLE_W, SAMPLE_H)
    if not frames:
        die("no frames decoded")

    full = summarize(diffs(frames), args.threshold)
    ratio = min(1.0, max(0.1, args.center))
    center_frames = [crop_center(f, SAMPLE_W, SAMPLE_H, ratio) for f in frames]
    center = summarize(diffs(center_frames), args.threshold)

    v, notes = verdict(center)
    report = {
        "input": args.input,
        "sampling_fps": args.fps,
        "sample_size": f"{SAMPLE_W}x{SAMPLE_H}",
        "center_ratio": ratio,
        "full_frame": full,
        "center": center,
        "verdict": v,
        "notes": notes,
        "warning": "never compare metrics across sampling rates; record the fps with the number.",
    }

    if args.json:
        print(json.dumps(report, indent=2))
    else:
        print(f"{args.input}  @{args.fps} fps  center {int(ratio*100)}%")
        print(f"  FULL   mean_diff={full['mean_diff']:.3f}  near_static={full['near_static_pct']:.2f}%  jerk={full['mean_jerk']:.3f}")
        print(f"  CENTER mean_diff={center['mean_diff']:.3f}  near_static={center['near_static_pct']:.2f}%  jerk={center['mean_jerk']:.3f}")
        print(f"  verdict: {v}")
        for n in notes:
            print(f"    - {n}")

    failed = False
    if args.fail_near_static is not None and center["near_static_pct"] > args.fail_near_static:
        failed = True
    if args.fail_mean_diff is not None and center["mean_diff"] < args.fail_mean_diff:
        failed = True
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
