# CapCut & JianYing — Seuzet sub-index

> CapCut Desktop MCP automation, JianYing Pro official connector, smart talking-head cutdown, draft JSON recipes and editable exports.
>
> Generated from [`INDEX.json`](../INDEX.json) by [`tools/build_subindexes.py`](../tools/build_subindexes.py). Paths are repo-root-relative; links are adjusted for `indexes/`.

**Sub-indexes:** [Motion, Speed & Camera](motion.md) · [Kinetic Typography, Lyrics & Captions](typography.md) · [After Effects Automation](after-effects.md) · **CapCut & JianYing** · [AbsentMotion & Alight Motion XML](absentmotion.md) · [FFmpeg, Audio & QA](ffmpeg-audio-qa.md) · [Full index](../INDEX.md)

## Start here

| Load this | Kind | Why |
|---|---|---|
| [`playbooks/format-bridges.md`](../playbooks/format-bridges.md) | playbook | Editable CapCut/JianYing delivery, bake boundaries and handoff rules. |
| [`upgrades/capcut/draft_keyframes.md`](../upgrades/capcut/draft_keyframes.md) | upgrade | µs-safe timing, speed curves, keyframe recipes and lane packing. |
| [`modules/capcut-mcp/skills/capcut/SKILL.md`](../modules/capcut-mcp/skills/capcut/SKILL.md) | entry | CapCut Desktop automation: timeline invariants, keyframes, captions. |
| [`modules/dsh-jianying-mcp/SKILL.md`](../modules/dsh-jianying-mcp/SKILL.md) | entry | JianYing Pro official MCP channel: read-only-first workflow. |
| [`modules/capcut-ai-editor/README.md`](../modules/capcut-ai-editor/README.md) | entry | SmartCut: subtitle-driven silence and retake removal. |
| [`modules/video-shotcraft/references/jianying-export.md`](../modules/video-shotcraft/references/jianying-export.md) | entry | Tested JianYing draft export path from a finished cut. |

## Entries & code

### Draft automation & export code

| Path | Module | Tags | Use for |
|---|---|---|---|
| [`modules/capcut-mcp/src/capcut/draft-builder.ts`](../modules/capcut-mcp/src/capcut/draft-builder.ts) | capcut-mcp | — | Builds CapCut draft JSON from tool calls. |
| [`modules/capcut-mcp/src/index.ts`](../modules/capcut-mcp/src/index.ts) | capcut-mcp | — | CapCut MCP server entry and tool registration. |
| [`modules/capcut-mcp/src/utils/srt-parser.ts`](../modules/capcut-mcp/src/utils/srt-parser.ts) | capcut-mcp | — | SRT parsing for captions and subtitles. |
| [`modules/capcut-mcp/examples/create_viral_reel.ts`](../modules/capcut-mcp/examples/create_viral_reel.ts) | capcut-mcp | — | End-to-end viral reel example. |
| [`modules/capcut-mcp/README.md`](../modules/capcut-mcp/README.md) | capcut-mcp | — | Install, schemas and CapCut Desktop setup. |
| [`modules/dsh-jianying-mcp/README.md`](../modules/dsh-jianying-mcp/README.md) | dsh-jianying-mcp | — | JianYing Pro connector install and host setup. |
| [`modules/capcut-ai-editor/src/smartcut/server.py`](../modules/capcut-ai-editor/src/smartcut/server.py) | capcut-ai-editor | — | SmartCut MCP server implementation. |
| [`modules/video-shotcraft/jianying-export/mac_draft.py`](../modules/video-shotcraft/jianying-export/mac_draft.py) | video-shotcraft | — | macOS JianYing draft generator. |
| [`modules/video-shotcraft/jianying-export/windows_draft.py`](../modules/video-shotcraft/jianying-export/windows_draft.py) | video-shotcraft | — | Windows JianYing draft generator. |

## Reference docs

| Path | Module | Tags | Covers |
|---|---|---|---|
| [`modules/dsh-jianying-mcp/docs/DETAIL.md`](../modules/dsh-jianying-mcp/docs/DETAIL.md) | dsh-jianying-mcp | `capcut-jianying` `agent-ops` | Design details and protocol notes for the JianYing connector. |
| [`modules/dsh-jianying-mcp/references/tool-map.md`](../modules/dsh-jianying-mcp/references/tool-map.md) | dsh-jianying-mcp | `capcut-jianying` `data-viz` `agent-ops` | Map of every exposed JianYing tool and its parameters. |
| [`modules/dsh-jianying-mcp/references/host-mapping.md`](../modules/dsh-jianying-mcp/references/host-mapping.md) | dsh-jianying-mcp | `capcut-jianying` `data-viz` `agent-ops` | Host/app mapping for the JianYing connector. |
| [`modules/dsh-jianying-mcp/references/troubleshooting.md`](../modules/dsh-jianying-mcp/references/troubleshooting.md) | dsh-jianying-mcp | `capcut-jianying` `agent-ops` | Common connector failures and fixes. |
| [`modules/video-shotcraft/jianying-export/smoke_test.py`](../modules/video-shotcraft/jianying-export/smoke_test.py) | video-shotcraft | — | Smoke test for the JianYing draft export pipeline. |

---

Back to [README](../README.md) · [SKILL.md](../SKILL.md) · [Full index](../INDEX.md) · [INDEX.json](../INDEX.json)
