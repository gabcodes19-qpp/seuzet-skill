# FFmpeg, Audio & QA — Seuzet sub-index

> Deterministic FFmpeg probe/cut/grade/mix, loudness and stem production, contact sheets, motion metrics, render checks and delivery review.
>
> Generated from [`INDEX.json`](../INDEX.json) by [`tools/build_subindexes.py`](../tools/build_subindexes.py). Paths are repo-root-relative; links are adjusted for `indexes/`.

**Sub-indexes:** [Motion, Speed & Camera](motion.md) · [Kinetic Typography, Lyrics & Captions](typography.md) · [After Effects Automation](after-effects.md) · [CapCut & JianYing](capcut.md) · [AbsentMotion & Alight Motion XML](absentmotion.md) · **FFmpeg, Audio & QA** · [Full index](../INDEX.md)

## Start here

| Load this | Kind | Why |
|---|---|---|
| [`playbooks/audio-sfx-and-beat-sync.md`](../playbooks/audio-sfx-and-beat-sync.md) | playbook | BPM grid, SFX placement, ducking, loudness targets. |
| [`playbooks/qa-and-anti-slop.md`](../playbooks/qa-and-anti-slop.md) | playbook | The proof packet: contact sheets, metrics, sync, loudness, reject rules. |
| [`upgrades/ffmpeg/looks.sh`](../upgrades/ffmpeg/looks.sh) | upgrade | Halation, grain, chromatic aberration, whip blur, filmic grade recipes. |
| [`upgrades/qa/contact_sheet.py`](../upgrades/qa/contact_sheet.py) | upgrade | Dependency-free 2 fps / 12 fps contact sheets with center crops. |
| [`upgrades/qa/metrics.py`](../upgrades/qa/metrics.py) | upgrade | Near-static %, mean diff and jerk on full frame and center crop. |
| [`modules/ffmpeg-skill/SKILL.md`](../modules/ffmpeg-skill/SKILL.md) | entry | Probe → plan → render → verify → look contract for local FFmpeg. |
| [`modules/audio-production-skill/SKILL.md`](../modules/audio-production-skill/SKILL.md) | entry | LUFS, ducking, stems, automix and noise-reduction execution skill. |
| [`modules/ffmpeg-skill/references/workflow.md`](../modules/ffmpeg-skill/references/workflow.md) | entry | Reference workflow for deterministic FFmpeg edits. |

## Skills

### FFmpeg & deterministic rendering

| Path | Module | Tags | Use for |
|---|---|---|---|
| [`modules/ffmpeg-skill/.claude/skills/edge-probe/SKILL.md`](../modules/ffmpeg-skill/.claude/skills/edge-probe/SKILL.md) | ffmpeg-skill | `ffmpeg` `qa-review` `color-grading` | Find the option values an ffmpeg-skill tool accepts without anyone having decided what they mean —… |
| [`modules/ffmpeg-skill/.claude/skills/verifying-external-behavior/SKILL.md`](../modules/ffmpeg-skill/.claude/skills/verifying-external-behavior/SKILL.md) | ffmpeg-skill | `qa-review` `ffmpeg` | Confirms what a third-party library, remote API, build backend, or scraped document actually does… |
| [`modules/editor-pro-max/.agents/skills/ffmpeg/SKILL.md`](../modules/editor-pro-max/.agents/skills/ffmpeg/SKILL.md) | editor-pro-max | `ffmpeg` `rendering` `audio` | Video and audio processing with FFmpeg. Use for format conversion, resizing, compression, audio… |
| [`modules/OpenChatCut/src/agent/skills/export/SKILL.md`](../modules/OpenChatCut/src/agent/skills/export/SKILL.md) | OpenChatCut | `ffmpeg` `rendering` `agent-ops` | Use when a OpenChatCut video editing or creation workflow needs export, render, download, share, final… |
| [`modules/hyperframes-skill/SKILL.md`](../modules/hyperframes-skill/SKILL.md) | hyperframes-skill | `rendering` `ffmpeg` `qa-review` | Render video from HTML scenes with HyperFrames (headless Chrome captures every frame, local ffmpeg… |
| [`modules/motion-graphics-skill/SKILL.md`](../modules/motion-graphics-skill/SKILL.md) | motion-graphics-skill | `data-viz` `rendering` `ffmpeg` | Deterministic motion-graphics rendering execution Skill for the AI Video Production Ecosystem. Use it… |
| [`modules/motion-graphics-skills/skills/motion-graphics/SKILL.md`](../modules/motion-graphics-skills/skills/motion-graphics/SKILL.md) | motion-graphics-skills | `social-formats` `audio` `rendering` | Creates showreel-grade motion graphics videos entirely from code — HTML scenes rendered frame by frame… |

### Audio, beat sync & voice

| Path | Module | Tags | Use for |
|---|---|---|---|
| [`modules/OpenChatCut/src/agent/skills/music-intelligence/SKILL.md`](../modules/OpenChatCut/src/agent/skills/music-intelligence/SKILL.md) | OpenChatCut | `audio` `lyric-sync` `agent-ops` | Run or inspect local music analysis and plan or apply beat-, downbeat-, or section-synced video cuts… |
| [`modules/OpenChatCut/src/agent/skills/transcription/SKILL.md`](../modules/OpenChatCut/src/agent/skills/transcription/SKILL.md) | OpenChatCut | `captions-whisper` `audio` `agent-ops` | Use when a video/audio task needs OpenChatCut transcription, captions, subtitles, subtitle styling… |
| [`modules/OpenChatCut/src/agent/skills/voice/SKILL.md`](../modules/OpenChatCut/src/agent/skills/voice/SKILL.md) | OpenChatCut | `asset-pipeline` `audio` `qa-review` | Text-to-Speech (TTS), voiceover, narration placement/sync, and custom sound effects (SFX) generator… |

### Review & delivery QA

| Path | Module | Tags | Use for |
|---|---|---|---|
| [`modules/OpenChatCut/src/agent/skills/cut-review/SKILL.md`](../modules/OpenChatCut/src/agent/skills/cut-review/SKILL.md) | OpenChatCut | `qa-review` `captions-whisper` `audio` | AI 审片工作流：用成片抽帧、可选的音频试听与导出 QA，对当前时间线做有证据的审片，并把可执行修改落成编辑操作。Use when the user asks to 审片 / review the cut… |
| [`modules/OpenChatCut/src/agent/skills/verification/SKILL.md`](../modules/OpenChatCut/src/agent/skills/verification/SKILL.md) | OpenChatCut | `qa-review` `agent-ops` `rendering` | Use when checking whether agent edits are reflected in the OpenChatCut project and editor. |
| [`modules/ffmpeg-skill/.claude/skills/destructive-operations/SKILL.md`](../modules/ffmpeg-skill/.claude/skills/destructive-operations/SKILL.md) | ffmpeg-skill | `qa-review` `storyboard` `audio` | Add and review preconditions on operations that delete, overwrite, rewrite history, or resolve a… |

## Reference docs

| Path | Module | Tags | Covers |
|---|---|---|---|
| [`modules/ffmpeg-skill/references/flags.md`](../modules/ffmpeg-skill/references/flags.md) | ffmpeg-skill | `ffmpeg` | Encoder/filter flags and verified option values. |
| [`modules/ffmpeg-skill/references/gotchas.md`](../modules/ffmpeg-skill/references/gotchas.md) | ffmpeg-skill | `ffmpeg` | Known FFmpeg traps and pitfalls. |
| [`modules/ffmpeg-skill/references/timestamps.md`](../modules/ffmpeg-skill/references/timestamps.md) | ffmpeg-skill | `ffmpeg` | Timestamp and timebase handling rules. |
| [`modules/ffmpeg-skill/references/report.md`](../modules/ffmpeg-skill/references/report.md) | ffmpeg-skill | `ffmpeg` | Report format for probe/render verification. |
| [`modules/ffmpeg-skill/references/scripts.md`](../modules/ffmpeg-skill/references/scripts.md) | ffmpeg-skill | `ffmpeg` `storyboard` | Bundled helper scripts and usage. |
| [`modules/audio-production-skill/docs/architecture.md`](../modules/audio-production-skill/docs/architecture.md) | audio-production-skill | `audio` | Audio production tool architecture. |
| [`modules/audio-production-skill/docs/contract.md`](../modules/audio-production-skill/docs/contract.md) | audio-production-skill | `audio` | Audio delivery contract and loudness targets. |
| [`modules/audio-production-skill/docs/decisions.md`](../modules/audio-production-skill/docs/decisions.md) | audio-production-skill | `audio` | Design decisions behind the audio pipeline. |
| [`modules/audio-production-skill/docs/ffmpeg-skill.md`](../modules/audio-production-skill/docs/ffmpeg-skill.md) | audio-production-skill | `audio` `ffmpeg` | How audio production hands off to ffmpeg-skill. |
| [`modules/video-shotcraft/references/music-beat-sync.md`](../modules/video-shotcraft/references/music-beat-sync.md) | video-shotcraft | `lyric-sync` `audio` | Beat detection and cut alignment workflow. |
| [`modules/video-shotcraft/references/sound-design.md`](../modules/video-shotcraft/references/sound-design.md) | video-shotcraft | `audio` | Sound design and SFX layering guidance. |
| [`modules/video-shotcraft/references/sfx-sourcing.md`](../modules/video-shotcraft/references/sfx-sourcing.md) | video-shotcraft | `audio` | Where and how to source SFX. |
| [`modules/video-shotcraft/references/final-review.md`](../modules/video-shotcraft/references/final-review.md) | video-shotcraft | `qa-review` | Final review checklist for delivered video. |
| [`modules/video-shotcraft/references/aesthetic-rules.md`](../modules/video-shotcraft/references/aesthetic-rules.md) | video-shotcraft | `agent-ops` | Aesthetic rules for product and brand video. |

---

Back to [README](../README.md) · [SKILL.md](../SKILL.md) · [Full index](../INDEX.md) · [INDEX.json](../INDEX.json)
