# Format Bridges — Remotion ↔ AE ↔ CapCut/JianYing ↔ Alight/AbsentMotion ↔ FFmpeg

**Purpose.** One edit, many targets. This playbook defines what survives each conversion, exact
time/coordinate units, easing translation, and the export chains that keep a cut editable.

**Load with:** `playbooks/qa-and-anti-slop.md` (verify after every hop), `upgrades/` (builders and
converters).

**Primary sources:**
- `modules/video-shotcraft/references/jianying-export.md` (real, tested frame→µs → draft export)
- `modules/video-shotcraft/jianying-export/{mac_draft.py,windows_draft.py}` (install into draft library)
- `modules/capcut-mcp/skills/capcut/SKILL.md` (timeline invariants)
- `modules/AbsentMotion/README.md`, `docs/ALIGHT_COMPATIBILITY.md`, `site/pages/export.md`
- `modules/adobe-agent-skills/skills/after-effects/{SKILL.md,rules/*}` (ExtendScript/expressions)
- `modules/remotion-dev__skills/skills/*`, `modules/hyperframes-skill/SKILL.md`
- `modules/ffmpeg-skill/SKILL.md` + `references/`

---

## 1. The irreducible model

Every engine represents the same five things. Convert these, and the project ports:

| Concept | Remotion | After Effects | CapCut/JianYing | Alight/AbsentMotion | FFmpeg |
|---|---|---|---|---|---|
| Time origin | frame 0 | frame 0 at comp start | microseconds | milliseconds (XML) | PTS seconds |
| Time unit | frames | seconds/frames | **µs** | ms | s / rational |
| Canvas | `width/height` props | comp size | canvas w/h | project w/h | `-s WxH` |
| Layer | React component | layer | segment on track | layer in scene | filter chain |
| Transform | CSS/`style` | Transform group | keyframed properties | keyframed properties | `scale,crop,rotate` |
| Opacity | `opacity` | Opacity | opacity keyframes | opacity | `format=rgba,colorchannelmixer` |
| Easing | `Easing.bezier()` | keyframe influence/handles | curve presets | cubic-bezier curves | `setpts` + custom expr only |

**Rule:** convert *semantics* (this word lands on this beat), not *implementation* (this React
component). Any conversion that only moves pixels is a bake, and must be labeled as such.

---

## 2. Remotion (code-rendered master)

- Composition registered in `Root.tsx`: `id`, `durationInFrames`, `fps`, `width`, `height`.
- Time: `useCurrentFrame()` + `useVideoConfig()`; animate with
  `interpolate(frame, [a,b], [x,y], { easing: Easing.bezier(0.42,0,0.439,1), extrapolateLeft:'clamp' })`.
- Sequence layers with `<Sequence from={f} durationInFrames={d}>`; audio with `<Audio src={staticFile(...)} volume={...}>`.
- 60 fps master: set `fps={60}` and design in frames (a 12-frame move is 200 ms).
- **Plate render** for editable delivery: add an input prop `plate` that returns `null` for all
  captions/SFX/BGM, render `out/plate.mp4`, then export the draft referencing that plate. The
  original comp stays the master.
- Render CLI:
  ```
  npx remotion render src/index.ts <CompId> out/master.mp4 --props='{"plate":false}'
  npx remotion render src/index.ts <CompId> out/plate.mp4 --props='{"plate":true}'
  ```
- Verify with `ffprobe` and a contact sheet; Remotion renders deterministically, so a frame diff
  between two renders should be zero (except grain seeded by time — seed it explicitly).

**Remotion gotchas:** black flash on transition = outgoing scene opacity dropping to 0 before
incoming is opaque; keep outgoing at opacity 1 through the crossfade. Never apply negative
`inset` for camera shake on `AbsoluteFill` — use a centered `scale` overscan instead.

---

## 3. After Effects (broadcast/studio target)

### 3.1 Two runtimes — do not mix them

| | Expressions | ExtendScript |
|---|---|---|
| Runs | per frame, on a property | once, as a script |
| Language | AE expression dialect | ES3 |
| Access | `thisComp`, `thisLayer`, `time`, `value` | `app`, `app.project`, `CompItem` |
| Setting | — | `prop.expression = "wiggle(3,50)"` (a string) |

- ES3 only: `var`, no `let/const`, no arrow functions, no template literals.
- `prop.expression` assignment is a string; it is **not executed** by ExtendScript.
- Undo: wrap batch edits in one undo group (`app.beginUndoGroup()` / `endUndoGroup()`).
- Runner: `node scripts/runner.mjs NAME '{"json":"args"}'` (see
  `modules/adobe-agent-skills/skills/after-effects/SKILL.md`).

### 3.2 Easing translation

Remotion/CSS cubic-bezier → AE keyframe:

1. Set both keyframes to Bezier interpolation.
2. For a curve `(x1,y1,x2,y2)`, AE's "influence" is roughly `x1*100` on the outgoing key and
   `(1-x2)*100` on the incoming key; speed is `y1`/`(1-y2)` scaled by the value delta.
3. Safer: bake the curve to 6–10 intermediate keyframes (one per 2–4 frames on fast moves) and
   set them to linear. This ports to *every* engine and cannot be misread.
4. Expose timing as expression controls (`Slider` named `speed`, `impact`) so a designer can
   retune without touching expressions.

### 3.3 What AE can and cannot receive

- From Remotion: **plate video** (flattened motion) + separate text/logo/SFX assets + a timing
  JSON. Do not try to rebuild per-frame procedural effects as AE keyframes.
- From AE to Remotion: design values (colors, curves, timings, font sizes), not the comp.
- Text: convert to native text layers only if the user needs copy edits; baked display type keeps
  its custom entrance.
- Expressions to carry: `wiggle(freq,amp)`, `loopOut("cycle")`, `linear()`, `ease()`,
  `valueAtTime()`, `seedRandom()`, `thisComp.layer("Null").transform.position`.

---

## 4. CapCut Desktop / JianYing Pro (the editable social target)

Tested path: **Mac JianYing 11.2**; Windows support implemented but verify with a smoke test first.

### 4.1 What stays editable

| Layer | In the draft | Editable |
|---|---|---|
| In-shot motion (camera, particles, per-letter) | baked into the plate | speed/grade on the whole segment only |
| Shot boundaries | plate cut into segments (`source_timerange`) | retime, reorder, delete |
| Screen-space captions | native text track | copy, size, color |
| SFX / BGM | audio tracks with volume | fully |
| Named elements (logo, counter) | optional overlay layer | position/scale/opacity |

Brand lockups and custom type entrances are baked by default; splitting them into editable text
loses the tuned animation. Tell the user the trade-off before splitting.

### 4.2 Units and invariants (CapCut)

- **Time: microseconds.** 3.5 s = `3500000`.
- **Frame → µs:** `f2us(f) = round(f * 1_000_000 / fps)`.
- **Range rule:** compute start and end separately, then `duration = f2us(f1) - f2us(f0)`.
  Rounding start and duration independently creates 1 µs gaps/overlaps and pyJianYingDraft raises
  `SegmentOverlap`.
- **Canvas coords:** center `(0,0)`, x ∈ [−1,1] left→right, y ∈ [−1,1] **bottom→top** (0.6 = top
  third, −0.6 = bottom third). Scale 1.0 = fit.
- **Track order:** video 0 = A-roll, video 1+ = B-roll/PIP; text 0 = captions, text 1+ = titles;
  audio 0 = music (ducked), audio 1+ = SFX/VO.
- **Same-track segments cannot overlap.** Pack SFX greedily into lanes (first lane whose end ≤
  start), one track per lane.
- **Text size is ≈ canvas height percent:** size 15 ≈ 150 px at 1080p, so `css_px / 10.8 ≈ size`
  (64 px → 6.0). Verify by rendering one still.
- **Text position:** `ClipSettings(transform_y=t)` is half-height normalized;
  `screen_y = (H/2) * (1 - t)`. Bottom caption zone t ≈ −0.70 (y≈915) to −0.825 (y≈985).
- **Text background:** normalized floats 0–1 (`#2C2C2C` → `(0.173, 0.173, 0.173)`).

### 4.3 Draft build skeleton (from the tested export)

```python
import pyJianYingDraft as draft   # 0.3.x

FPS = 30
def f2us(f): return round(f * 1_000_000 / FPS)

script = draft.DraftFolder(STAGING).create_draft(NAME, 1920, 1080, fps=FPS, allow_replace=True)
script.append_track(draft.TrackSpec(draft.TrackType.video, name="plate"))
script.append_track(draft.TrackSpec(draft.TrackType.text,  name="captions"))
script.append_track(draft.TrackSpec(draft.TrackType.audio, name="BGM"))

plate = draft.VideoMaterial("plate.mp4")
for name, f0, f1 in SHOTS:
    rng = draft.Timerange(f2us(f0), f2us(f1) - f2us(f0))
    script.add_segment(draft.VideoSegment(plate, rng, source_timerange=rng), "plate")

for text, f0, f1 in CAPTIONS:
    script.add_segment(draft.TextSegment(text, draft.Timerange(f2us(f0), f2us(f1)-f2us(f0)),
                                         **STYLE), "captions")
script.save()
```

Full working scripts: `modules/video-shotcraft/jianying-export/mac_draft.py` and
`windows_draft.py`; install step in `references/jianying-export.md` §5.

### 4.4 The CapCut MCP alternative (live control)

`modules/capcut-mcp/skills/capcut/SKILL.md` exposes project/timeline/keyframe/speed/caption tools
(`capcut_create_project`, `capcut_add_video_clip`, `capcut_set_clip_speed`, `capcut_add_keyframe`,
`capcut_add_viral_caption`, `capcut_generate_preview`). Use it for **interactive** edits; use a
draft builder for **deterministic batch** delivery. Never drive both at once on the same project.

### 4.5 The JianYing MCP (official connector)

`modules/dsh-jianying-mcp/SKILL.md` — real client control with three iron rules: read-only first,
explicit consent before every write (submit/export/install), one task at a time. Run its smoke test
(`node scripts/smoke.mjs`) once per session before any business call.

### 4.6 Round-trip warning

JianYing upgrades plaintext drafts to encrypted on open: the conversion is **one-way**. Re-run the
installer idempotently to regenerate; never try to read back a draft the app has opened.

---

## 5. Alight Motion / AbsentMotion (mobile editable)

### 5.1 Formats

| File | Meaning |
|---|---|
| Alight scene **XML** | the project format both apps read/write |
| `.amproj` | Alight project package (zip of scene + media) |
| `.absproj` | AbsentMotion project bundle (project + media) |
| `.fla` | Adobe Animate CS5+ import (AbsentMotion only) |

AbsentMotion **imports** scene XML and `.amproj`, and **exports** scene XML in the same format.
Effects it does not implement are **kept in the file but not drawn** — nothing is silently
dropped. It also has a native `.absproj` bundle.

### 5.2 Import compatibility numbers (from `docs/ALIGHT_COMPATIBILITY.md`)

- **210** Alight effects look identical, **6** very close.
- **40** map to a similar effect that is not pixel-identical.
- **1** converted but not yet compared side by side.
- **0** unconverted.
- All Alight blend modes import; Multiply, Subtract, Screen, Lighten, Darken get opacity remapped
  so they look the same.

### 5.3 What the XML model contains

Scene XML describes layers with: id/name, type (shape/text/image/video/group/null), parent,
start/end time in **milliseconds**, transform (position, scale, rotation, anchor), opacity,
blend mode, effects with typed parameters, and keyframes as `(time, value, easing)` triples.
Easing is cubic-bezier or named (linear, ease in/out, hold). Groups parent children additively —
this is what makes the Ping-Pong null rig possible.

### 5.4 Conversion rules

- **Time:** ms, integer. Round once at the end; keep the frame-exact grid in your source of truth.
- **Parenting:** build the null chain in the XML in the same order as your motion plan; a child
  inherits parent transform *after* its own.
- **Curves:** cubic-bezier → the four numbers directly. Named AE ease → map to the closest of the
  six presets in the flow playbook, then bake if it must be exact.
- **Effects:** map by name using the compatibility table. If an effect is missing, keep it in the
  XML (it is preserved) and add a native approximation on a duplicate layer; document the swap.
- **Text:** Alight text is a layer with font/size/tracking/line-height; per-character animation is
  generally baked to a text-on-path or mask animation. Export per-word layers if editable copy
  matters.

Use `upgrades/absentmotion/absproj_builder.py` to emit a valid skeleton with layers, keyframes and
curve values, then open it in AbsentMotion and verify frame 0 and the impact frame.

---

## 6. FFmpeg (the deterministic glue and final leg)

FFmpeg is never the creative tool; it is the **measure, conform, mix, grade and verify** layer.

### 6.1 Conform and speed

```
# Constant speed
ffmpeg -i in.mp4 -filter_complex "[0:v]setpts=0.5*PTS,fps=60[v]" -map "[v]" -an out.mp4

# Velocity ramp via time-remap expression (smooth in/out around the hit)
ffmpeg -i in.mp4 -vf "setpts='(PTS/ (1 + 3*exp(-pow((T-2.0)/0.15,2))))/TB',fps=60" out.mp4
```

- `setpts` changes timing but not motion blur; add `minterpolate=fps=60:mi_mode=mci` only if the
  source is low fps and you accept the artifacts. For velocity edits, prefer shooting/rendering at
  60 fps and retiming by dropping/duplicating with `fps` after `setpts`.
- Audio must be retimed too (`atempo` chain, 0.5–2.0 per stage) or dropped and rebuilt.

### 6.2 Grade and texture

```
# LUT (must match the footage's color space)
ffmpeg -i in.mp4 -vf "lut3d=file=look.cube" out.mp4

# Filmic curve + saturation + vignette
ffmpeg -i in.mp4 -vf "curves=preset=medium_contrast,eq=saturation=0.94,vignette=PI/5" out.mp4

# Halation approximation: threshold highlights, blur, screen back, warm it
ffmpeg -i in.mp4 -filter_complex \
 "[0:v]split=2[a][b];[b]lutrgb=r='if(gt(val,190),val,0)':g='if(gt(val,190),val*0.55,0)':b='if(gt(val,190),val*0.3,0)',gblur=sigma=18[glow];[a][glow]blend=all_mode=screen:all_opacity=0.35" out.mp4

# Chromatic aberration (radial-ish via rgbashift)
ffmpeg -i in.mp4 -vf "rgbashift=rh=2:bh=-2" out.mp4

# Animated grain at final resolution
ffmpeg -i in.mp4 -vf "noise=alls=8:allf=t+u" out.mp4
```

### 6.3 Audio

```
ffmpeg -i master.mp4 -i music.wav -filter_complex \
 "[0:a]loudnorm=I=-16:TP=-1.5:LRA=11[voice];[1:a]volume=-9dB[bed];\
  [voice][bed]amix=inputs=2:duration=first:dropout_transition=0,alimiter=limit=0.89" \
  -c:v copy out.mp4
```

### 6.4 Delivery ladder

| Target | Command shape |
|---|---|
| Master | `-c:v libx264 -crf 16 -preset slow -pix_fmt yuv420p -c:a aac -b:a 320k` |
| YouTube 1080p | `-crf 18 -maxrate 12M -bufsize 24M` |
| TikTok/Reels | `-vf scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920 -crf 20` |
| Alpha overlay | `-c:v prores_ks -profile:v 4444 -pix_fmt yuva444p10le` |
| Preview | `-crf 28 -preset veryfast` |

Always `-movflags +faststart` for web delivery, and verify with `probe.py`/`ffprobe` after the
encode, not before.

---

## 7. Decision matrix: which engine for which request

| Request | Primary | Editable deliverable | Why |
|---|---|---|---|
| 60 fps code-rendered AMV/velocity edit | Remotion / Gainmotion | MP4 + JSON timing | Deterministic, frame-exact |
| Product promo from a real website | video-shotcraft (Remotion) | MP4 + optional JianYing draft | Capture + shot cards + QA |
| Lyric video with custom type | Gainmotion lyric skill or Remotion | MP4 + AE comp if asked | Per-word control |
| Client needs to tweak in AE | AE (ExtendScript) | `.aep` | Native, expressions preserved |
| Client needs CapCut/JianYing | JianYing draft export | draft folder | Text/SFX/retime editable |
| Mobile Alight edit | AbsentMotion XML | `.absproj` / XML | Opens on phone |
| Talking-head cleanup | capcut-ai-editor + ffmpeg | CapCut draft | Subtitle-driven cuts |
| Batch conform + grade + loudness | ffmpeg-skill | MP4 | Deterministic, verifiable |
| Titles/stingers from HTML | hyperframes-skill | MP4/WebM/ProRes 4444 | Alpha, templates |

**Combining engines is normal and expected:** Remotion master → FFmpeg grade/loudness → JianYing
draft referencing the plate. What is forbidden is an unlabeled bake: if the user asked for
editable, the timeline must be editable, and the baked plate must be clearly separated.

---

## 8. Conversion QA (run after every hop)

- [ ] Duration matches to the frame; no 1-frame black at head/tail.
- [ ] Frame rate is constant and correct; no VFR drift.
- [ ] Audio sync at 0 s, mid-point, and last frame (clap test or waveform alignment).
- [ ] Color: same white point and saturation in source vs. target; LUT space correct.
- [ ] Text: copy identical, size within 2 px, no reflow, no missing glyphs (CJK!).
- [ ] Effects: count preserved vs. approximated; every approximation listed.
- [ ] Layers/tracks: names, order, parenting intact.
- [ ] Editable fields actually editable in the target app (open it and try).
- [ ] Manifest updated: engine, version, bake list, known limitations.
