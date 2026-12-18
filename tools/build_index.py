#!/usr/bin/env python3
"""Build INDEX.md + INDEX.json for Seuzet from the preserved modules.

Reads every SKILL.md (and key reference docs) under seuzet/modules/, extracts
YAML frontmatter, tags each entry against the capability taxonomy, and writes a
capability-first routing index. Deterministic: same tree in -> same index out.

Usage:  python3 tools/build_index.py [--modules modules] [--out .]
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys

# ---------------------------------------------------------------- taxonomy ---
# (tag, human title, keyword regexes). Order matters only for tie-breaking;
# earlier tags win ties.
CAPABILITIES = [
    ("kinetic-typography", "Kinetic Typography & Type Animation", [
        r"kinetic typ", r"typograph", r"\btype\b", r"text animation", r"animated text",
        r"headline", r"word[- ]by[- ]word", r"letter", r"font pairing", r"title card",
        r"text reveal", r"typewriter", r"kinetic text", r"typographic",
    ]),
    ("lyric-sync", "Lyric Videos, Karaoke & Beat-Synced Text", [
        r"lyric", r"karaoke", r"lrc\b", r"subtitle timing", r"syllable", r"word timing",
        r"lyrics video", r"歌词", r"卡点", r"beat[- ]sync", r"beat sync",
    ]),
    ("camera-3d", "3D Camera, Parallax & Spatial Choreography", [
        r"\bcamera", r"parallax", r"dolly", r"orbit", r"perspective", r"3d camera",
        r"depth of field", r"virtual camera", r"crane", r"tilt", r"pan\b", r"spatial",
    ]),
    ("speed-graphs", "Speed Graphs, Velocity Ramps & Easing", [
        r"speed ramp", r"velocity", r"easing", r"cubic[- ]bezier", r"bezier",
        r"keyframe", r"interpolat", r"timing curve", r"ease", r"acceleration",
        r"animation principle", r"overshoot", r"spring",
    ]),
    ("impacts-shakes", "Impacts, Shakes, Glitch & Flash FX", [
        r"\bshake", r"impact", r"glitch", r"chromatic aberration", r"rgb split",
        r"\bflash", r"hit\b", r"camera shake", r"datamosh", r"stutter", r"punch",
    ]),
    ("transitions", "Transitions, Match Cuts & Morphs", [
        r"transition", r"match cut", r"whip", r"morph", r"wipe", r"seamless",
        r"invisible cut", r"page peel", r"iris",
    ]),
    ("color-grading", "Color, LUTs, Halation & Film Emulation", [
        r"color grad", r"colour grad", r"\blut\b", r"halation", r"bloom", r"glow",
        r"vignette", r"film grain", r"grain", r"color balance", r"grade\b",
        r"film emulation", r"teal", r"色调", r"调色",
    ]),
    ("shaders-vfx", "Shaders, Particles & Procedural VFX", [
        r"shader", r"glsl", r"webgl", r"three\.?js", r"particle", r"fluid",
        r"procedural", r"fractal", r"noise", r"displacement", r"sdf", r"raymarch",
        r"canvas 2d", r"blend mode",
    ]),
    ("ae-automation", "After Effects Automation, Scripts & Expressions", [
        r"after effects", r"extendscript", r"\bjsx\b", r"expression", r"aerender",
        r"\bmogrt", r"premiere", r"\bae\b", r"adobe",
    ]),
    ("capcut-jianying", "CapCut Desktop & JianYing Pro Drafts", [
        r"capcut", r"jianying", r"剪映", r"draft_content", r"capcut draft",
        r"smart cut", r"口播",
    ]),
    ("alight-absentmotion", "Alight Motion / AbsentMotion XML & Projects", [
        r"alight", r"absentmotion", r"\.absproj", r"\.amproj", r"alight xml",
        r"project xml",
    ]),
    ("captions-whisper", "Transcription, Captions & Whisper", [
        r"whisper", r"transcri", r"subtitle", r"\bsrt\b", r"\bvtt\b", r"\basr\b",
        r"speech[- ]to[- ]text", r"forced align", r"caption", r"字幕",
    ]),
    ("audio", "Audio, SFX, Mixing & Loudness", [
        r"\baudio", r"\bsound", r"\bsfx\b", r"loudness", r"\blufs\b", r"\bmix",
        r"\bduck", r"\beq\b", r"foley", r"\bmusic", r"\bbpm\b", r"\bdsp\b",
        r"\briser", r"whoosh", r"bass drop", r" soundtrack", r"音效",
    ]),
    ("ffmpeg", "FFmpeg, Encoding & Deterministic Processing", [
        r"ffmpeg", r"ffprobe", r"transcod", r"codec", r"\bh\.?264", r"hevc",
        r"prores", r"mux", r"loudnorm", r"frame accurate",
    ]),
    ("rendering", "Render Engines & Code-Rendered Video", [
        r"remotion", r"hyperframes", r"\brender", r"composition", r"\bmp4\b",
        r"frame[- ]by[- ]frame", r"headless chrome", r"puppeteer", r"playwright",
        r"video generation", r"generate video",
    ]),
    ("qa-review", "Visual QA, Review & Delivery Checks", [
        r"\bqa\b", r"review", r"verify", r"verification", r"contact sheet",
        r"quality", r"audit", r"preflight", r"lint", r"\bcheck", r"acceptance",
    ]),
    ("storyboard", "Storyboards, Scripts & Shot Planning", [
        r"storyboard", r"shot list", r"shot recipe", r"\bscript", r"narrative",
        r"story\b", r"concept", r"\bbrief", r"screenplay", r"treatment",
    ]),
    ("social-formats", "Social Formats: Shorts, Reels, TikTok, YouTube", [
        r"tiktok", r"reels?\b", r"shorts\b", r"youtube", r"vertical", r"9:16",
        r"1080x1920", r"instagram", r"douyin", r"小红书", r"social",
    ]),
    ("asset-pipeline", "Assets, Generative Media, Avatars & TTS", [
        r"image gen", r"video gen", r"avatar", r"lip[- ]?sync", r"\btts\b",
        r"text[- ]to[- ]speech", r"voice", r"3d asset", r"stock", r"comfyui",
        r"\bflux\b", r"midjourney", r"elevenlabs",
    ]),
    ("data-viz", "Charts, Maps, Infographics & Manim", [
        r"chart", r"\bgraph", r"infographic", r"\bmap", r"\bd3\b", r"manim",
        r"diagram", r"visuali[sz]", r"data viz", r"mermaid",
    ]),
    ("web-ui-motion", "Web/UI Motion: GSAP, Framer, Lottie, Scroll", [
        r"gsap", r"framer", r"lottie", r"scroll", r"micro[- ]?interaction",
        r"\bui\b", r"react", r"landing page", r"web animation", r"css animation",
    ]),
    ("agent-ops", "Agent Ops, MCP Servers & Workflow Plumbing", [
        r"\bmcp\b", r"\bagent", r"workflow", r"plugin", r"\bcli\b", r"skill creator",
        r"prompt", r"orchestrat", r"automation", r"toolkit",
    ]),
]
CAP_BY_TAG = {t: (title, pats) for t, title, pats in CAPABILITIES}
COMPILED = [(t, title, [re.compile(p, re.I) for p in pats]) for t, title, pats in CAPABILITIES]

MODULE_LABEL = {
    "Gainmotion": "Gainmotion",
    "remotion-dev__skills": "Remotion official skills",
    "motion-graphics-skills": "Mort1d motion graphics",
    "bang-motion": "bang-motion",
    "motion-skills": "iart-ai motion skills",
    "motion-design-skills": "iart-ai motion design",
    "vibe-motion__skills": "vibe-motion",
    "openmotion": "OpenMotion",
    "AGI-Super-Team": "AGI Super Team",
    "frontend-design-pro": "Frontend Design Pro",
    "video-shotcraft": "video-shotcraft",
    "editor-pro-max": "editor-pro-max",
    "OpenMontage": "OpenMontage",
    "OpenChatCut": "OpenChatCut",
    "adobe-agent-skills": "adobe-agent-skills",
    "Dakkshin__after-effects-mcp": "Dakkshin AE MCP",
    "ishu86__after-effects-mcp": "ishu86 AE MCP",
    "capcut-mcp": "capcut-mcp",
    "dsh-jianying-mcp": "dsh-jianying-mcp",
    "capcut-ai-editor": "capcut-ai-editor",
    "AbsentMotion": "AbsentMotion",
    "ffmpeg-skill": "ffmpeg-skill",
    "motion-graphics-skill": "kajisho5 motion graphics",
    "hyperframes-skill": "hyperframes-skill",
    "audio-production-skill": "audio-production-skill",
    "awesome-claude-video-skills": "Awesome video skills index",
}


def parse_frontmatter(text: str):
    if not text.startswith("---"):
        return {}
    end = text.find("\n---", 3)
    if end == -1:
        return {}
    fm = text[3:end]
    out = {}
    key = None
    for line in fm.splitlines():
        m = re.match(r"^([A-Za-z0-9_-]+):\s*(.*)$", line)
        if m:
            key = m.group(1)
            out[key] = m.group(2).strip()
        elif key and line.startswith((" ", "\t")):
            out[key] = (out[key] + " " + line.strip()).strip()
    for k in ("description", "name", "version", "license"):
        if k in out:
            out[k] = out[k].strip().strip('"').strip("'").strip(">").strip("|").strip()
    return out


def clean_desc(d: str, limit: int = 210) -> str:
    d = re.sub(r"\s+", " ", d).strip()
    d = d.replace("|", "/")
    if len(d) > limit:
        cut = d[:limit]
        cut = cut[: cut.rfind(" ")] if " " in cut else cut
        return cut + " ..."
    return d


def score_tags(text: str):
    hits = []
    for tag, title, pats in COMPILED:
        s = 0
        for p in pats:
            s += len(p.findall(text))
        if s:
            hits.append((s, tag))
    hits.sort(key=lambda x: (-x[0], [t for t, _, _ in CAPABILITIES].index(x[1])))
    return [t for _, t in hits[:3]]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--modules", default="modules")
    ap.add_argument("--out", default=".")
    args = ap.parse_args()

    entries = []
    doc_entries = []
    for root, dirs, files in os.walk(args.modules):
        dirs.sort()
        rel_root = os.path.relpath(root, ".")
        module = rel_root.split(os.sep)[1] if os.sep in rel_root else ""
        if "SKILL.md" in files:
            p = os.path.join(rel_root, "SKILL.md")
            try:
                text = open(p, encoding="utf-8", errors="ignore").read(6000)
            except OSError:
                continue
            fm = parse_frontmatter(text)
            name = fm.get("name") or os.path.basename(root)
            desc = fm.get("description", "")
            body = text[:2500]
            tags = score_tags(f"{name} {desc} {rel_root} {body}")
            entries.append({
                "path": p.replace(os.sep, "/"),
                "name": name.strip(),
                "description": clean_desc(desc) if desc else clean_desc(_first_para(text)),
                "module": module,
                "module_label": MODULE_LABEL.get(module, module),
                "tags": tags or ["agent-ops"],
            })
        # reference docs worth indexing (rules/, references/, playbooks of sources)
        if os.path.basename(root) in {"references", "rules", "docs"} and rel_root.count(os.sep) <= 3:
            for f in sorted(files):
                if f.endswith(".md") and f.lower() not in {"readme.md", "changelog.md", "license.md"}:
                    p = os.path.join(rel_root, f)
                    doc_entries.append({
                        "path": p.replace(os.sep, "/"),
                        "module": module,
                        "module_label": MODULE_LABEL.get(module, module),
                        "tags": score_tags(f + " " + rel_root) or ["agent-ops"],
                    })

    entries.sort(key=lambda e: (e["module"], e["path"]))
    groups = {t: [] for t, _, _ in CAPABILITIES}
    for e in entries:
        groups[e["tags"][0]].append(e)

    total_files = sum(len(fs) for _, _, fs in os.walk(args.modules))
    # count real files (including symlinks to files)
    real_files = 0
    for root, dirs, files in os.walk(args.modules):
        for f in files:
            real_files += 1

    out_md = os.path.join(args.out, "INDEX.md")
    with open(out_md, "w", encoding="utf-8") as fh:
        w = fh.write
        w("# Seuzet — Master Capability Index\n\n")
        w("> Generated by `tools/build_index.py` from every preserved source. "
          "Paths are relative to the `seuzet/` root. Re-run the script after adding modules; "
          "it is deterministic and never edits module contents.\n\n")
        w(f"**{len(MODULE_LABEL)} repositories merged · {real_files:,} files preserved · "
          f"{len(entries):,} indexed skills · {len(doc_entries):,} indexed reference docs**\n\n")
        w("How to use: find the capability, open the exact file, load it. "
          "`INDEX.json` is the machine-readable twin (same entries, same paths).\n\n")

        w("## 0. Start here (curated router)\n\n")
        w("| Capability | Load exactly this | Why |\n|---|---|---|\n")
        curated = [
            ("Master workflow & routing", "`SKILL.md`", "Mandatory pipeline, engine router, anti-slop gates"),
            ("Cross-agent entrypoints", "`AGENTS.md` · `CLAUDE.md` · `GEMINI.md`", "OpenCode/Codex/Claude/Gemini/Antigravity"),
            ("Motion physics & speed graphs", "`playbooks/molob-flow-and-graphs.md`", "Overlap %, cubic-bezier table, velocity ramps"),
            ("Kinetic typography & lyric choreography", "`playbooks/kinetic-typography.md`", "Word/syllable sync, slams, masks, tracking"),
            ("Camera, VFX, color & compositing", "`playbooks/camera-vfx-and-compositing.md`", "3D camera rigs, shake decks, halation, LUTs"),
            ("Audio, SFX & beat sync", "`playbooks/audio-sfx-and-beat-sync.md`", "Density arcs, ducking, LUFS, transient hits"),
            ("Engine/format bridges", "`playbooks/format-bridges.md`", "Remotion ↔ AE ↔ CapCut ↔ AbsentMotion ↔ FFmpeg"),
            ("QA & anti-slop", "`playbooks/qa-and-anti-slop.md`", "Probe, contact sheets, metrics, rejection rules"),
            ("Upgraded layers (non-destructive)", "`upgrades/README.md`", "Enhanced easing, rigs, impact kits, QA tools"),
            ("Gainmotion motion physics", "`modules/Gainmotion/shared/reference-skills/kinetic-mograph-master/SKILL.md`", "Additive keyframe overlapping, Ping-Pong null rigs"),
            ("Gainmotion easing presets", "`modules/Gainmotion/shared/reference-skills/kinetic-mograph-master/references/keyframe-overlapping-physics.md`", "amTail/amMid/amSym/amWhip curves"),
            ("Remotion engine", "`modules/remotion-dev__skills/skills/remotion-best-practices/SKILL.md`", "Official Remotion skill router + render rules"),
            ("Remotion captions", "`modules/remotion-dev__skills/skills/remotion-captions/SKILL.md`", "Caption/subtitle rendering in code"),
            ("Shot recipe library (150+ recipes)", "`modules/video-shotcraft/SKILL.md`", "Shot cards, Ink Press template, pipeline"),
            ("Beat-sync montage method", "`modules/OpenChatCut/src/agent/skills/beat-sync-montage/SKILL.md`", "Density arcs, anchors, breathing room"),
            ("Music analysis & cut planning", "`modules/OpenChatCut/src/agent/skills/music-intelligence/SKILL.md`", "BPM/sections, plan-before-apply contract"),
            ("Lyric↔clip alignment engine", "`modules/AGI-Super-Team/skills/lyrics-video-sync/SKILL.md`", "LRC/SRT/JSON timeline, Whisper extraction"),
            ("Canvas/variable type systems", "`modules/frontend-design-pro/catalog/canvas-typography/SKILL.md`", "Particles, scramble, text-on-path, DPR rules"),
            ("After Effects automation", "`modules/adobe-agent-skills/skills/after-effects/SKILL.md`", "ExtendScript runner, batch, templates"),
            ("AE expressions reference", "`modules/adobe-agent-skills/skills/after-effects/rules/expressions.md`", "Expression vs ExtendScript, wiggle/loopOut"),
            ("CapCut Desktop control", "`modules/capcut-mcp/skills/capcut/SKILL.md`", "Timeline, keyframes, speed, viral captions"),
            ("JianYing Pro control", "`modules/dsh-jianying-mcp/SKILL.md`", "Official MCP gate, read-only-first rules"),
            ("AbsentMotion / Alight XML", "`modules/AbsentMotion/docs/ALIGHT_COMPATIBILITY.md`", "251-effect import matrix, blend modes"),
            ("Deterministic FFmpeg", "`modules/ffmpeg-skill/SKILL.md`", "Probe→plan→render→verify→look contract"),
            ("Audio production ops", "`modules/audio-production-skill/SKILL.md`", "LUFS, ducking, stems, automix, noise reduction"),
            ("HTML→video renderer", "`modules/hyperframes-skill/SKILL.md`", "Scene JSON, headless Chrome, alpha codecs"),
            ("Product promo pipeline", "`modules/video-shotcraft/references/pipeline.md`", "Capture → storyboard → Remotion → QA"),
            ("JianYing draft export (shotcraft)", "`modules/video-shotcraft/references/jianying-export.md`", "Draft generation from a finished cut"),
            ("OpenMontage 93-skill studio", "`modules/OpenMontage/.agents/skills/create-video/SKILL.md`", "Full-stack studio: models, TTS, 3D, render"),
            ("OpenMotion app", "`modules/openmotion/AGENTS.md`", "WebGL/React motion editor codebase"),
            ("AE MCP servers", "`modules/Dakkshin__after-effects-mcp/README.md`", "Live AE bridge via MCP"),
            ("Smart talking-head cut", "`modules/capcut-ai-editor/README.md`", "Subtitle-driven silence/retake removal"),
            ("Cross-reference discovery", "`modules/awesome-claude-video-skills/README.md`", "708 security-graded video repos"),
            ("Upgrade: motion core (code)", "`upgrades/motion-core/easing.ts`", "Ship-ready curves + additive camera rig"),
            ("Upgrade: impact deck", "`upgrades/motion-core/impact-kit.tsx`", "Hit, shake, RGB split, flash, recovery"),
            ("Upgrade: FFmpeg look pack", "`upgrades/ffmpeg/looks.sh`", "Halation, grain, CA, whip blur, grade"),
            ("Upgrade: QA harness", "`upgrades/qa/contact_sheet.py`", "2/6 fps sheets + near-static/jerk metrics"),
            ("Upgrade: AE expression pack", "`upgrades/after-effects/seuzet-impact-suite.jsx`", "Drop-in expressions & rig builder"),
            ("Upgrade: AbsentMotion builder", "`upgrades/absentmotion/absproj_builder.py`", "Deterministic XML/.absproj skeleton"),
            ("Upgrade: CapCut draft kit", "`upgrades/capcut/draft_keyframes.md`", "Keyframe/speed-curve draft recipes"),
        ]
        for cap, path, why in curated:
            w(f"| {cap} | {path} | {why} |\n")
        w("\n")

        w("## 1. Capability map (auto-tagged from all sources)\n\n")
        w("| # | Capability | Skills | Reference docs |\n|---|---|---|---|\n")
        for i, (tag, title, _) in enumerate(CAPABILITIES, 1):
            doc_count = sum(1 for d in doc_entries if d["tags"][0] == tag)
            w(f"| {i} | [{title}](#{i}-{re.sub(r'[^a-z0-9]+', '-', title.lower()).strip('-')}) | "
              f"{len(groups[tag])} | {doc_count} |\n")
        w("\n")

        for i, (tag, title, _) in enumerate(CAPABILITIES, 1):
            items = groups[tag]
            if not items:
                continue
            w(f"## {i}. {title}\n\n")
            w(f"`{len(items)}` indexed skills. Search this file for `[{tag}]` to filter.\n\n")
            for e in items:
                tags = " ".join(f"`[{t}]`" for t in e["tags"][1:])
                desc = e["description"] or "(no description in source frontmatter)"
                w(f"- `{e['path']}` — {desc}  \n  <sub>{e['module_label']} · `{e['name']}` {tags}</sub>\n")
            w("\n")

        w("## 23. Reference docs by module (rules, references, docs)\n\n")
        by_mod = {}
        for d in doc_entries:
            by_mod.setdefault(d["module_label"], []).append(d)
        for mod in sorted(by_mod):
            w(f"### {mod}\n\n")
            for d in sorted(by_mod[mod], key=lambda x: x["path"]):
                w(f"- `{d['path']}`\n")
            w("\n")

        w("## 24. Module inventory\n\n")
        w("| Module dir | Source repo | Skills indexed |\n|---|---|---|\n")
        counts = {}
        for e in entries:
            counts[e["module"]] = counts.get(e["module"], 0) + 1
        for mod in sorted(MODULE_LABEL):
            w(f"| `modules/{mod}/` | {MODULE_LABEL[mod]} | {counts.get(mod, 0)} |\n")
        w("\n")
        w("---\n\n")
        w("Every module directory is a verbatim copy of its upstream default branch "
          "(VCS metadata excluded; commit SHAs and file-level verification live in "
          "`MERGE_MANIFEST.md`). Upgrades live only in `upgrades/` and `playbooks/`; "
          "no source file was edited, pruned or removed.\n")

    with open(os.path.join(args.out, "INDEX.json"), "w", encoding="utf-8") as fh:
        json.dump({
            "generated_by": "tools/build_index.py",
            "modules": len(MODULE_LABEL),
            "files_preserved": real_files,
            "skills_indexed": len(entries),
            "reference_docs_indexed": len(doc_entries),
            "capabilities": [{"tag": t, "title": title, "count": len(groups[t])}
                             for t, title, _ in CAPABILITIES],
            "entries": entries,
            "reference_docs": doc_entries,
        }, fh, indent=1, ensure_ascii=False)

    print(f"INDEX.md: {len(entries)} skills, {len(doc_entries)} docs, {real_files} files")


def _first_para(text: str) -> str:
    body = text
    if body.startswith("---"):
        end = body.find("\n---", 3)
        if end != -1:
            body = body[end + 4:]
    for block in re.split(r"\n\s*\n", body):
        b = block.strip()
        if b and not b.startswith(("#", "<!--", "|", "```")):
            return b
    return ""


if __name__ == "__main__":
    sys.exit(main())
