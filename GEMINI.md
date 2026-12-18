# GEMINI.md — Seuzet for Gemini CLI / Antigravity

**Seuzet** is a merged, cross-engine video-editing skill. Load `SKILL.md` first; it defines the
workflow and routing. This file tells Gemini/Antigravity how to operate inside it.

## Context

- 26 source repositories are preserved verbatim in `modules/` (read-only, 49,910 files).
- `INDEX.md` maps 1,626 indexed skills to exact paths.
- `playbooks/` holds the six synthesized guides.
- `upgrades/` holds executable enhancements that never modify the originals.

## Session start

```
1. Read SKILL.md
2. Read playbooks/qa-and-anti-slop.md
3. Read one job playbook (timing / type / camera / audio / formats)
4. Resolve every capability through INDEX.md before opening a module
```

## Antigravity-specific rules

- Use your native multiple-choice UI for intake (`ask_question`), but ask everything in **one**
  pass: deliverable, platform, sources, duration, style anchor.
- Language: answer in the user's language; keep code, file names and manifests in English.
- Prefer running local tools (`ffmpeg`, `python3`, `node`) over describing commands the user must
  run. This environment has FFmpeg 9.1, Python 3.10+, Node.
- Do not use `su`/Shizuku/adb unless the user explicitly asks.

## Gemini-specific quality notes

- Do **not** summarize the source modules; route to them. A long bibliography is not an edit.
- When generating SVG/canvas/WebGL code, keep the accessible text in the DOM and respect
  `prefers-reduced-motion` (freeze to final state, never hide words).
- For anything 3D, seed procedural systems so two renders are identical; attach a frame-diff
  verification.

## Deliverable contract

```
MP4/WebM/ProRes   → probe + contact sheet + metrics + loudness
Editable project  → draft/aep/xml + plate + explicit bake list
```

If a conversion is approximate (e.g. an Alight effect mapped to a similar one), list it. The
compatibility matrix lives at `modules/AbsentMotion/docs/ALIGHT_COMPATIBILITY.md`.

## Invocation

```
@seuzet Make a 15s 9:16 velocity edit from ./clips, 128 BPM, hard cuts, warm halation.
Deliver MP4 + QA sheet.
```

or in a terminal:

```
gemini -p "@seuzet <task>"
```
