# CapCut / JianYing Draft Keyframes & Speed Curves

**Upgrades:** `capcut-mcp` (tool-call level, no timing math) and the draft export in
`video-shotcraft` (structure only, no motion vocabulary). This document adds the numbers: µs-safe
time math, curve recipes, keyframe spacing, lane packing and the bake boundary.

**Source of truth for the draft API:** `modules/video-shotcraft/references/jianying-export.md`
(pyJianYingDraft 0.3.x, Mac JianYing 11.2 tested). Verify any API not shown there before relying on it.

---

## 1. The two invariants

1. **Microseconds, and round the *endpoints*, never the duration.**
   ```python
   def f2us(frames, fps): return round(frames * 1_000_000 / fps)

   start = f2us(f0, FPS)
   dur   = f2us(f1, FPS) - start     # subtract after rounding both ends
   ```
   Rounding start and duration separately creates 1 µs gaps that pyJianYingDraft rejects with
   `SegmentOverlap`.

2. **One segment per shot.** Cut the plate at every shot boundary so each shot can be retimed,
   reordered or deleted. A single long segment destroys editability.

---

## 2. Speed curves on a segment

CapCut applies speed per segment (and per keyframe pair in newer builds). The physics that reads as
a "velocity edit" is the three-part gesture from `playbooks/molob-flow-and-graphs.md` §2.1:

| Phase | Frames (60 fps) | Speed | Curve into it |
|---|---|---|---|
| Pre-roll | 2–4 | 0.6–0.9x | `amTail` |
| Snap | 1–2 | 3–6x | `linear` (must be instant) |
| Settle | 4–8 | 0.5 → 1x | `amSmooth` |

Because CapCut's speed is piecewise-constant per keyframe pair, **express the ramp as 3–4 segments
of the same source material**, not as one segment with a "curve preset". Presets give you a smooth
bell, not a snap.

```python
# pseudo-draft: split one source range into three retimed segments
for (s0, s1, speed) in [(0, 6, 0.75), (6, 9, 4.0), (9, 20, 0.9)]:
    rng = draft.Timerange(f2us(s0), f2us(s1) - f2us(s0))
    seg = draft.VideoSegment(material, rng, source_timerange=rng)
    # `speed` lives on the segment in 0.3.x; confirm the attribute name for your build
    seg.speed = speed
    script.add_segment(seg, "plate")
```

If the installed version exposes `speed` only at construction, pass it in the constructor; if it
exposes keyframed speed, use **two** keys (start speed, end speed) with a bezier handle matching
`slam` for the snap and `amSmooth` for the settle.

**Frame budget check:** a 4-frame snap at 6x consumes 24 source frames. If the shot is only 18
source frames long, the snap eats the whole shot — shorten the snap to 2 frames or 3x.

---

## 3. Keyframes that survive the round trip

CapCut stores transforms as normalized values, so design in **percent / normalized units**, not
pixels:

| Property | Unit | Example |
|---|---|---|
| position_x | [−1, 1] canvas | 0.15 = 15% right of center |
| position_y | [−1, 1], **up positive** | −0.6 = lower third |
| scale | 1.0 = fit | 1.08 = 8% punch |
| rotation | degrees | 2.5 |
| opacity | 0..1 | 0.85 |
| volume | 0..1 or dB in some builds | 0.72 |

Conversion from a 1080×1920 design:

```
x_norm = (x_px - 540) / 540
y_norm = (960 - y_px) / 960      # y is up-positive
```

Impact recipe in draft units (60 fps), matching the impact envelope:

```
frame  hit-6 : scale 0.985, y +0.004   (anticipation)
frame  hit-1 : scale 0.985
frame  hit   : scale 1.10, rotation 0.6 (impact)
frame  hit+3 : scale 1.015, rotation -0.2 (decay)
frame  hit+14: scale 1.0, rotation 0   (recovery)
```

Keep keyframe count low: CapCut's UI becomes unusable above ~8 keys per property, and the draft
gets huge. If a move needs more resolution, **bake it into the plate** and keep only the segment
speed editable.

---

## 4. Text tracks

- **One text segment = one style.** A bilingual caption needs two tracks (Chinese large, English
  small) — a single segment cannot hold two sizes.
- `TextStyle(size=…)` is approximately percent of canvas height: `size 15 ≈ 150 px @ 1080p`, so
  `size ≈ css_px / 10.8` (64 px → 6.0). Verify by exporting one frame.
- Position: `ClipSettings(transform_y=t)` is half-height normalized; `screen_y = (H/2) * (1 − t)`.
  Bottom caption band: t ≈ −0.70 … −0.83.
- Scrim: `TextBackground(color="#FFFFFF", alpha=0.82, round_radius=0.35)`; colors passed as
  normalized floats or hex depending on build — check the signature.
- Burned-in display type (slam, mask, per-letter) stays baked. Splitting it into native text loses
  the animation; offer the trade-off, don't decide silently.

---

## 5. Audio lanes

Same-track audio segments cannot overlap. Pack SFX greedily:

```python
lanes, placed = [], []
for start, dur, mat, vol in sorted(sfx):
    lane = next((i for i, end in enumerate(lanes) if end <= start), len(lanes))
    if lane == len(lanes): lanes.append(0)
    lanes[lane] = start + dur
    placed.append((lane, start, dur, mat, vol))
```

- BGM on its own track at 0.72, ducked by automation or by lowering the bed 6–12 dB under VO.
- SFX peak placement: `start = beat_frame - round(peak_seconds * fps)` for samples with a lead-in.
- Music must not be retimed with the video; keep it on a clean track.

---

## 6. The bake boundary (say it out loud)

| Editable | Baked |
|---|---|
| Shot order, trims, per-shot speed | Per-frame camera, particles, 3D |
| Caption copy, size, color | Custom type entrances/lockups |
| SFX/BGM replacement, levels | Blends that need effect stacks |
| Overlay position/scale | Procedural Shader/WebGL output |

Deliver the **plate** (no text, no SFX, no BGM) plus the draft, and tell the user which parts are
baked. A draft that claims to be editable but hides a flattened title is worse than an honest MP4.

---

## 7. Install and verify

1. Build into a staging folder (`DraftFolder(STAGING)`), then install into the real draft library
   (`mac_draft.py` / `windows_draft.py`). Installation is a separate, idempotent step.
2. Close CapCut before touching the draft library.
3. Open the draft once and check: duration, first/last frame, caption position, SFX sync at three
   points, and that the plate cuts land on the intended frames.
4. JianYing encrypts drafts on open — the conversion is one-way. Re-run the installer to change
   anything; never edit the opened draft.
