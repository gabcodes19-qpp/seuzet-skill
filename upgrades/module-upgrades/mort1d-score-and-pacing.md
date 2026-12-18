# Upgrade: Mort1d motion-graphics — score, pacing and the "showreel bar" made executable

**Source (untouched):** `modules/motion-graphics-skills/skills/motion-graphics/SKILL.md` +
scripts (HTML scenes rendered in headless Chrome, original score on the same beat grid).

**What the source does well:** a complete pipeline with a real bar ("a motion designer's
showreel"), self-composed audio, frame-by-frame capture with sub-frame motion blur, and honest
delivery specs (1080p60, H.264+AAC, −14 LUFS, ≤ −1 dBTP).

**The gap:** the score is composed per video, but the *picture* has no shared timing vocabulary with
the score beyond "same beat grid". The result is often musically synced and rhythmically flat:
cuts land on beats, but nothing accelerates, anticipates or recovers.

## Upgrade: one timing contract shared by picture and score

### 1. Emit a machine-readable timing contract

```json
{
  "bpm": 128, "fps": 60, "offset_s": 0.0538,
  "sections": [
    {"name": "intro",  "start": 0.0,  "end": 2.1,  "density": "sparse"},
    {"name": "build",  "start": 2.1,  "end": 3.6,  "density": "dense"},
    {"name": "predrop","start": 3.6,  "end": 4.3,  "density": "rest"},
    {"name": "chorus", "start": 4.3,  "end": 7.5,  "density": "dense"}
  ],
  "anchors": [0.4, 4.3, 11.0],
  "impacts": [4.3, 11.0],
  "holds": [[7.5, 8.2]]
}
```

Both the HTML scene generator and the score generator read this file. No timing number is typed
twice.

### 2. Score to the same envelope as the picture

- Riser ends on the anchor frame, not "near" it.
- Sub drop starts on the impact frame; impact hit is 2 frames early (perceptual lead).
- During holds, the score thins (remove hats, add reverb tail) so the held shot reads as a breath,
  not a gap.
- During dense sections, add one new layer per 4 bars — the picture density and the arrangement
  density rise together.

### 3. Sub-frame motion blur budget

The source renders with real motion blur. Cap it: 180° shutter is the default; 270–360° only on
whip frames. A global 360° shutter makes fast type unreadable and doubles render time.

### 4. Render and QA contract

- Master: 1920×1080 or 1080×1920, 60 fps, H.264 CRF 16–18, AAC 320k, −14 LUFS, ≤ −1 dBTP.
- Plate: silent H.264 render, then `ffmpeg -c:v copy -c:a aac -b:a 192k -shortest` mux — avoids
  audio-server flakiness in headless Chrome.
- QA: `upgrades/qa/contact_sheet.py --fps 2` and `upgrades/qa/metrics.py --fps 10 --center 0.5`.
  Reject if center near-static > 18% or if the longest motionless run > 6 frames.

## Acceptance

- [ ] `timing.json` exists and both picture and score read it.
- [ ] Every impact has a riser that ends on the frame and a hit 2 frames early.
- [ ] Holds thin the arrangement.
- [ ] Shutter ≤ 180° except on whips.
- [ ] Loudness measured on the delivered file.
- [ ] Center-crop metrics attached to the delivery.
