<div align="center">

<img src="assets/banner.svg" width="100%" alt="Seuzet — veteran edit intelligence" />

<br/>

**One master skill that turns any AI agent into a veteran video editor.**

Not a slide generator. Not a prompt pack. A working editorial brain: timing, camera, type,
sound, color, and a QA gate that refuses to call a draft "done".

<br/>

[![License](https://img.shields.io/badge/license-MIT-ff4d5e?style=for-the-badge&labelColor=0b0b0f)](LICENSE)
[![Modules](https://img.shields.io/badge/modules-26-ff4d5e?style=for-the-badge&labelColor=0b0b0f)](#modules)
[![Skills](https://img.shields.io/badge/indexed%20skills-1%2C626-ff4d5e?style=for-the-badge&labelColor=0b0b0f)](#modules)
[![Files](https://img.shields.io/badge/files%20preserved-49%2C910-7ED9A0?style=for-the-badge&labelColor=0b0b0f)](MERGE_MANIFEST.md)
[![Agents](https://img.shields.io/badge/works%20with-Claude%20%C2%B7%20Codex%20%C2%B7%20Gemini%20%C2%B7%20OpenCode-9aa0ab?style=for-the-badge&labelColor=0b0b0f)](#invocation)

<br/>

[**Why**](#why) · [**Workflow**](#the-workflow) · [**Playbooks**](#playbooks) · [**Upgrades**](#upgrades) · [**Modules**](#modules) · [**QA**](#the-qa-contract) · [**Invocation**](#invocation)

<br/>

<img src="assets/pipeline.svg" width="100%" alt="Probe → Sync → Concept → Plan → Graph → Build → Render → QA" />

</div>

---

## Why

Most "AI video" output fails the same way: centered text, fade-in/fade-out, a transition on every
cut, and a spring on everything. It is technically rendered and emotionally dead.

Seuzet was built against that default. It merges **26 real repositories** — Remotion, Gainmotion,
After Effects automation, CapCut/JianYing draft control, Alight Motion compatibility, FFmpeg, audio
production, WebGL motion editors — into one routed skill, then adds the layer those repos are
missing:

- **A fixed motion vocabulary** — `amTail`, `amMid`, `amSym`, `amSmooth`, `amOut`, `whip`, `slam`,
  `snapBack` — instead of "make it smooth".
- **Choreography numbers** — anticipation 6–10 frames, impact 1–2, recovery 8–14; chained camera
  moves overlap at 65–84%.
- **A QA gate with teeth** — contact sheets, center-crop motion metrics, loudness and sync checks.
  No proof packet, no "done".
- **Honest bakes** — if a layer is flattened, the delivery says so.

> [!NOTE]
> This repo is the **skill**, not the renderer. It tells an agent which engine to drive and how to
> judge the result. The companion Android editor lives at
> [gabcodes19-qpp/Seuzet](https://github.com/gabcodes19-qpp/Seuzet).

---

## What's inside

| Layer | Contents | Size |
|---|---|---|
| `SKILL.md` | 8-step mandatory workflow, engine router, non-negotiables | 1 file |
| `playbooks/` | Molob flow & graphs · kinetic typography · camera/VFX · audio/SFX · format bridges · QA | 6 guides |
| `upgrades/` | Executable curves, camera rigs, type math, impact kit, FFmpeg looks, QA tools, AE rig, Alight XML builder | 17 files |
| `modules/` | 26 upstream repositories, copied verbatim, read-only | 49,910 files |
| `INDEX.md` / `.json` | Capability → exact file, across every module | 1,626 skills |
| `MERGE_MANIFEST.*` | Provenance, per-repo counts, **0 files dropped** proof | 26 repos |

Every source repository is preserved **untouched**. Improvements live beside them in `upgrades/`
and name the file they refine. Nothing is deleted, renamed, or pruned.

---

## The workflow

Every job runs the same eight steps. A step can be short, but it must leave an artifact.

```mermaid
flowchart LR
    A[0 · Intake] --> B[1 · Probe]
    B --> C[2 · Beat / lyric sync]
    C --> D[3 · Concept + anti-slop check]
    D --> E[4 · Camera / graph / shot plan]
    E --> F[5 · Type / VFX / color / SFX]
    F --> G[6 · Render / export]
    G --> H[7 · Contact-sheet QA]
    H --> I[8 · Deliver + proof packet]
```

1. **Intake** — deliverable, destination, sources, duration, style anchor. One pass, no interview.
2. **Probe** — `ffprobe`, BPM, loudness, sections, shot fitness. Never plan from assumptions.
3. **Sync** — beat grid and anchors in frames, written to `timing.json`, before any cut list.
4. **Concept** — a 10-line direction card including an **anti-reference**.
5. **Plan** — per-shot start/end pose, curve, overlap %, bridge into the next shot.
6. **Build** — picture → type → VFX → grade → audio → final captions.
7. **QA** — 2 fps sheet, 12 fps over the densest transition, center-crop metrics, sync, loudness.
8. **Deliver** — what was made, what was baked, probe numbers, metrics, known limitations.

---

## Playbooks

| Playbook | Covers |
|---|---|
| [`molob-flow-and-graphs.md`](playbooks/molob-flow-and-graphs.md) | Velocity edits, custom speed graphs, overlap physics, impact envelopes |
| [`kinetic-typography.md`](playbooks/kinetic-typography.md) | Type in camera space, syllable sync, stagger math, safe areas |
| [`camera-vfx-and-compositing.md`](playbooks/camera-vfx-and-compositing.md) | 3D camera choreography, parallax, glow/halation, CA, particles |
| [`audio-sfx-and-beat-sync.md`](playbooks/audio-sfx-and-beat-sync.md) | BPM/anchors, SFX placement, ducking, loudness targets |
| [`format-bridges.md`](playbooks/format-bridges.md) | Remotion ↔ AE ↔ CapCut ↔ Alight ↔ FFmpeg, bake boundaries |
| [`qa-and-anti-slop.md`](playbooks/qa-and-anti-slop.md) | The gate: sheets, metrics, sync, slop detectors |

---

## Upgrades

The additive layer. Each entry improves a named module without editing it.

| Path | What it adds |
|---|---|
| [`upgrades/motion-core/easing.ts`](upgrades/motion-core/easing.ts) | Curve table, ping-pong schedules, non-drifting beat grid, impact envelope |
| [`upgrades/motion-core/camera.ts`](upgrades/motion-core/camera.ts) | Pose algebra, handheld drift, shake decks, dolly zoom, orbit, camera-space type |
| [`upgrades/motion-core/typography.ts`](upgrades/motion-core/typography.ts) | Stagger math, reading-speed validator, tracking curves, entrances/exits |
| [`upgrades/motion-core/impact-kit.tsx`](upgrades/motion-core/impact-kit.tsx) | Flash, shake, RGB split, scale punch, whip blur — with anticipation and recovery |
| [`upgrades/ffmpeg/looks.sh`](upgrades/ffmpeg/looks.sh) | Halation, grain, CA, whip, filmic grade, five-segment impact ramp, LUT |
| [`upgrades/qa/contact_sheet.py`](upgrades/qa/contact_sheet.py) | Dependency-free 2 fps / 12 fps contact sheets with crops |
| [`upgrades/qa/metrics.py`](upgrades/qa/metrics.py) | Near-static %, mean diff, jerk — full frame and center crop |
| [`upgrades/after-effects/seuzet-impact-suite.jsx`](upgrades/after-effects/seuzet-impact-suite.jsx) | ES3 rig builder, impact keyframer, shake/split/wiggle expressions |
| [`upgrades/absentmotion/absproj_builder.py`](upgrades/absentmotion/absproj_builder.py) | Alight-compatible scene XML from a JSON plan |
| [`upgrades/capcut/draft_keyframes.md`](upgrades/capcut/draft_keyframes.md) | µs-safe timing, speed curves, keyframe recipes, lane packing |

---

## Modules

26 repositories, copied verbatim. Full provenance, commits and counts in
[`MERGE_MANIFEST.md`](MERGE_MANIFEST.md).

<details>
<summary><b>Show all 26 modules</b></summary>

| Module | What it brings |
|---|---|
| `Gainmotion` | Kinetic typography, lyric worlds, motion-physics reference kit |
| `remotion-dev__skills` | Official Remotion skills: composition, captions, media, render |
| `motion-graphics-skills` | HTML scenes, headless-Chrome capture, motion blur, original score |
| `bang-motion` | Anti-PowerPoint technique catalog, AE bridge |
| `motion-skills` | Animation principles, lower-thirds, charts, explainers |
| `motion-design-skills` | Companion motion-design package |
| `vibe-motion__skills` | Procedural 2D/3D renderers: Chladni, Earth, vinyl, fisheye |
| `openmotion` | WebGL/React motion editor |
| `AGI-Super-Team` | Lyric↔video sync engine + agent skill library |
| `frontend-design-pro` | Canvas typography, design systems, Three.js, animation |
| `video-shotcraft` | 124 shot cards, sound design, frame QA, JianYing export |
| `editor-pro-max` | Motion-designer specs, Remotion/FFmpeg/Playwright skills |
| `OpenMontage` | Full studio: 93 skills across generation, TTS, 3D, render |
| `OpenChatCut` | Beat-sync montage, music intelligence, cut review, export |
| `adobe-agent-skills` | After Effects ExtendScript automation, 60+ scripts |
| `Dakkshin__after-effects-mcp` | Live After Effects MCP bridge |
| `ishu86__after-effects-mcp` | Additional AE MCP implementation |
| `capcut-mcp` | CapCut Desktop automation with timeline invariants |
| `dsh-jianying-mcp` | JianYing Pro official-connector workflow |
| `capcut-ai-editor` | SmartCut: subtitle-driven silence and retake removal |
| `AbsentMotion` | Alight Motion compatible editor; XML / .amproj / .absproj |
| `ffmpeg-skill` | Deterministic probe, cut, speed, captions, loudness, look |
| `motion-graphics-skill` | Companion motion-graphics skill |
| `hyperframes-skill` | HTML→video renderer, scene JSON, alpha codecs |
| `audio-production-skill` | Normalise, duck, automix, stems, filler removal |
| `awesome-claude-video-skills` | Discovery index of 708 graded video/motion repos |

</details>

---

## The QA contract

A delivery is a draft until all of this exists:

```text
[x] ffprobe of the delivered file (duration, fps, frames, streams)
[x] 2 fps contact sheet, full duration
[x] 12 fps contact sheet over the densest transition
[x] center-crop metrics: near-static %, mean diff, jerk
[x] sync check at 0 / 50 / 100 %
[x] loudness + true peak measured on the delivered file
[x] explicit list of bakes, approximations and unverified platforms
```

Hard rejects: near-static > 18% in kinetic work · visible transitions > 20% of cuts · text below
28 px at 1080×1920 · reading speed above 20 chars/s · impacts without anticipation or recovery ·
"done" with no proof.

---

## Invocation

```text
Use Seuzet to <what to make> from <sources> for <platform>.
Deliverable: <MP4 | AE project | CapCut draft | Alight XML>.
Style: <direction card or 2 references>.
Constraints: <length, BPM, hook, must-not-do>.
```

Concrete:

```text
Seuzet: cut a 15s 9:16 velocity edit from ./footage to ./track.mp3 (128 BPM),
deliver MP4 + contact sheet QA. Style: hard cuts, warm halation, mono captions.
```

| Agent | How to load |
|---|---|
| Claude Code | `CLAUDE.md` (or register the folder as a skill) |
| Codex / OpenCode / Cursor / Cline | `AGENTS.md` as the system instruction |
| Gemini CLI / Antigravity | `@seuzet` → see `GEMINI.md` |
| Any agent | Read `SKILL.md`, then `playbooks/qa-and-anti-slop.md` |

```bash
git clone https://github.com/gabcodes19-qpp/seuzet-skill.git
cd seuzet-skill
# then point your agent at SKILL.md / AGENTS.md
```

> The repo is ~1.5 GB because it carries all 26 source repositories. Shallow clone if you only need
> the skill layer:
> `git clone --depth 1 --filter=blob:none --sparse ...` then `git sparse-checkout set playbooks upgrades SKILL.md`.

---

## Preservation

| Claim | Evidence |
|---|---|
| 26 / 26 repositories cloned | [`MERGE_MANIFEST.md`](MERGE_MANIFEST.md) |
| 42,606 / 42,606 tracked files present | same, per-repo table |
| 49,910 total files incl. submodules | same |
| **0 files dropped** | same, verdict block |
| Originals untouched | `modules/` is read-only; upgrades live in `upgrades/` |

Rebuild the index and manifest:

```bash
python3 tools/build_index.py
python3 tools/build_manifest.py
```

---

## Credits

Built and maintained by **Gab** — [@gabcodes19-qpp](https://github.com/gabcodes19-qpp).

Seuzet stands on the work of the 26 upstream projects listed in
[`MERGE_MANIFEST.md`](MERGE_MANIFEST.md). Each module keeps its own license and copyright; the MIT
license here covers the Seuzet layer only (`SKILL.md`, `playbooks/`, `upgrades/`, `tools/`,
`INDEX.*`, entrypoints).

<div align="center">
<br/>
<sub>Cut on the frame. Overlap the move. Prove it with pixels.</sub>
</div>
