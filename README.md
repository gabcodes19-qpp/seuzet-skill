<div align="center">

<img src="assets/readme/seuzet-hero.svg" width="100%" alt="Seuzet — animated wordmark with a cubic-bezier motion curve and keyframes" />

**Seuzet turns any AI coding agent into a veteran video editor** — kinetic edits, lyric videos, motion graphics, camera/VFX, grade, mix and editable project delivery, with a QA gate that refuses to call a draft "done".

**26 repos** · **1,626 indexed skills** · **6 playbooks** · **executable upgrades**

<img src="assets/readme/seuzet-pipeline.svg" width="100%" alt="Animated workflow: PROBE → SYNC → PLAN → BUILD → RENDER → QA" />

<img src="assets/readme/seuzet-engines.svg" width="100%" alt="Target engines: Remotion, After Effects, CapCut/JianYing, AbsentMotion/AM, FFmpeg" />

</div>

## Install

The clone is the skill folder (`SKILL.md` sits at its root). It carries all 26 source repositories (~1.5 GB); `--depth 1` skips git history. Restart or reload your agent after cloning.

**OpenCode (incl. DeepSeek models)**
```bash
git clone --depth 1 https://github.com/gabcodes19-qpp/seuzet-skill.git ~/.config/opencode/skills/seuzet
```

**Claude Code** (`~/.claude/skills/seuzet/`)
```bash
git clone --depth 1 https://github.com/gabcodes19-qpp/seuzet-skill.git ~/.claude/skills/seuzet
```

**Gemini CLI**
```bash
git clone --depth 1 https://github.com/gabcodes19-qpp/seuzet-skill.git ~/.gemini/skills/seuzet
```

**Google Antigravity** (project skill folder; invoke with `/seuzet`)
```bash
mkdir -p .agents/skills
git clone --depth 1 https://github.com/gabcodes19-qpp/seuzet-skill.git .agents/skills/seuzet
```
For a personal install, clone into `~/.gemini/config/skills/seuzet` instead, then type `/seuzet`.

**OpenAI Codex**
```bash
git clone --depth 1 https://github.com/gabcodes19-qpp/seuzet-skill.git ~/.codex/skills/seuzet
```

**Cursor**
```bash
mkdir -p .cursor/skills
git clone --depth 1 https://github.com/gabcodes19-qpp/seuzet-skill.git .cursor/skills/seuzet
```

**Plain Chat / Muse** — no skills folder: download `SKILL.md` + the target playbook and attach them to the chat
```bash
curl -LO https://raw.githubusercontent.com/gabcodes19-qpp/seuzet-skill/main/SKILL.md
curl -LO https://raw.githubusercontent.com/gabcodes19-qpp/seuzet-skill/main/playbooks/qa-and-anti-slop.md
curl -LO https://raw.githubusercontent.com/gabcodes19-qpp/seuzet-skill/main/playbooks/molob-flow-and-graphs.md  # or your target playbook
```
Attach all downloaded files to the chat, then paste a prompt below.

## Example prompts

- `Seuzet: cut a 15s 9:16 velocity edit from ./footage to ./track.mp3 (128 BPM); deliver MP4 + contact-sheet QA. Style: hard cuts, warm halation, mono captions.`
- `Seuzet: make a 30s lyric video from ./song.mp3 + ./lyrics.lrc as a 3D kinetic-type world; deliver 60 fps MP4 + editable CapCut draft.`
- `Seuzet: automate this After Effects comp with ExtendScript — build the rig, batch-render three variants, preflight before export.`
- `Seuzet: turn this 12-minute talking-head recording into three 30s vertical shorts with captions; keep the strongest hooks, remove filler.`
- `Seuzet: build an editable AbsentMotion/Alight scene XML for a 6s logo sting, then verify the render.`

## Repo map

| Top-level folder | What it holds |
|---|---|
| [`indexes/`](indexes/) | Six lean domain routers — start here |
| [`playbooks/`](playbooks/) | Six master guides: motion, type, camera/VFX, audio, format bridges, QA |
| [`upgrades/`](upgrades/) | Executable easing/camera/type code, impact kit, FFmpeg looks, QA tools, AE rig, Alight builder |
| [`modules/`](modules/) | All 26 upstream repositories, verbatim and read-only |
| [`assets/`](assets/readme/) | Animated SVG diagrams used in this README |
| [`tools/`](tools/) | Index, sub-index and manifest builders |
| [`tests/`](tests/) | Fast smoke test (syntax, JSON, SVG, CLI demo) |
| [`.github/`](.github/) | CI workflow running the smoke test |

Route by task: [motion](indexes/motion.md) · [typography & lyrics](indexes/typography.md) · [After Effects](indexes/after-effects.md) · [CapCut / JianYing](indexes/capcut.md) · [AbsentMotion / Alight](indexes/absentmotion.md) · [FFmpeg, audio & QA](indexes/ffmpeg-audio-qa.md). Root entrypoints: [`SKILL.md`](SKILL.md), [`AGENTS.md`](AGENTS.md), [`CLAUDE.md`](CLAUDE.md), [`GEMINI.md`](GEMINI.md), full index [`INDEX.md`](INDEX.md) / [`INDEX.json`](INDEX.json).

**Zero deletions:** every upstream file in `modules/` is preserved verbatim — 49,910 files across 26 repos, 0 dropped; provenance and per-repo counts are in [`MERGE_MANIFEST.md`](MERGE_MANIFEST.md).
**License:** MIT covers the Seuzet layer (`SKILL.md`, `playbooks/`, `upgrades/`, `indexes/`, `tools/`); each module keeps its own upstream license.
