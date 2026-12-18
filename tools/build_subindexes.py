#!/usr/bin/env python3
"""Generate the lean domain sub-indexes under indexes/ from INDEX.json.

The full INDEX.md / INDEX.json stay untouched. Every entry in a generated
section is resolved against INDEX.json (so paths, tags and descriptions stay
in sync); a small curated set of playbooks, upgrades, fixtures and docs that
are not indexed as skills is listed explicitly. Deterministic: same input,
same output.

Usage:
    python3 tools/build_subindexes.py
    python3 tools/build_subindexes.py --check   # fail if indexes/ is stale
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT_DIR = ROOT / "indexes"
DATA = json.loads((ROOT / "INDEX.json").read_text(encoding="utf-8"))
ENTRIES = DATA["entries"]
REF_DOCS = DATA["reference_docs"]
DOC_TAGS = {d["path"]: d["tags"] for d in REF_DOCS}
ENTRY_TAGS = {e["path"]: e["tags"] for e in ENTRIES}


def clean(text: str, limit: int = 104) -> str:
    text = re.sub(r"<[^>]+>", " ", text or "")
    text = re.sub(r"\s+", " ", text).strip()
    text = text.replace("|", "\\|")
    if len(text) > limit:
        cut = text[: limit - 1].rsplit(" ", 1)[0].rstrip(".,;:")
        text = cut + "…"
    return text


def tags_str(tags) -> str:
    tags = [t for t in (tags or []) if t]
    return " ".join(f"`{t}`" for t in tags) if tags else "—"


def link(path: str) -> str:
    return f"[`{path}`](../{path})"


def module_of(path: str) -> str:
    parts = path.split("/")
    return parts[1] if len(parts) > 2 and parts[0] == "modules" else "—"


def require(path: str) -> str:
    if not (ROOT / path).is_file():
        raise SystemExit(f"ERROR: referenced path does not exist: {path}")
    return path


def find_entry(module: str, name: str) -> dict:
    cands = [e for e in ENTRIES if e["module"] == module and e["name"] == name]
    if not cands:
        raise SystemExit(f"ERROR: no INDEX.json entry for ({module!r}, {name!r})")
    cands.sort(key=lambda e: e["path"])
    return cands[0]


INDEXES = [
    {
        "slug": "motion",
        "title": "Motion, Speed & Camera",
        "summary": (
            "Velocity edits, speed graphs, easing physics, 3D camera choreography, "
            "transitions, impacts, color and procedural VFX."
        ),
        "start": [
            ("playbook", "playbooks/molob-flow-and-graphs.md",
             "Overlap physics, cubic-bezier curve table, velocity ramps, impact envelopes."),
            ("playbook", "playbooks/camera-vfx-and-compositing.md",
             "3D camera rigs, shake decks, parallax, halation, LUTs and VFX order."),
            ("playbook", "playbooks/format-bridges.md",
             "Remotion ↔ AE ↔ CapCut ↔ AbsentMotion ↔ FFmpeg bake boundaries."),
            ("upgrade", "upgrades/motion-core/easing.ts",
             "Executable curve table, ping-pong schedules, non-drifting beat grid."),
            ("upgrade", "upgrades/motion-core/camera.ts",
             "Pose algebra, handheld drift, shake decks, dolly zoom, orbit, camera-space type."),
            ("upgrade", "upgrades/motion-core/impact-kit.tsx",
             "Flash, shake, RGB split, scale punch, whip blur with anticipation and recovery."),
            ("entry", "modules/Gainmotion/shared/reference-skills/kinetic-mograph-master/SKILL.md",
             "Gainmotion physics master: additive keyframe overlap and curve taxonomy."),
            ("entry", "modules/Gainmotion/skills/gainmotion/SKILL.md",
             "Gainmotion studio router for the 60 fps lyric/motion worlds."),
            ("entry", "modules/remotion-dev__skills/skills/remotion-best-practices/SKILL.md",
             "Official Remotion router: compositions, timing, media, render."),
            ("entry", "modules/OpenChatCut/src/agent/skills/beat-sync-montage/SKILL.md",
             "Beat-sync montage method: density arcs, anchors, breathing room."),
            ("entry", "modules/video-shotcraft/SKILL.md",
             "Shot-card library, product film pipeline and Remotion templates."),
            ("entry", "modules/OpenMontage/.agents/skills/create-video/SKILL.md",
             "OpenMontage full-studio router (93 skills, generation + render)."),
        ],
        "sections": [
            {
                "title": "Speed, timing & impact",
                "picks": [
                    ("motion-design-skills", "animation-principles"),
                    ("motion-design-skills", "beat-sync-editing"),
                    ("motion-skills", "animation-principles"),
                    ("motion-skills", "javascript-animation"),
                    ("frontend-design-pro", "animations"),
                    ("vibe-motion__skills", "disney-animation-rule-skill"),
                    ("vibe-motion__skills", "brand-launch-video-star"),
                    ("vibe-motion__skills", "pixel2motion"),
                    ("editor-pro-max", "awwwards-animations"),
                    ("remotion-dev__skills", "remotion-markup"),
                ],
            },
            {
                "title": "Camera, transitions, color & procedural VFX",
                "picks": [
                    ("Gainmotion", "cobalt-paper-pop"),
                    ("Gainmotion", "saas-product-launch"),
                    ("Gainmotion", "kinetic-3d-sculpture"),
                    ("Gainmotion", "noir-halation-lyric"),
                    ("OpenChatCut", "shader-gen"),
                    ("motion-design-skills", "motion-background"),
                    ("motion-skills", "motion-art-direction"),
                    ("frontend-design-pro", "threejs-3d"),
                    ("vibe-motion__skills", "threejs-earth-render"),
                    ("vibe-motion__skills", "perspective-illusion"),
                ],
            },
            {
                "title": "OpenMontage studio & Three.js",
                "picks": [
                    ("OpenMontage", "threejs-animation"),
                    ("OpenMontage", "threejs-postprocessing"),
                    ("OpenMontage", "threejs-shaders"),
                    ("OpenMontage", "canvas-procedural-animation"),
                    ("OpenMontage", "visual-style"),
                    ("OpenMontage", "remotion"),
                    ("OpenMontage", "framer-motion"),
                ],
            },
        ],
        "docs": [
            ("modules/vibe-motion__skills/disney-animation-rule-skill/references/twelve-principles.md",
             "Twelve animation principles translated into practical engineering rules."),
            ("modules/vibe-motion__skills/brand-launch-video-star/references/motion-quality.md",
             "Motion quality bar for short brand/product films."),
            ("modules/bang-motion/references/techniques.md",
             "Anti-PowerPoint motion technique catalog from bang-motion."),
            ("modules/bang-motion/references/anti-ppt.md",
             "The original anti-slide-motion brief."),
        ],
    },
    {
        "slug": "typography",
        "title": "Kinetic Typography, Lyrics & Captions",
        "summary": (
            "Kinetic type systems, lyric-video choreography, syllable timing, "
            "captions/subtitles and canvas/WebGL typography."
        ),
        "start": [
            ("playbook", "playbooks/kinetic-typography.md",
             "Type in camera space, syllable sync, stagger math, safe areas, reject list."),
            ("playbook", "playbooks/audio-sfx-and-beat-sync.md",
             "BPM grid, anchors, lyric timings and audio loudness targets."),
            ("upgrade", "upgrades/motion-core/typography.ts",
             "Stagger math, safe areas, reading-speed validator, tracking curves."),
            ("entry", "modules/AGI-Super-Team/skills/lyrics-video-sync/SKILL.md",
             "Lyric ↔ clip alignment: LRC/SRT/JSON timelines, Whisper extraction."),
            ("entry", "modules/Gainmotion/skills/gainmotion/SKILL.md",
             "Gainmotion router for 60 fps kinetic lyric worlds."),
            ("entry", "modules/frontend-design-pro/catalog/canvas-typography/SKILL.md",
             "Generative type: particle text, scramble, text-on-path, DPR rules."),
        ],
        "sections": [
            {
                "title": "Lyric worlds & kinetic type recipes",
                "picks": [
                    ("Gainmotion", "motion-text"),
                    ("Gainmotion", "kinetic-3d-sculpture"),
                    ("Gainmotion", "os-world-lyric"),
                    ("Gainmotion", "editorial-loop-lyric"),
                    ("Gainmotion", "desktop-atlas-lyric"),
                    ("Gainmotion", "noir-halation-lyric"),
                    ("Gainmotion", "poetic-spotlight-lyric"),
                    ("Gainmotion", "vscode-oled-lyric"),
                    ("frontend-design-pro", "canvas-typography"),
                    ("bang-motion", "bang-motion"),
                    ("remotion-dev__skills", "remotion-captions"),
                ],
            },
            {
                "title": "Captions, subtitles & talking-head text",
                "picks": [
                    ("OpenChatCut", "transcription"),
                    ("OpenChatCut", "motion-graphic-placement"),
                    ("OpenChatCut", "long-video-to-shorts"),
                    ("OpenChatCut", "cut-review"),
                    ("OpenChatCut", "create-motion-graphics"),
                    ("remotion-dev__skills", "remotion-elements"),
                    ("motion-skills", "explainer-video"),
                    ("motion-skills", "talking-head-b-roll"),
                ],
            },
            {
                "title": "Type systems, lower-thirds & layout",
                "picks": [
                    ("frontend-design-pro", "design-system"),
                    ("frontend-design-pro", "component-patterns"),
                    ("motion-skills", "lower-thirds"),
                    ("motion-design-skills", "remotion-video"),
                ],
            },
        ],
        "docs": [
            ("modules/video-shotcraft/references/music-beat-sync.md",
             "Beat and lyric timing workflow for shot-synced edits."),
            ("modules/AGI-Super-Team/docs/skills-matrix.md",
             "Catalog of AGI Super Team skills, including lyric/video sync."),
        ],
    },
    {
        "slug": "after-effects",
        "title": "After Effects Automation",
        "summary": (
            "After Effects ExtendScript automation, expressions, built-in script "
            "library, live AE MCP bridges and Lottie/Framer bridges."
        ),
        "start": [
            ("playbook", "playbooks/format-bridges.md",
             "When to stay editable in AE versus bake to MP4, and how to label the bake."),
            ("playbook", "playbooks/qa-and-anti-slop.md",
             "Proof packet and rejection rules every AE delivery must pass."),
            ("upgrade", "upgrades/after-effects/seuzet-impact-suite.jsx",
             "ES3-safe rig builder, impact keyframer, shake/split/wiggle expressions."),
            ("entry", "modules/adobe-agent-skills/skills/after-effects/SKILL.md",
             "Primary AE automation entry: ExtendScript runner, batch, templates."),
            ("entry", "modules/adobe-agent-skills/skills/after-effects/rules/expressions.md",
             "Expression vs ExtendScript rules, wiggle/loopOut patterns."),
            ("entry", "modules/Dakkshin__after-effects-mcp/README.md",
             "Live After Effects MCP bridge setup and tool surface."),
        ],
        "sections": [
            {
                "title": "AE skills & bridges",
                "picks": [
                    ("adobe-agent-skills", "after-effects"),
                    ("ishu86__after-effects-mcp", "ae-mcp"),
                    ("motion-design-skills", "after-effects"),
                    ("OpenMontage", "lottie-bodymovin"),
                    ("OpenMontage", "framer-motion"),
                    ("OpenMontage", "remotion-to-hyperframes"),
                ],
            },
            {
                "title": "ExtendScript rule files (adobe-agent-skills)",
                "rows": [
                    ("modules/adobe-agent-skills/skills/after-effects/rules/extendscript-fundamentals.md",
                     "ES3 syntax, file access and runtime fundamentals."),
                    ("modules/adobe-agent-skills/skills/after-effects/rules/keyframes-animation.md",
                     "Keyframe, easing and animation scripting rules."),
                    ("modules/adobe-agent-skills/skills/after-effects/rules/layer-manipulation.md",
                     "Layer creation, selection, transforms and timing."),
                    ("modules/adobe-agent-skills/skills/after-effects/rules/composition-management.md",
                     "Comp creation, settings and project structure."),
                    ("modules/adobe-agent-skills/skills/after-effects/rules/effects.md",
                     "Applying and animating effect properties."),
                    ("modules/adobe-agent-skills/skills/after-effects/rules/batch-operations.md",
                     "Batch execution over comps, layers and projects."),
                    ("modules/adobe-agent-skills/skills/after-effects/rules/rendering.md",
                     "Render queue, output modules and export."),
                    ("modules/adobe-agent-skills/skills/after-effects/rules/assets-footage.md",
                     "Footage import, relinking and asset dependencies."),
                ],
            },
            {
                "title": "Handy built-in scripts (adobe-agent-skills)",
                "rows": [
                    ("modules/adobe-agent-skills/skills/after-effects/scripts/easing-presets.jsx",
                     "Apply reusable easing presets to selected keyframes."),
                    ("modules/adobe-agent-skills/skills/after-effects/scripts/layer-stagger.jsx",
                     "Stagger layer in/out timing across a selection."),
                    ("modules/adobe-agent-skills/skills/after-effects/scripts/contact-sheet.jsx",
                     "Build an in-AE contact sheet for frame QA."),
                    ("modules/adobe-agent-skills/skills/after-effects/scripts/preflight.jsx",
                     "Preflight checks before render or handoff."),
                ],
            },
        ],
        "docs": [
            ("modules/adobe-agent-skills/docs/script-descriptions.md",
             "Catalog of every bundled ExtendScript tool and what it does."),
            ("modules/adobe-agent-skills/docs/benchmark.md",
             "Benchmark results for the AE automation suite."),
            ("modules/adobe-agent-skills/skills/after-effects/references/ae-api-versions.md",
             "After Effects scripting API availability by version."),
            ("modules/ishu86__after-effects-mcp/SKILL/examples.md",
             "Worked ae-mcp examples for live AE editing."),
            ("modules/bang-motion/references/ae-bridge-higgsfield.md",
             "bang-motion → After Effects bridge notes."),
        ],
    },
    {
        "slug": "capcut",
        "title": "CapCut & JianYing",
        "entries_heading": "Entries & code",
        "summary": (
            "CapCut Desktop MCP automation, JianYing Pro official connector, "
            "smart talking-head cutdown, draft JSON recipes and editable exports."
        ),
        "start": [
            ("playbook", "playbooks/format-bridges.md",
             "Editable CapCut/JianYing delivery, bake boundaries and handoff rules."),
            ("upgrade", "upgrades/capcut/draft_keyframes.md",
             "µs-safe timing, speed curves, keyframe recipes and lane packing."),
            ("entry", "modules/capcut-mcp/skills/capcut/SKILL.md",
             "CapCut Desktop automation: timeline invariants, keyframes, captions."),
            ("entry", "modules/dsh-jianying-mcp/SKILL.md",
             "JianYing Pro official MCP channel: read-only-first workflow."),
            ("entry", "modules/capcut-ai-editor/README.md",
             "SmartCut: subtitle-driven silence and retake removal."),
            ("entry", "modules/video-shotcraft/references/jianying-export.md",
             "Tested JianYing draft export path from a finished cut."),
        ],
        "sections": [
            {
                "title": "Skills",
                "picks": [
                    ("capcut-mcp", "capcut"),
                    ("dsh-jianying-mcp", "jianying-mcp"),
                ],
            },
            {
                "title": "Draft automation & export code",
                "rows": [
                    ("modules/capcut-mcp/src/capcut/draft-builder.ts",
                     "Builds CapCut draft JSON from tool calls."),
                    ("modules/capcut-mcp/src/index.ts",
                     "CapCut MCP server entry and tool registration."),
                    ("modules/capcut-mcp/src/utils/srt-parser.ts",
                     "SRT parsing for captions and subtitles."),
                    ("modules/capcut-mcp/examples/create_viral_reel.ts",
                     "End-to-end viral reel example."),
                    ("modules/capcut-mcp/README.md",
                     "Install, schemas and CapCut Desktop setup."),
                    ("modules/dsh-jianying-mcp/README.md",
                     "JianYing Pro connector install and host setup."),
                    ("modules/capcut-ai-editor/src/smartcut/server.py",
                     "SmartCut MCP server implementation."),
                    ("modules/video-shotcraft/jianying-export/mac_draft.py",
                     "macOS JianYing draft generator."),
                    ("modules/video-shotcraft/jianying-export/windows_draft.py",
                     "Windows JianYing draft generator."),
                ],
            },
        ],
        "docs": [
            ("modules/dsh-jianying-mcp/docs/DETAIL.md",
             "Design details and protocol notes for the JianYing connector."),
            ("modules/dsh-jianying-mcp/references/tool-map.md",
             "Map of every exposed JianYing tool and its parameters."),
            ("modules/dsh-jianying-mcp/references/host-mapping.md",
             "Host/app mapping for the JianYing connector."),
            ("modules/dsh-jianying-mcp/references/troubleshooting.md",
             "Common connector failures and fixes."),
            ("modules/video-shotcraft/jianying-export/smoke_test.py",
             "Smoke test for the JianYing draft export pipeline."),
        ],
    },
    {
        "slug": "absentmotion",
        "title": "AbsentMotion & Alight Motion XML",
        "entries_heading": "Entries & code",
        "summary": (
            "AbsentMotion (open-source Alight Motion alternative): Alight XML import "
            "compatibility, scene fixtures, editable project formats and deterministic "
            "XML generation. Not auto-tagged in INDEX.json — curated from the module."
        ),
        "start": [
            ("playbook", "playbooks/format-bridges.md",
             "AbsentMotion/Alight as an editable target beside AE, CapCut and FFmpeg."),
            ("upgrade", "upgrades/absentmotion/absproj_builder.py",
             "Deterministic Alight-compatible scene XML generator using the real fixture schema."),
            ("entry", "modules/AbsentMotion/README.md",
             "What AbsentMotion is: features, formats, platforms, project support."),
            ("entry", "modules/AbsentMotion/docs/ALIGHT_COMPATIBILITY.md",
             "Alight import matrix: 210 same / 6 close / 40 approximate / 0 unconverted."),
            ("entry", "modules/AbsentMotion/testdata/alight/move-transform.xml",
             "Minimal real Alight fixture: scene + shape + transform keyframes."),
        ],
        "sections": [
            {
                "title": "Scene XML fixtures (real schema examples)",
                "rows": [
                    ("modules/AbsentMotion/testdata/alight/effects-fixture.xml",
                     "Alight effect import fixture covering effect attributes."),
                    ("modules/AbsentMotion/testdata/alight/import-gaps.txt",
                     "Known import gaps tracked by the compatibility tool."),
                    ("modules/AbsentMotion/testdata/scenes/easing.xml",
                     "Cubic-bezier easing keyframes in scene XML."),
                    ("modules/AbsentMotion/testdata/scenes/text.xml",
                     "Text layer scene fixture."),
                    ("modules/AbsentMotion/testdata/scenes/shapes.xml",
                     "Shape layers, fills and transforms."),
                    ("modules/AbsentMotion/testdata/scenes/media.xml",
                     "Image/video/audio media layer fixture."),
                    ("modules/AbsentMotion/testdata/scenes/styles.xml",
                     "Layer styles, blending and effect properties."),
                ],
            },
            {
                "title": "Compatibility & verification tools",
                "rows": [
                    ("modules/AbsentMotion/tools/alight_compat.py",
                     "Generates the Alight compatibility matrix from app import rules."),
                    ("modules/AbsentMotion/tools/alight_compat.json",
                     "Machine-readable Alight effect compatibility data."),
                    ("modules/AbsentMotion/tools/alight_categories.json",
                     "Category map for Alight effects."),
                    ("modules/AbsentMotion/tools/easing_check.py",
                     "Checks cubic-bezier easing parity between formats."),
                    ("modules/AbsentMotion/tools/export_check.py",
                     "Export verification helper for rendered projects."),
                    ("modules/AbsentMotion/tools/smoke_check.py",
                     "Smoke check harness for AbsentMotion."),
                ],
            },
        ],
        "docs": [
            ("modules/AbsentMotion/docs/TOOLS.md",
             "How AbsentMotion JS/WASM tools work and how to ship one."),
            ("modules/AbsentMotion/docs/BUILD.md",
             "Build instructions for desktop and mobile targets."),
            ("modules/AbsentMotion/docs/RELEASE_PLAN.md",
             "Release process and platform checklist."),
            ("modules/AbsentMotion/shared/README.md",
             "Shared C++/Kotlin engine layer overview."),
            ("modules/AbsentMotion/android/README.md",
             "Android target notes."),
            ("modules/AbsentMotion/ios/SPIKE.md",
             "iOS target spike notes."),
        ],
    },
    {
        "slug": "ffmpeg-audio-qa",
        "title": "FFmpeg, Audio & QA",
        "summary": (
            "Deterministic FFmpeg probe/cut/grade/mix, loudness and stem production, "
            "contact sheets, motion metrics, render checks and delivery review."
        ),
        "start": [
            ("playbook", "playbooks/audio-sfx-and-beat-sync.md",
             "BPM grid, SFX placement, ducking, loudness targets."),
            ("playbook", "playbooks/qa-and-anti-slop.md",
             "The proof packet: contact sheets, metrics, sync, loudness, reject rules."),
            ("upgrade", "upgrades/ffmpeg/looks.sh",
             "Halation, grain, chromatic aberration, whip blur, filmic grade recipes."),
            ("upgrade", "upgrades/qa/contact_sheet.py",
             "Dependency-free 2 fps / 12 fps contact sheets with center crops."),
            ("upgrade", "upgrades/qa/metrics.py",
             "Near-static %, mean diff and jerk on full frame and center crop."),
            ("entry", "modules/ffmpeg-skill/SKILL.md",
             "Probe → plan → render → verify → look contract for local FFmpeg."),
            ("entry", "modules/audio-production-skill/SKILL.md",
             "LUFS, ducking, stems, automix and noise-reduction execution skill."),
            ("entry", "modules/ffmpeg-skill/references/workflow.md",
             "Reference workflow for deterministic FFmpeg edits."),
        ],
        "sections": [
            {
                "title": "FFmpeg & deterministic rendering",
                "picks": [
                    ("ffmpeg-skill", "ffmpeg-skill"),
                    ("ffmpeg-skill", "probing-edge-values"),
                    ("ffmpeg-skill", "verifying-external-behavior"),
                    ("editor-pro-max", "ffmpeg"),
                    ("OpenChatCut", "export"),
                    ("hyperframes-skill", "hyperframes-skill"),
                    ("motion-graphics-skill", "motion-graphics"),
                    ("motion-graphics-skills", "motion-graphics"),
                ],
            },
            {
                "title": "Audio, beat sync & voice",
                "picks": [
                    ("audio-production-skill", "audio-production"),
                    ("OpenChatCut", "music-intelligence"),
                    ("OpenChatCut", "transcription"),
                    ("OpenChatCut", "voice"),
                ],
            },
            {
                "title": "Review & delivery QA",
                "picks": [
                    ("OpenChatCut", "cut-review"),
                    ("OpenChatCut", "verification"),
                    ("ffmpeg-skill", "guarding-destructive-operations"),
                ],
            },
        ],
        "docs": [
            ("modules/ffmpeg-skill/references/flags.md",
             "Encoder/filter flags and verified option values."),
            ("modules/ffmpeg-skill/references/gotchas.md",
             "Known FFmpeg traps and pitfalls."),
            ("modules/ffmpeg-skill/references/timestamps.md",
             "Timestamp and timebase handling rules."),
            ("modules/ffmpeg-skill/references/report.md",
             "Report format for probe/render verification."),
            ("modules/ffmpeg-skill/references/scripts.md",
             "Bundled helper scripts and usage."),
            ("modules/audio-production-skill/docs/architecture.md",
             "Audio production tool architecture."),
            ("modules/audio-production-skill/docs/contract.md",
             "Audio delivery contract and loudness targets."),
            ("modules/audio-production-skill/docs/decisions.md",
             "Design decisions behind the audio pipeline."),
            ("modules/audio-production-skill/docs/ffmpeg-skill.md",
             "How audio production hands off to ffmpeg-skill."),
            ("modules/video-shotcraft/references/music-beat-sync.md",
             "Beat detection and cut alignment workflow."),
            ("modules/video-shotcraft/references/sound-design.md",
             "Sound design and SFX layering guidance."),
            ("modules/video-shotcraft/references/sfx-sourcing.md",
             "Where and how to source SFX."),
            ("modules/video-shotcraft/references/final-review.md",
             "Final review checklist for delivered video."),
            ("modules/video-shotcraft/references/aesthetic-rules.md",
             "Aesthetic rules for product and brand video."),
        ],
    },
]


def render_index(cfg: dict) -> str:
    slug = cfg["slug"]
    lines: list[str] = []
    lines.append(f"# {cfg['title']} — Seuzet sub-index")
    lines.append("")
    lines.append(f"> {cfg['summary']}")
    lines.append(">")
    lines.append(
        "> Generated from [`INDEX.json`](../INDEX.json) by "
        "[`tools/build_subindexes.py`](../tools/build_subindexes.py). "
        "Paths are repo-root-relative; links are adjusted for `indexes/`."
    )
    lines.append("")

    nav = []
    for other in INDEXES:
        if other["slug"] == slug:
            nav.append(f"**{other['title']}**")
        else:
            nav.append(f"[{other['title']}]({other['slug']}.md)")
    nav.append("[Full index](../INDEX.md)")
    lines.append("**Sub-indexes:** " + " · ".join(nav))
    lines.append("")

    seen: set[str] = set()

    lines.append("## Start here")
    lines.append("")
    lines.append("| Load this | Kind | Why |")
    lines.append("|---|---|---|")
    for kind, path, why in cfg.get("start", []):
        require(path)
        seen.add(path)
        lines.append(f"| {link(path)} | {kind} | {clean(why, 110)} |")
    lines.append("")

    sections = []
    for sec in cfg.get("sections", []):
        rows: list[tuple[str, str, str, str]] = []
        if "picks" in sec:
            for module, name in sec["picks"]:
                e = find_entry(module, name)
                path = e["path"]
                require(path)
                if path in seen:
                    continue
                seen.add(path)
                rows.append((link(path), module_of(path), tags_str(e["tags"]), clean(e["description"])))
        for path, why in sec.get("rows", []):
            require(path)
            if path in seen:
                continue
            seen.add(path)
            tags = ENTRY_TAGS.get(path) or DOC_TAGS.get(path)
            rows.append((link(path), module_of(path), tags_str(tags), clean(why)))
        if rows:
            sections.append((sec["title"], rows))

    if sections:
        lines.append(f"## {cfg.get('entries_heading', 'Skills')}")
        lines.append("")
        for title, rows in sections:
            lines.append(f"### {title}")
            lines.append("")
            lines.append("| Path | Module | Tags | Use for |")
            lines.append("|---|---|---|---|")
            for row in rows:
                lines.append("| " + " | ".join(row) + " |")
            lines.append("")

    docs = []
    for path, why in cfg.get("docs", []):
        require(path)
        if path in seen:
            continue
        seen.add(path)
        tags = ENTRY_TAGS.get(path) or DOC_TAGS.get(path)
        docs.append((link(path), module_of(path), tags_str(tags), clean(why)))
    if docs:
        lines.append("## Reference docs")
        lines.append("")
        lines.append("| Path | Module | Tags | Covers |")
        lines.append("|---|---|---|---|")
        for row in docs:
            lines.append("| " + " | ".join(row) + " |")
        lines.append("")

    lines.append("---")
    lines.append("")
    lines.append(
        "Back to [README](../README.md) · [SKILL.md](../SKILL.md) · "
        "[Full index](../INDEX.md) · [INDEX.json](../INDEX.json)"
    )
    lines.append("")
    return "\n".join(lines)


def main() -> int:
    check_only = "--check" in sys.argv[1:]
    OUT_DIR.mkdir(exist_ok=True)
    outputs = {f"{cfg['slug']}.md": render_index(cfg) for cfg in INDEXES}

    expected_files = set(outputs)
    if check_only:
        stale = False
        for name, text in outputs.items():
            path = OUT_DIR / name
            if not path.is_file() or path.read_text(encoding="utf-8") != text:
                print(f"STALE: indexes/{name}")
                stale = True
        existing = {p.name for p in OUT_DIR.glob("*.md")}
        if existing != expected_files:
            print(f"STALE: file set differs: {sorted(existing)} vs {sorted(expected_files)}")
            stale = True
        if stale:
            return 1
        print(f"OK: {len(outputs)} sub-indexes up to date")
        return 0

    for name, text in outputs.items():
        (OUT_DIR / name).write_text(text, encoding="utf-8")
    total_lines = sum(t.count("\n") for t in outputs.values())
    total_bytes = sum(len(t.encode("utf-8")) for t in outputs.values())
    print(f"Wrote {len(outputs)} sub-indexes to indexes/ ({total_lines} lines, {total_bytes} bytes)")
    for name, text in outputs.items():
        print(f"  indexes/{name}: {text.count(chr(10))} lines")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
