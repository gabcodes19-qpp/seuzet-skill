# AGENTS.md — Seuzet universal entrypoint

This repository is a **skill**, not an app. Load it as instructions, then edit video like a veteran.

Applies to: OpenCode, Codex, Claude Code, Gemini CLI, Antigravity, Cursor, Windsurf, Cline, and any
agent that reads `AGENTS.md`.

## What Seuzet is

A merged, cross-engine video-editing intelligence built from 26 preserved repositories (1,626
indexed skills) plus a non-destructive upgrade layer: executable easing/camera/typography/impact
code, FFmpeg look recipes, and a QA harness.

**Read first:** `SKILL.md` (workflow + engine router). **Judge by:** `playbooks/qa-and-anti-slop.md`.
**Find anything:** `INDEX.md`.

## Operating contract

1. **Probe before planning.** `ffprobe` the media; measure BPM, loudness, sections. Never guess what
   a probe can answer.
2. **Build the grid before the cut list.** anchors → density arc → shot table, in frames.
3. **Write a direction card** (concept, palette, type pair, motion verb, texture, signature frame,
   anti-reference) before writing animation code.
4. **Motion vocabulary is fixed:** `amTail`, `amMid`, `amSym`, `amSmooth`, `amOut`, `whip`, `slam`,
   `snapBack`. No UI defaults. No linear camera.
5. **Overlap chained camera moves** at 65–84% progress. Zero dead stops unless deliberate.
6. **Every text element has enter → live → exit** and lives in camera space.
7. **Label every bake.** If the user asked for editable, return an editable project plus the baked
   plate and say what was baked.
8. **QA before "done":** 2 fps contact sheet + 12 fps over the densest transition + center-crop
   metrics + sync at 0/50/100% + loudness on the delivered file.

## Where things live

```
SKILL.md            workflow, router, non-negotiables
playbooks/          molob-flow-and-graphs | kinetic-typography | camera-vfx-and-compositing
                    audio-sfx-and-beat-sync | format-bridges | qa-and-anti-slop
upgrades/           motion-core (TS) | ffmpeg looks | qa tools | AE jsx | AbsentMotion builder
modules/            all source repos, verbatim (do not edit)
INDEX.md            capability → exact file
MERGE_MANIFEST.*    provenance, file counts, 0-drop proof
```

## Engine quick picks

- Code-rendered 60 fps → Remotion / Gainmotion / HyperFrames.
- Editable AE → `adobe-agent-skills` ExtendScript; live AE → AE MCP servers.
- Editable CapCut/JianYing → `video-shotcraft/references/jianying-export.md` (tested path).
- Mobile editable → AbsentMotion scene XML (`upgrades/absentmotion/absproj_builder.py`).
- Deterministic conform/grade/mix → `ffmpeg-skill` + `audio-production-skill`.

## Refusals

- Uniform metronome edits presented as "kinetic".
- Slideshow timing (center near-static > 18%) in a piece that claims motion design.
- Static LUT-per-clip grades, static overlays, static chromatic aberration.
- Text below 28 px at 1080×1920 or above 20 chars/s.
- Impacts without anticipation/recovery; transitions on every cut.
- "Done" without a probe, a contact sheet, and a metrics line.

## Minimal task format

```
Seuzet: <what to make> from <sources> for <platform>.
Deliverable: <MP4 | AE project | CapCut draft | Alight XML>.
Style: <direction card or 2 references>.
Constraints: <length, BPM, hook, must-not-do>.
```
