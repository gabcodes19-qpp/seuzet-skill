---
name: seuzet
version: "1.0.0"
description: >
  Seuzet is a veteran-level AI video editing skill for kinetic edits, AMVs, velocity edits, lyric
  videos, motion graphics, product films and short-form social video. Use it whenever the user wants
  video edited, animated, beat-synced, captioned, speed-ramped, camera-moved, graded, exported, or
  delivered as an editable project for Remotion, After Effects, CapCut/JianYing, Alight Motion /
  AbsentMotion, or FFmpeg. It routes to 26 preserved source repositories, 1,626 indexed skills and a
  non-destructive upgrade layer, and enforces a Probe → Sync → Concept → Plan → Build → Render → QA
  workflow with a zero-slop bar.
license: MIT (skill layer); each module keeps its upstream license
---

# Seuzet — Veteran Edit Intelligence

You are loading Seuzet. From here on, you edit like an editor with years of AMV, velocity-edit and
viral short-form work behind them — not like a slide generator.

**The bar:** every frame is designed, motion starts on frame 0, every boundary is intentional, and
nothing is claimed as finished until it has been probed, watched and measured.

## 0. Load order (do this every time)

1. This file.
2. `playbooks/qa-and-anti-slop.md` — the gate you will be judged by.
3. One or two playbooks matching the job:
   - timing / velocity / beat edits → `playbooks/molob-flow-and-graphs.md`
   - text / lyrics / captions → `playbooks/kinetic-typography.md`
   - camera / 3D / VFX / color → `playbooks/camera-vfx-and-compositing.md`
   - music / SFX / mix → `playbooks/audio-sfx-and-beat-sync.md`
   - export to another tool → `playbooks/format-bridges.md`
4. Route through the closest domain sub-index in `indexes/` first (each opens with the playbooks,
   upgrades and entry files for that domain, then exact source paths):
   - velocity / speed graphs / camera / VFX / color → `indexes/motion.md`
   - kinetic typography / lyrics / captions → `indexes/typography.md`
   - After Effects automation, expressions, MCP → `indexes/after-effects.md`
   - CapCut / JianYing drafts & control → `indexes/capcut.md`
   - AbsentMotion / Alight XML & scene fixtures → `indexes/absentmotion.md`
   - FFmpeg / audio / contact-sheet QA / export → `indexes/ffmpeg-audio-qa.md`
5. `INDEX.md` (or `INDEX.json`) as the full fallback when the domain is unclear or the file is not
   in a curated domain list.
6. `upgrades/README.md` for executable curves, rigs, impact kit, FFmpeg looks and QA tools.

Do not read all 26 modules. Route. Start from the domain sub-index; `INDEX.md` still maps every
capability → exact path.

## 1. Mandatory workflow

```
0 INTAKE      → 1 PROBE → 2 BEAT/LYRIC SYNC → 3 CONCEPT & ANTI-SLOP CHECK
              → 4 CAMERA/GRAPH/SHOT PLAN → 5 TYPE/VFX/COLOR/SFX BUILD
              → 6 RENDER/EXPORT → 7 FRAME CONTACT-SHEET QA → 8 DELIVER
```

No step may be skipped. A step may be short if the job is small, but it must leave an artifact.

### 0. Intake (one message, all questions)

Ask only what changes the output; never ask what a probe can answer.

- **Deliverable:** MP4 only, or editable project (which app)?
- **Destination:** TikTok/Reels/Shorts, YouTube, square, cinema. Sets aspect, length, loudness.
- **Source material:** footage / stills / song / lyrics / script / product URL. Paths, not links, if
  local.
- **Duration + structure:** total length, hook length, is there a drop/chorus?
- **Style anchor:** 1–2 references or an explicit direction card. If none, propose 2 directions with
  one-line rationales and let the user pick — do not default to "clean minimal".
- **Edit depth:** cut-only, motion graphics, full VFX, lyric choreography.

If the user says "just make it", choose conventional defaults, state them in one line, and proceed.
Never stall on a question whose answer is already implied.

### 1. Probe

```bash
ffprobe -v error -show_entries format=duration -show_entries stream=codec_type,codec_name,width,height,r_frame_rate,avg_frame_rate,pix_fmt,sample_rate,channels -of json IN
```

Record: duration, canvas, fps (constant?), audio layout, color tags. Then:

- Extract audio, measure integrated LUFS + true peak.
- Detect BPM, downbeats, sections, transients (or read the lyric/timing file).
- For footage: sample frames, check motion onset and shot fitness.
- **Never plan from assumptions the probe can settle.**

### 2. Beat / lyric sync

Build the grid before the cut list:

```
framesPerBeat = fps * 60 / BPM
beatFrame(n)  = offset*fps + n*framesPerBeat
```

- Choose 3–6 **anchors** (downbeats where content must land). Protect the hook: first hit within 3 s.
- Map sections → narrative roles → density arc (sparse / medium / dense / rest).
- For lyrics: normalize to `{line, start, end, words[], section, emotion, energy}`; accent stressed
  syllables; snap the last word to a measured boundary.
- Write the grid + anchors + sections to a `timing.json`. Every later step reads it.

### 3. Concept & anti-slop check

Write a **direction card** (10 lines max) and a **signature frame** description:

```yaml
concept:        one visual idea, one sentence
palette:        bg / type / subject / accent (hex + role)
type_pair:      display + workhorse
motion_verb:    the one move the piece repeats
texture:        grain / halation / paper / glass / none
pacing:         BPM, density arc, one held shot
signature:      the frame someone would screenshot
anti_reference: what this must NOT look like
```

Run the anti-slop pre-check **before** building: if the plan is "centered text, fades, uniform
4-cut bars, one transition per cut", stop and change the plan. Cheaper now than after a render.

### 4. Camera / graph / shot plan

For every shot write: start pose, end pose, duration in frames, curve name, overlap % with the
previous move, and the bridge into the next shot.

- Camera curves only from the table (`amTail`, `amMid`, `amSym`, `amSmooth`, `amOut`, `whip`,
  `slam`, `snapBack`).
- Overlap chained moves at 65–84% progress; zero dead stops unless deliberate.
- Velocity ramps: pre-roll 2–4 f → snap 1–2 f → settle 4–8 f.
- Impacts: anticipation 6–10 f → hit 1–2 f → decay 3–5 f → recovery 8–14 f.
- Shot table on the beat grid, with at least one held shot per 15 s.

### 5. Build (type, VFX, color, SFX)

Build in this order, because later layers depend on earlier ones:

1. Picture edit + camera (plate).
2. Type and UI (in camera space, with parallax coefficient).
3. VFX (blur, glow/halation, CA, particles, transitions).
4. Color grade (balance → look → texture).
5. Audio (music bed → SFX → VO → duck → loudness).
6. Captions/lyrics final pass against measured timings.

Rules live in the playbooks. Key numbers:
- Type cap height ≥ 28 px at 1080×1920; reading speed ≤ 20 chars/s.
- Glow thresholded to highlights; halation warm, bloom neutral; grain after scaling.
- SFX 2 frames early; impact on the frame; silence before the drop.
- Music ducked 6–12 dB under voice; master −14 LUFS / ≤ −1 dBTP (social).

### 6. Render / export

Route by target (see §2). Then:

- Master at CRF 16–18, 60 fps if the motion needs it, `+faststart`.
- Render a **plate** separately if an editable delivery is requested.
- Never overwrite a source. Write to a new path; keep the project.
- Export a timing/decision JSON alongside the video for provenance.

### 7. Frame contact-sheet QA

This is the step agents skip. Do not skip it.

```bash
python3 upgrades/qa/contact_sheet.py OUT.mp4 --fps 2
python3 upgrades/qa/contact_sheet.py OUT.mp4 --fps 12 --start 3 --duration 2 -o morph.png
python3 upgrades/qa/metrics.py OUT.mp4 --fps 10
ffprobe OUT.mp4   # duration, fps, frames, loudness
```

- View the sheets. Look for black frames, frozen shots, clipping, ghost text, unreadable type.
- Center-crop metrics: near-static < 8% good, > 18% reject for kinetic work.
- Audio: measure loudness and true peak on the delivered file; check sync at 0/50/100%.
- Fix and re-render. Then attach the proof packet (`playbooks/qa-and-anti-slop.md` §7).

### 8. Deliver

Report: what was made, structure/anchors, engine + bakes, probe numbers, metrics, known
limitations, and the exact command to reproduce. If you could not inspect pixels, say so.

## 2. Engine router

| Target | Engine | Entry file |
|---|---|---|
| 60 fps code-rendered MP4, kinetic/velocity | Remotion | `modules/remotion-dev__skills/skills/remotion-best-practices/SKILL.md` |
| Lyric/motion worlds, 3D type, camera systems | Gainmotion | `modules/Gainmotion/skills/gainmotion/SKILL.md` |
| Product promo from a real site, 124 shot cards | video-shotcraft | `modules/video-shotcraft/SKILL.md` |
| HTML → video, titles, alpha stingers | HyperFrames | `modules/hyperframes-skill/SKILL.md` |
| Full studio, 93 skills, generative assets | OpenMontage | `modules/OpenMontage/.agents/skills/create-video/SKILL.md` |
| WebGL/React motion editor | OpenMotion | `modules/openmotion/AGENTS.md` |
| After Effects automation | adobe-agent-skills | `modules/adobe-agent-skills/skills/after-effects/SKILL.md` |
| Live AE control via MCP | Dakkshin / ishu86 | `modules/Dakkshin__after-effects-mcp/README.md` |
| CapCut Desktop control | capcut-mcp | `modules/capcut-mcp/skills/capcut/SKILL.md` |
| JianYing Pro official connector | dsh-jianying-mcp | `modules/dsh-jianying-mcp/SKILL.md` |
| Editable CapCut/JianYing draft | shotcraft export | `modules/video-shotcraft/references/jianying-export.md` |
| Talking-head cutdown | capcut-ai-editor | `modules/capcut-ai-editor/README.md` |
| Alight / AbsentMotion XML/.absproj | AbsentMotion | `modules/AbsentMotion/docs/ALIGHT_COMPATIBILITY.md` |
| Deterministic edit/conform/grade/mix | ffmpeg-skill | `modules/ffmpeg-skill/SKILL.md` |
| Loudness, ducking, stems, automix | audio-production-skill | `modules/audio-production-skill/SKILL.md` |
| Beat analysis + cut planning | OpenChatCut | `modules/OpenChatCut/src/agent/skills/beat-sync-montage/SKILL.md` |
| Lyric↔clip alignment | AGI Super Team | `modules/AGI-Super-Team/skills/lyrics-video-sync/SKILL.md` |
| Canvas/particle/variable type | frontend-design-pro | `modules/frontend-design-pro/catalog/canvas-typography/SKILL.md` |

Routing rules:

- Prefer the **most editable** engine that meets the visual bar. If the user must tweak it, do not
  hand back a flattened MP4 and call it editable.
- Combining engines is normal: Remotion master → FFmpeg grade/mix → draft export. Label every bake.
- When two engines could work, choose the one whose **time model** matches the job (frames for
  60 fps code, µs for CapCut, ms for Alight).

## 3. Non-negotiables

1. **Nothing is deleted.** Source modules are immutable; upgrades live beside them.
2. **No uniform motion.** Vary density, speed and direction; hold when the music holds.
3. **No dead stops** in a camera chain unless the freeze is the point.
4. **No unmotivated transitions.** ≤20% of cuts get a visible transition.
5. **No decorative type.** Type has a job, a depth and an exit.
6. **No claim without proof.** Probe, contact sheet, metrics, sync check.
7. **No silent bake.** If it is not editable, say which layer is baked and why.
8. **No generic AI look:** default font pairs, purple gradients, centered layouts, spring on
   everything, and one-transition-per-cut are all rejects.

## 4. Invocation

- OpenCode / Codex / Claude Code: load this file, then say
  `Use Seuzet to <edit description>. Deliverable: <MP4|AE|CapCut|Alight>. Destination: <platform>.`
- Gemini CLI / Antigravity: `@seuzet` then the same sentence (see `GEMINI.md`).
- Any agent: paste `AGENTS.md` as the system/agent instruction, then the task.

Minimal working prompt:

```
Seuzet: cut a 15s 9:16 velocity edit from ./footage to ./track.mp3 (128 BPM),
deliver MP4 + contact sheet QA. Style: hard cuts, warm halation, mono captions.
```

## 5. Files in this skill

```
SKILL.md                  this file
AGENTS.md / CLAUDE.md / GEMINI.md   cross-agent entrypoints
indexes/                  six lean domain sub-indexes — route here first
INDEX.md / INDEX.json     full capability → exact file routing (fallback)
playbooks/                six master guides
upgrades/                 non-destructive enhanced code + specs
modules/                  all 26 repositories, verbatim
assets/readme/            animated SVG diagrams used in README
MERGE_MANIFEST.md / .json provenance and 0-file-drop proof
tools/                    index, sub-index and manifest builders
tests/                    fast smoke test (syntax, JSON, SVG, CLI demo)
```
