# QA & Anti-Slop

**Purpose.** Nothing is "done" until it has been probed, watched, measured and re-checked. This
playbook is the gate every Seuzet delivery passes through, and the definition of the failure modes
that get a draft rejected.

**Load with:** `playbooks/format-bridges.md` (conversion QA), `upgrades/qa/contact_sheet.py`,
`upgrades/qa/metrics.py`.

**Primary sources:**
- `modules/ffmpeg-skill/SKILL.md` (probe → plan → chain → check → verify → keep originals → look)
- `modules/Gainmotion/shared/reference-skills/kinetic-mograph-master/scripts/qa_and_audio_tools.py` (2 fps sheets, near-static %, mean jerk on center crop)
- `modules/Gainmotion/shared/reference-skills/kinetic-mograph-master/references/claude-thought-playbook.md` §7
- `modules/video-shotcraft/references/final-review.md`, `aesthetic-rules.md`
- `modules/hyperframes-skill/SKILL.md` (verified render contract)
- `modules/OpenMontage/.agents/skills/character-animation-qa/SKILL.md`
- `modules/OpenChatCut/src/agent/skills/verification/SKILL.md`, `cut-review/SKILL.md`

---

## 1. The non-negotiable gate

```
PROBE → WATCH → MEASURE → FIX → RE-RENDER → PROVE
```

An agent may not say "done", "finished", "ready" or "exported" without the artifacts in §7.
If vision is unavailable, say **"the pixels were not inspected"** — never imply you watched it.

---

## 2. Probe first (always)

```bash
ffprobe -v error -show_entries format=duration,size,bit_rate,format_name \
  -show_entries stream=index,codec_type,codec_name,width,height,r_frame_rate,avg_frame_rate,
    pix_fmt,color_space,color_transfer,color_primaries,sample_rate,channels,channel_layout,
    nb_frames,duration -of json OUT.mp4
```

Check and record:

| Field | Expected | Fail action |
|---|---|---|
| duration | matches plan ±1 frame | re-render / trim |
| r_frame_rate == avg_frame_rate | constant fps | conform with `fps` filter |
| nb_frames | `round(duration*fps)` | re-render |
| width/height | target canvas | re-encode |
| pix_fmt | `yuv420p` for delivery; `yuva444p10le` for alpha | convert |
| color_* | Rec.709 for SDR delivery | tag/convert correctly |
| audio sample_rate | 48000 | resample |
| audio channels | 2 (or intended) | remix |

Remuxing is not rendering: `ffprobe` on the master and on the delivered file are different checks.
Probe the file you are about to hand over.

---

## 3. Watch it (contact sheets)

A 60 fps 30 s edit is 1,800 frames. You cannot view them one by one, but you can view 60.

```
# 2 fps overview (structure, palette, black frames)
ffmpeg -i out.mp4 -vf "fps=2,scale=320:-1,tile=8x6" -frames:v 1 sheet_2fps.png

# 6 fps on transitions/morphs (mechanics)
ffmpeg -i out.mp4 -ss 3.0 -t 2.0 -vf "fps=12,scale=480:-1,tile=6x4" -frames:v 1 morph.png
```

Rules from the source QA tool:

- **Pass 1 at 2 fps** — global structure: scene count, order, pacing, palette, contrast beats.
- **Pass 2 at 6–12 fps on key transitions** — log subject, transform type, duration, easing,
  overlap %, and the visual bridge into the next scene.
- **Always inspect the center 50%×50% crop.** Full-frame metrics are masked by slow background
  gradients and bottom waveforms; the main subject can be frozen while the whole frame "moves".

Look for, on every sheet:

- [ ] black or blank frames (unintended)
- [ ] frozen/stalled shots longer than the plan
- [ ] edge clipping and elements leaving safe area
- [ ] ghost text / double exposure from a bad crossfade
- [ ] unreadable type (too small, too fast, low contrast)
- [ ] repeated identical frames at a cut (accidental freeze)
- [ ] color jumps between shots in the same section
- [ ] logo/watermark collisions

---

## 4. Measure it (numbers, not vibes)

The source harness reports, per sampling FPS:

```
FULL FRAME         : mean_diff, near_static %, mean_jerk
CENTER (50%x50%)   : mean_diff, near_static %, mean_jerk
```

Definitions: `diff` = mean absolute inter-frame pixel difference; `near_static` = % of frame pairs
whose diff is below threshold (default 0.15); `jerk` = second difference of motion (changes in
velocity, i.e. acceleration spikes).

Thresholds that map to "this reads as a slideshow":

| Metric (center crop, sampled at 10 fps) | Good | Warning | Reject |
|---|---|---|---|
| near_static % | < 8% | 8–18% | > 18% (unless the piece is intentionally still) |
| mean_diff | 0.03–0.25 | 0.01–0.03 or 0.25–0.4 | < 0.01 (frozen) or > 0.4 (chaos) |
| mean_jerk | low, with spikes only at impacts | moderate | uniformly high (jittery, no weight) |

Never compare metrics across sampling rates: 10 fps and 30 fps are not equivalent. Fix the
sampling rate in the project's QA record.

For rhythm, also measure: cut count per section, average shot length, longest hold, and the
variance of shot lengths. Uniform shot lengths across a whole section = metronome edit.

---

## 5. Sync checks

- **Audio/video offset:** find three transients (first hit, mid drop, final hit) and verify each
  visual hit is within ±1 frame (16.7 ms at 60 fps). At 30 fps, ±1 frame = 33 ms; that is the limit.
- **Lyrics:** each word's visual onset within ±2 frames of its measured timing; the last word of a
  line resolves before the line exits.
- **Captions:** reading speed ≤ 20 chars/s; minimum 0.6 s per line; no line split mid-word.
- **Long-form drift:** check sync at 0%, 50%, 100% of duration. A single offset at the end means
  a frame-rate mismatch, not a bad edit.

---

## 6. Visual quality checklist (per shot, on real frames)

**Composition**
- [ ] Subject not dead-center in every shot (unless the style demands it).
- [ ] Headroom/lead room consistent with motion direction.
- [ ] Horizon level unless tilt is intentional and consistent.
- [ ] No accidental crop of hands, faces, product edges.

**Motion**
- [ ] Every move has a curve from the vocabulary; no linear camera.
- [ ] Overlap ≥ 65% between chained moves, or a deliberate hold.
- [ ] Motion blur direction matches motion; no isotropic blur on a whip.
- [ ] No sub-pixel shimmer on static type (snap position to whole pixels where possible).
- [ ] No 1-frame flashes from keyframe pairs at the same time.

**Type**
- [ ] Cap height ≥ 28 px at 1080×1920; contrast ≥ 4.5:1 body / 3:1 hero.
- [ ] No letter collisions at animated tracking extremes.
- [ ] Fonts embedded/available; CJK glyphs present (no tofu boxes).
- [ ] Type sits in the camera's space, not pasted on top, when the scene moves.

**Color/VFX**
- [ ] One grade family per section; skin tones consistent.
- [ ] Glow only on highlights; halation warm, bloom neutral.
- [ ] Grain present at final resolution and animated.
- [ ] No static chromatic aberration, no static overlay, no double LUT.
- [ ] Vignette subtle and consistent.

**Audio**
- [ ] Integrated loudness on target ±1 LU; true peak ≤ −1 dBTP.
- [ ] No clipping, no DC offset, no abrupt end.
- [ ] Music ducked under voice; intelligible on a phone speaker.
- [ ] SFX not colliding; impacts 1–2 frames early; silence before the drop.

---

## 7. Proof packet (what "done" means)

Deliver, alongside the file:

1. `ffprobe` JSON of the **delivered** file.
2. A 2 fps contact sheet PNG **and** one 12 fps sheet over the most complex transition.
3. The metrics block (near_static %, mean_diff, mean_jerk, center crop) with sampling FPS.
4. A one-paragraph edit decision summary: structure, anchors, holds, engine(s), bakes.
5. The known-limitations list: approximated effects, unverified platforms, anything not inspected.
6. `MERGE_MANIFEST`-style provenance if assets came from modules (path + license note).

A delivery without 1–3 is a draft, not a delivery.

---

## 8. Anti-slop rejection list

Reject the draft if **any** of these is true:

1. **Uniform cut rate** for more than 4 bars with no density arc.
2. **No held shot** in a piece longer than 15 s.
3. **Hook after 3 s** in a short-form edit.
4. **Every transition is a visible effect** (more than ~20% of cuts).
5. **Linear camera motion** or UI-default easing anywhere.
6. **Camera stops dead** between chained moves (no overlap).
7. **Impacts without anticipation** or **without recovery**.
8. **Type that could be a static lower-third** — no choreography, no camera participation.
9. **Text unreadable** at phone size or on screen < 0.18 s per word.
10. **Default font pairing** (two neutrals) or more than two expressive faces.
11. **Stock LUT per clip** instead of one grade family per section.
12. **Static overlays** presented as motion design.
13. **Audio louder than −1 dBTP** or off-target by > 1 LU.
14. **Slideshow metrics** (center near_static > 18%) in a piece that claims kinetic editing.
15. **Claims not supported by footage** (captions inventing facts).
16. **Baked deliverable presented as editable** without labeling.
17. **"Done" without probing and viewing** the delivered file.

---

## 9. Independent review (fresh context)

The strongest QA is an agent that did not make the edit. Give it only:

- the delivered MP4 and keyframes/contact sheets,
- the brief and the required beats/claims,
- the shot plan and SFX plan,
- the style tokens (palette, type, motion character),
- this checklist.

Withhold the reasoning, the excuses, and the change history. Ask for a verdict per section:
**PASS / PASS WITH NOTES / FAIL**, with frame numbers. The reviewer must be allowed to say
"cannot verify" when an input is missing — never guess.

---

## 10. Tool routing

| Check | Tool | Path |
|---|---|---|
| Probe / conform / loudness / verify | ffmpeg-skill | `modules/ffmpeg-skill/SKILL.md` |
| Contact sheets + motion metrics | Gainmotion QA script | `modules/Gainmotion/shared/reference-skills/kinetic-mograph-master/scripts/qa_and_audio_tools.py` |
| Seuzet QA harness | this repo | `upgrades/qa/contact_sheet.py`, `upgrades/qa/metrics.py` |
| Render self-verification | hyperframes-skill | `modules/hyperframes-skill/SKILL.md` |
| Story/completeness review | video-shotcraft | `modules/video-shotcraft/references/final-review.md` |
| Cut review / timeline audit | OpenChatCut | `modules/OpenChatCut/src/agent/skills/cut-review/SKILL.md` |
| Character/animation QA | OpenMontage | `modules/OpenMontage/.agents/skills/character-animation-qa/SKILL.md` |
| AE comp audit | adobe-agent-skills | `modules/adobe-agent-skills/skills/after-effects/references/inspect.md` |
