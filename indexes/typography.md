# Kinetic Typography, Lyrics & Captions — Seuzet sub-index

> Kinetic type systems, lyric-video choreography, syllable timing, captions/subtitles and canvas/WebGL typography.
>
> Generated from [`INDEX.json`](../INDEX.json) by [`tools/build_subindexes.py`](../tools/build_subindexes.py). Paths are repo-root-relative; links are adjusted for `indexes/`.

**Sub-indexes:** [Motion, Speed & Camera](motion.md) · **Kinetic Typography, Lyrics & Captions** · [After Effects Automation](after-effects.md) · [CapCut & JianYing](capcut.md) · [AbsentMotion & Alight Motion XML](absentmotion.md) · [FFmpeg, Audio & QA](ffmpeg-audio-qa.md) · [Full index](../INDEX.md)

## Start here

| Load this | Kind | Why |
|---|---|---|
| [`playbooks/kinetic-typography.md`](../playbooks/kinetic-typography.md) | playbook | Type in camera space, syllable sync, stagger math, safe areas, reject list. |
| [`playbooks/audio-sfx-and-beat-sync.md`](../playbooks/audio-sfx-and-beat-sync.md) | playbook | BPM grid, anchors, lyric timings and audio loudness targets. |
| [`upgrades/motion-core/typography.ts`](../upgrades/motion-core/typography.ts) | upgrade | Stagger math, safe areas, reading-speed validator, tracking curves. |
| [`modules/AGI-Super-Team/skills/lyrics-video-sync/SKILL.md`](../modules/AGI-Super-Team/skills/lyrics-video-sync/SKILL.md) | entry | Lyric ↔ clip alignment: LRC/SRT/JSON timelines, Whisper extraction. |
| [`modules/Gainmotion/skills/gainmotion/SKILL.md`](../modules/Gainmotion/skills/gainmotion/SKILL.md) | entry | Gainmotion router for 60 fps kinetic lyric worlds. |
| [`modules/frontend-design-pro/catalog/canvas-typography/SKILL.md`](../modules/frontend-design-pro/catalog/canvas-typography/SKILL.md) | entry | Generative type: particle text, scramble, text-on-path, DPR rules. |

## Skills

### Lyric worlds & kinetic type recipes

| Path | Module | Tags | Use for |
|---|---|---|---|
| [`modules/Gainmotion/skills/motion-text/SKILL.md`](../modules/Gainmotion/skills/motion-text/SKILL.md) | Gainmotion | `lyric-sync` `color-grading` `kinetic-typography` | Create 60 fps vertical (1080x1920, BT.709) VSCode-style 3D kinetic lyric and code-poetry videos using… |
| [`modules/Gainmotion/skills/kinetic-3d-sculpture/SKILL.md`](../modules/Gainmotion/skills/kinetic-3d-sculpture/SKILL.md) | Gainmotion | `kinetic-typography` `camera-3d` `lyric-sync` | Create 60 fps 3D kinetic typography sculpture lyric videos (1920x1080 default 16:9 or custom even… |
| [`modules/Gainmotion/skills/os-world-lyric/SKILL.md`](../modules/Gainmotion/skills/os-world-lyric/SKILL.md) | Gainmotion | `lyric-sync` `kinetic-typography` `ffmpeg` | Create 60 fps interactive multi-app 3D OS world lyric videos (1080x1080 default or custom even aspect… |
| [`modules/Gainmotion/skills/editorial-loop-lyric/SKILL.md`](../modules/Gainmotion/skills/editorial-loop-lyric/SKILL.md) | Gainmotion | `lyric-sync` `storyboard` `transitions` | Create 60 fps seamless 7-act theatrical editorial kinetic lyric loop videos (1440x1080 default 4:3 or… |
| [`modules/Gainmotion/skills/desktop-atlas-lyric/SKILL.md`](../modules/Gainmotion/skills/desktop-atlas-lyric/SKILL.md) | Gainmotion | `lyric-sync` `data-viz` `web-ui-motion` | Create 60 fps multi-world 3D desktop OS, vector cartographic atlas, and living broadsheet lyric videos… |
| [`modules/Gainmotion/skills/noir-halation-lyric/SKILL.md`](../modules/Gainmotion/skills/noir-halation-lyric/SKILL.md) | Gainmotion | `color-grading` `lyric-sync` `camera-3d` | Create 60 fps hybrid 2D-on-footage and sculptural 3D-in-void 35mm darkroom noir halation lyric films… |
| [`modules/Gainmotion/skills/poetic-spotlight-lyric/SKILL.md`](../modules/Gainmotion/skills/poetic-spotlight-lyric/SKILL.md) | Gainmotion | `lyric-sync` `social-formats` `web-ui-motion` | Create 60 fps vertical (1080x1920, BT.709) one-take poetic spotlight lyric videos with literary serif… |
| [`modules/Gainmotion/skills/vscode-oled-lyric/SKILL.md`](../modules/Gainmotion/skills/vscode-oled-lyric/SKILL.md) | Gainmotion | `lyric-sync` `social-formats` `ffmpeg` | Create 60 fps or 120 fps vertical (1080x1920, BT.709) authentic VS Code 3D macro-OLED kinetic lyric… |
| [`modules/bang-motion/SKILL.md`](../modules/bang-motion/SKILL.md) | bang-motion | `kinetic-typography` `data-viz` `rendering` | Membangun motion graphic sinematik di browser (promo video, opener, intro, bumper, kinetic typography… |
| [`modules/remotion-dev__skills/skills/remotion-captions/SKILL.md`](../modules/remotion-dev__skills/skills/remotion-captions/SKILL.md) | remotion-dev__skills | `captions-whisper` `rendering` `kinetic-typography` | Transcribing, displaying and animating captions |

### Captions, subtitles & talking-head text

| Path | Module | Tags | Use for |
|---|---|---|---|
| [`modules/OpenChatCut/src/agent/skills/transcription/SKILL.md`](../modules/OpenChatCut/src/agent/skills/transcription/SKILL.md) | OpenChatCut | `captions-whisper` `audio` `agent-ops` | Use when a video/audio task needs OpenChatCut transcription, captions, subtitles, subtitle styling… |
| [`modules/OpenChatCut/src/agent/skills/motion-graphic-placement/SKILL.md`](../modules/OpenChatCut/src/agent/skills/motion-graphic-placement/SKILL.md) | OpenChatCut | `data-viz` `captions-whisper` `kinetic-typography` | Add motion graphics at the right moments without blocking the story. Use when the user wants to… |
| [`modules/OpenChatCut/src/agent/skills/long-video-to-shorts/SKILL.md`](../modules/OpenChatCut/src/agent/skills/long-video-to-shorts/SKILL.md) | OpenChatCut | `social-formats` `captions-whisper` `agent-ops` | Cut one long podcast, interview, course, livestream, or other source video into social-ready shorts… |
| [`modules/OpenChatCut/src/agent/skills/cut-review/SKILL.md`](../modules/OpenChatCut/src/agent/skills/cut-review/SKILL.md) | OpenChatCut | `qa-review` `captions-whisper` `audio` | AI 审片工作流：用成片抽帧、可选的音频试听与导出 QA，对当前时间线做有证据的审片，并把可执行修改落成编辑操作。Use when the user asks to 审片 / review the cut… |
| [`modules/OpenChatCut/src/agent/skills/create-motion-graphics/SKILL.md`](../modules/OpenChatCut/src/agent/skills/create-motion-graphics/SKILL.md) | OpenChatCut | `data-viz` `ae-automation` `agent-ops` | Use whenever the agent needs to add, create, hand-author, patch, or place Motion Graphic JSX assets in… |
| [`modules/remotion-dev__skills/skills/remotion-elements/SKILL.md`](../modules/remotion-dev__skills/skills/remotion-elements/SKILL.md) | remotion-dev__skills | `rendering` `qa-review` `captions-whisper` | Installs Elements, reusable video components such as titles, backgrounds, charts and caption styles… |
| [`modules/motion-skills/skills/explainer-video/SKILL.md`](../modules/motion-skills/skills/explainer-video/SKILL.md) | motion-skills | `storyboard` `captions-whisper` `data-viz` | This skill should be used when the user asks to "make an explainer video", "a 30-second explainer"… |
| [`modules/motion-skills/skills/talking-head-b-roll/SKILL.md`](../modules/motion-skills/skills/talking-head-b-roll/SKILL.md) | motion-skills | `data-viz` `captions-whisper` `rendering` | Add b-roll motion graphics to a talking-head video. Transcribes the recording with word timings… |

### Type systems, lower-thirds & layout

| Path | Module | Tags | Use for |
|---|---|---|---|
| [`modules/frontend-design-pro/catalog/design-system/SKILL.md`](../modules/frontend-design-pro/catalog/design-system/SKILL.md) | frontend-design-pro | `kinetic-typography` `web-ui-motion` `speed-graphs` | Design tokens, OKLCH palettes, typography scales, spacing, theming, dark mode, brand systems, Figma… |
| [`modules/frontend-design-pro/catalog/component-patterns/SKILL.md`](../modules/frontend-design-pro/catalog/component-patterns/SKILL.md) | frontend-design-pro | `web-ui-motion` `kinetic-typography` `camera-3d` | Patterns from modern component libraries — animated text, wrapper effects, ambient backgrounds, and… |
| [`modules/motion-skills/skills/lower-thirds/SKILL.md`](../modules/motion-skills/skills/lower-thirds/SKILL.md) | motion-skills | `rendering` `storyboard` `ffmpeg` | Make animated lower thirds and other broadcast overlays (name straps, corner bugs, subscribe… |
| [`modules/motion-design-skills/skills/remotion-video/SKILL.md`](../modules/motion-design-skills/skills/remotion-video/SKILL.md) | motion-design-skills | `rendering` `data-viz` `web-ui-motion` | This skill should be used when the user asks to "make a video with Remotion", "create a… |

## Reference docs

| Path | Module | Tags | Covers |
|---|---|---|---|
| [`modules/video-shotcraft/references/music-beat-sync.md`](../modules/video-shotcraft/references/music-beat-sync.md) | video-shotcraft | `lyric-sync` `audio` | Beat and lyric timing workflow for shot-synced edits. |
| [`modules/AGI-Super-Team/docs/skills-matrix.md`](../modules/AGI-Super-Team/docs/skills-matrix.md) | AGI-Super-Team | `agent-ops` | Catalog of AGI Super Team skills, including lyric/video sync. |

---

Back to [README](../README.md) · [SKILL.md](../SKILL.md) · [Full index](../INDEX.md) · [INDEX.json](../INDEX.json)
