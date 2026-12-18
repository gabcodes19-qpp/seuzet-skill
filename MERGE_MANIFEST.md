# Merge Manifest — Seuzet

Generated 2026-12-18 07:40 UTC by `tools/build_manifest.py` (deterministic; re-run to refresh).

## Verdict

- Repositories requested: **26**
- Repositories cloned: **26**
- Failed clones: **0**
- Tracked files across sources: **42,606**
- Tracked files present in `modules/`: **42,606**
- **Files dropped: 0**
- Total files preserved in `modules/` (incl. symlinks and submodules): **49,910**
- Submodule files additionally preserved: **7,324**

> **PASS — 0 files dropped, 0 failed clones.** Every tracked path exists at its original relative path; contents were copied with `tar` (no re-encoding, no filtering).

## Method

1. `git clone --depth 1 --single-branch` per repository into `_sources/<owner>_<repo>/` (retry once on failure; exact error logged in `_sources/clone_log.txt`).
2. `tar -cf - --exclude=.git` piped into `modules/<repo>/` — byte-for-byte working-tree copy, preserving modes and symlinks. VCS metadata stays in `_sources/` so the clone remains a full backup.
3. Verification enumerates `git ls-files` in the source clone and asserts each path exists in the module copy (file, symlink, or submodule directory). Counts below are from that enumeration, not from a directory-size estimate.
4. AbsentMotion's three git submodules were fetched shallow and copied too (see the addendum).

## Per-repository verification

| # | Repository | Module dir | Status | Commit | Tracked | Present | Copied | Missing | Size | License |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | [`FenomanSKY/Gainmotion`](https://github.com/FenomanSKY/Gainmotion) | `modules/Gainmotion/` | cloned (depth 1) | `a478ea3bc82e` | 343 | 343 | 343 | 0 | 308.6 MB | LICENSE |
| 2 | [`remotion-dev/skills`](https://github.com/remotion-dev/skills) | `modules/remotion-dev__skills/` | cloned (depth 1) | `5aa7ec5dea3e` | 264 | 264 | 264 | 0 | 896.2 KB | see repo |
| 3 | [`Mort1d/motion-graphics-skills`](https://github.com/Mort1d/motion-graphics-skills) | `modules/motion-graphics-skills/` | cloned (depth 1) | `7f0c3714dc81` | 86 | 86 | 86 | 0 | 11.7 MB | LICENSE |
| 4 | [`bangtutorial/bang-motion`](https://github.com/bangtutorial/bang-motion) | `modules/bang-motion/` | cloned (depth 1) | `c1aa65e921c9` | 45 | 45 | 45 | 0 | 2.2 MB | LICENSE |
| 5 | [`iart-ai/motion-skills`](https://github.com/iart-ai/motion-skills) | `modules/motion-skills/` | cloned (depth 1) | `eaa73411fc29` | 124 | 124 | 124 | 0 | 2.1 MB | LICENSE |
| 6 | [`iart-ai/motion-design-skills`](https://github.com/iart-ai/motion-design-skills) | `modules/motion-design-skills/` | cloned (depth 1) | `1af52293e16d` | 47 | 47 | 47 | 0 | 4.2 MB | LICENSE |
| 7 | [`vibe-motion/skills`](https://github.com/vibe-motion/skills) | `modules/vibe-motion__skills/` | cloned (depth 1) | `f558ec411484` | 118 | 118 | 118 | 0 | 43.2 MB | see repo |
| 8 | [`nexu-io/openmotion`](https://github.com/nexu-io/openmotion) | `modules/openmotion/` | cloned (depth 1) | `ca42dc05af6d` | 15652 | 15652 | 15,652 | 0 | 232.4 MB | LICENSE |
| 9 | [`aAAaqwq/AGI-Super-Team`](https://github.com/aAAaqwq/AGI-Super-Team) | `modules/AGI-Super-Team/` | cloned (depth 1) | `32c4bf72aefd` | 5660 | 5660 | 5,660 | 0 | 80.1 MB | LICENSE |
| 10 | [`Krishna-Modi12/frontend-design-pro`](https://github.com/Krishna-Modi12/frontend-design-pro) | `modules/frontend-design-pro/` | cloned (depth 1) | `8ff612f36fe5` | 639 | 639 | 639 | 0 | 8.6 MB | LICENSE |
| 11 | [`Vincentwei1021/video-shotcraft`](https://github.com/Vincentwei1021/video-shotcraft) | `modules/video-shotcraft/` | cloned (depth 1) | `94b137823f3e` | 1236 | 1236 | 1,235 | 0 | 52.0 MB | LICENSE |
| 12 | [`Hainrixz/editor-pro-max`](https://github.com/Hainrixz/editor-pro-max) | `modules/editor-pro-max/` | cloned (depth 1) | `2313f04f5ad4` | 172 | 172 | 156 | 0 | 1.3 MB | LICENSE |
| 13 | [`OpenMontageInc/OpenMontage`](https://github.com/OpenMontageInc/OpenMontage) | `modules/OpenMontage/` | cloned (depth 1) | `e919f29169d0` | 2310 | 2310 | 2,310 | 0 | 86.2 MB | LICENSE |
| 14 | [`0xsline/OpenChatCut`](https://github.com/0xsline/OpenChatCut) | `modules/OpenChatCut/` | cloned (depth 1) | `b9826abd7010` | 3084 | 3084 | 3,084 | 0 | 88.6 MB | LICENSE |
| 15 | [`aedev-tools/adobe-agent-skills`](https://github.com/aedev-tools/adobe-agent-skills) | `modules/adobe-agent-skills/` | cloned (depth 1) | `f47a6828e8c9` | 119 | 119 | 119 | 0 | 2.6 MB | LICENSE |
| 16 | [`Dakkshin/after-effects-mcp`](https://github.com/Dakkshin/after-effects-mcp) | `modules/Dakkshin__after-effects-mcp/` | cloned (depth 1) | `88d5fbf08b7a` | 22 | 22 | 22 | 0 | 267.2 KB | LICENSE |
| 17 | [`ishu86/after-effects-mcp`](https://github.com/ishu86/after-effects-mcp) | `modules/ishu86__after-effects-mcp/` | cloned (depth 1) | `9730cc59f565` | 55 | 55 | 55 | 0 | 617.8 KB | LICENSE |
| 18 | [`AiPersonacademy/capcut-mcp`](https://github.com/AiPersonacademy/capcut-mcp) | `modules/capcut-mcp/` | cloned (depth 1) | `37e526dfbe42` | 46 | 46 | 46 | 0 | 256.5 KB | LICENSE |
| 19 | [`EastMG/dsh-jianying-mcp`](https://github.com/EastMG/dsh-jianying-mcp) | `modules/dsh-jianying-mcp/` | cloned (depth 1) | `6d29991c1f8d` | 21 | 21 | 21 | 0 | 67.6 KB | LICENSE |
| 20 | [`mrbuslov/capcut-ai-editor`](https://github.com/mrbuslov/capcut-ai-editor) | `modules/capcut-ai-editor/` | cloned (depth 1) | `ecc81d92d5bc` | 16 | 16 | 16 | 0 | 89.5 KB | LICENSE |
| 21 | [`Comett1225/AbsentMotion`](https://github.com/Comett1225/AbsentMotion) | `modules/AbsentMotion/` | cloned (depth 1) | `fe730144ff4c` | 11091 | 11091 | 18,412 | 0 | 270.8 MB | LICENSE |
| 22 | [`kajisho5/ffmpeg-skill`](https://github.com/kajisho5/ffmpeg-skill) | `modules/ffmpeg-skill/` | cloned (depth 1) | `cd9c68ee7a01` | 631 | 631 | 631 | 0 | 63.2 MB | LICENSE |
| 23 | [`kajisho5/motion-graphics-skill`](https://github.com/kajisho5/motion-graphics-skill) | `modules/motion-graphics-skill/` | cloned (depth 1) | `c144a2ffaf64` | 104 | 104 | 104 | 0 | 1.1 MB | LICENSE |
| 24 | [`kajisho5/hyperframes-skill`](https://github.com/kajisho5/hyperframes-skill) | `modules/hyperframes-skill/` | cloned (depth 1) | `e71726f01211` | 173 | 173 | 173 | 0 | 1.2 MB | LICENSE |
| 25 | [`kajisho5/audio-production-skill`](https://github.com/kajisho5/audio-production-skill) | `modules/audio-production-skill/` | cloned (depth 1) | `85e3d9763855` | 75 | 75 | 75 | 0 | 1.0 MB | LICENSE |
| 26 | [`zhuyansen/awesome-claude-video-skills`](https://github.com/zhuyansen/awesome-claude-video-skills) | `modules/awesome-claude-video-skills/` | cloned (depth 1) | `9039670fe160` | 473 | 473 | 473 | 0 | 50.0 MB | LICENSE |

## What lives in each module

- **`modules/Gainmotion/`** — Skills #01–#12 incl. kinetic typography, lyric worlds, preset edits, product launch; shared motion-physics reference kit.
- **`modules/remotion-dev__skills/`** — Official Remotion skills: best practices, captions, maps, multimedia, markup, render, studio.
- **`modules/motion-graphics-skills/`** — HTML-scene motion graphics with headless-Chrome capture, real motion blur and an original beat-grid score.
- **`modules/bang-motion/`** — Anti-PowerPoint technique catalog and AE bridge.
- **`modules/motion-skills/`** — Modular motion skills (animation principles, lower-thirds, charts, explainer, JS animation).
- **`modules/motion-design-skills/`** — Companion motion-design package.
- **`modules/vibe-motion__skills/`** — Procedural 2D/3D renderers: Chladni, 3D earth, vinyl, fisheye, perspective, spotlight.
- **`modules/openmotion/`** — WebGL/React motion editor application (largest module by file count).
- **`modules/AGI-Super-Team/`** — Lyric↔video sync engine (LRC/SRT/JSON + Whisper) plus a large agent skill library.
- **`modules/frontend-design-pro/`** — Design catalog: canvas typography, design system, three.js, animations, research.
- **`modules/video-shotcraft/`** — 124 shot-recipe cards, Ink Press template, sound design, frame QA, JianYing draft export (tested).
- **`modules/editor-pro-max/`** — Motion-designer spec framework + Remotion/FFmpeg/Playwright agent skills.
- **`modules/OpenMontage/`** — Full-stack studio: 93 skills across generation, TTS, 3D, composition and render.
- **`modules/OpenChatCut/`** — Agent-native editor: beat-sync montage, music intelligence, cut review, export, shaders.
- **`modules/adobe-agent-skills/`** — After Effects ExtendScript automation: 60+ scripts, rules, batch, production.
- **`modules/Dakkshin__after-effects-mcp/`** — Live After Effects MCP bridge.
- **`modules/ishu86__after-effects-mcp/`** — Additional After Effects MCP implementation.
- **`modules/capcut-mcp/`** — CapCut Desktop automation MCP with timeline invariants (µs, normalized canvas).
- **`modules/dsh-jianying-mcp/`** — JianYing Pro official-connector workflow with consent and read-only-first gates.
- **`modules/capcut-ai-editor/`** — SmartCut: subtitle-driven silence/retake removal inside CapCut projects.
- **`modules/AbsentMotion/`** — Alight Motion compatible editor; 210 effects identical on import, all blend modes; XML/.amproj/.absproj.
- **`modules/ffmpeg-skill/`** — Deterministic FFmpeg toolkit: probe, cut, speed, captions, loudness, verify, look.
- **`modules/motion-graphics-skill/`** — Companion motion-graphics skill for the kajisho5 video-production stack.
- **`modules/hyperframes-skill/`** — HTML→video renderer with scene JSON, templates, alpha codecs, verified renders.
- **`modules/audio-production-skill/`** — Typed audio ops: normalise, duck, automix, stems, filler removal, provenance.
- **`modules/awesome-claude-video-skills/`** — Discovery index: 708 security-graded video/motion repositories.

## AbsentMotion submodules

The parent repository records these as gitlinks; a plain shallow clone leaves them empty. They were fetched with `git submodule update --init --depth 1` and copied verbatim:

| Path | Upstream | Commit | Files |
|---|---|---|---|
| `modules/AbsentMotion/third_party/FFamp/` | https://github.com/Comett1225/FFamp.git | `c56ade6` | 905 |
| `modules/AbsentMotion/third_party/ncnn/` | https://github.com/Tencent/ncnn.git | `7e36d25` | 4,380 |
| `modules/AbsentMotion/third_party/whisper.cpp/` | https://github.com/ggml-org/whisper.cpp.git | `d1be6fd` | 2,039 |

## Exclusions and why

| Excluded | Reason | Still available? |
|---|---|---|
| `.git/` directories inside `modules/` | VCS metadata is not a tracked source file; duplicating it would roughly double disk use. | Yes — full clones remain in `_sources/` |
| Build artifacts not tracked by git | Never existed in the clone's working tree | n/a |

Nothing else was excluded. No file was renamed inside a module; only the module directory name follows the map below.

## Module naming map

`modules/<repo-name>/` is used everywhere the repository name is unique. Four names collide upstream, so those use `owner__repo`:

| Upstream | Module |
|---|---|
| `remotion-dev/skills` | `modules/remotion-dev__skills/` |
| `vibe-motion/skills` | `modules/vibe-motion__skills/` |
| `Dakkshin/after-effects-mcp` | `modules/Dakkshin__after-effects-mcp/` |
| `ishu86/after-effects-mcp` | `modules/ishu86__after-effects-mcp/` |

## Failures

None. All 26 repositories cloned on the first attempt (no retries needed).

## Reproduction

```bash
# from the project root
cat _sources/repos.txt | xargs -P 5 -I{} _sources/clone_one.sh {}
_sources/copy_modules.sh
python3 seuzet/tools/build_manifest.py
python3 seuzet/tools/build_index.py
```

The clone script retries once, then writes the exact failure reason; nothing is ever silently skipped.
