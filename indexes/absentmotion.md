# AbsentMotion & Alight Motion XML — Seuzet sub-index

> AbsentMotion (open-source Alight Motion alternative): Alight XML import compatibility, scene fixtures, editable project formats and deterministic XML generation. Not auto-tagged in INDEX.json — curated from the module.
>
> Generated from [`INDEX.json`](../INDEX.json) by [`tools/build_subindexes.py`](../tools/build_subindexes.py). Paths are repo-root-relative; links are adjusted for `indexes/`.

**Sub-indexes:** [Motion, Speed & Camera](motion.md) · [Kinetic Typography, Lyrics & Captions](typography.md) · [After Effects Automation](after-effects.md) · [CapCut & JianYing](capcut.md) · **AbsentMotion & Alight Motion XML** · [FFmpeg, Audio & QA](ffmpeg-audio-qa.md) · [Full index](../INDEX.md)

## Start here

| Load this | Kind | Why |
|---|---|---|
| [`playbooks/format-bridges.md`](../playbooks/format-bridges.md) | playbook | AbsentMotion/Alight as an editable target beside AE, CapCut and FFmpeg. |
| [`upgrades/absentmotion/absproj_builder.py`](../upgrades/absentmotion/absproj_builder.py) | upgrade | Deterministic Alight-compatible scene XML generator using the real fixture schema. |
| [`modules/AbsentMotion/README.md`](../modules/AbsentMotion/README.md) | entry | What AbsentMotion is: features, formats, platforms, project support. |
| [`modules/AbsentMotion/docs/ALIGHT_COMPATIBILITY.md`](../modules/AbsentMotion/docs/ALIGHT_COMPATIBILITY.md) | entry | Alight import matrix: 210 same / 6 close / 40 approximate / 0 unconverted. |
| [`modules/AbsentMotion/testdata/alight/move-transform.xml`](../modules/AbsentMotion/testdata/alight/move-transform.xml) | entry | Minimal real Alight fixture: scene + shape + transform keyframes. |

## Entries & code

### Scene XML fixtures (real schema examples)

| Path | Module | Tags | Use for |
|---|---|---|---|
| [`modules/AbsentMotion/testdata/alight/effects-fixture.xml`](../modules/AbsentMotion/testdata/alight/effects-fixture.xml) | AbsentMotion | — | Alight effect import fixture covering effect attributes. |
| [`modules/AbsentMotion/testdata/alight/import-gaps.txt`](../modules/AbsentMotion/testdata/alight/import-gaps.txt) | AbsentMotion | — | Known import gaps tracked by the compatibility tool. |
| [`modules/AbsentMotion/testdata/scenes/easing.xml`](../modules/AbsentMotion/testdata/scenes/easing.xml) | AbsentMotion | — | Cubic-bezier easing keyframes in scene XML. |
| [`modules/AbsentMotion/testdata/scenes/text.xml`](../modules/AbsentMotion/testdata/scenes/text.xml) | AbsentMotion | — | Text layer scene fixture. |
| [`modules/AbsentMotion/testdata/scenes/shapes.xml`](../modules/AbsentMotion/testdata/scenes/shapes.xml) | AbsentMotion | — | Shape layers, fills and transforms. |
| [`modules/AbsentMotion/testdata/scenes/media.xml`](../modules/AbsentMotion/testdata/scenes/media.xml) | AbsentMotion | — | Image/video/audio media layer fixture. |
| [`modules/AbsentMotion/testdata/scenes/styles.xml`](../modules/AbsentMotion/testdata/scenes/styles.xml) | AbsentMotion | — | Layer styles, blending and effect properties. |

### Compatibility & verification tools

| Path | Module | Tags | Use for |
|---|---|---|---|
| [`modules/AbsentMotion/tools/alight_compat.py`](../modules/AbsentMotion/tools/alight_compat.py) | AbsentMotion | — | Generates the Alight compatibility matrix from app import rules. |
| [`modules/AbsentMotion/tools/alight_compat.json`](../modules/AbsentMotion/tools/alight_compat.json) | AbsentMotion | — | Machine-readable Alight effect compatibility data. |
| [`modules/AbsentMotion/tools/alight_categories.json`](../modules/AbsentMotion/tools/alight_categories.json) | AbsentMotion | — | Category map for Alight effects. |
| [`modules/AbsentMotion/tools/easing_check.py`](../modules/AbsentMotion/tools/easing_check.py) | AbsentMotion | — | Checks cubic-bezier easing parity between formats. |
| [`modules/AbsentMotion/tools/export_check.py`](../modules/AbsentMotion/tools/export_check.py) | AbsentMotion | — | Export verification helper for rendered projects. |
| [`modules/AbsentMotion/tools/smoke_check.py`](../modules/AbsentMotion/tools/smoke_check.py) | AbsentMotion | — | Smoke check harness for AbsentMotion. |

## Reference docs

| Path | Module | Tags | Covers |
|---|---|---|---|
| [`modules/AbsentMotion/docs/TOOLS.md`](../modules/AbsentMotion/docs/TOOLS.md) | AbsentMotion | `alight-absentmotion` | How AbsentMotion JS/WASM tools work and how to ship one. |
| [`modules/AbsentMotion/docs/BUILD.md`](../modules/AbsentMotion/docs/BUILD.md) | AbsentMotion | `alight-absentmotion` | Build instructions for desktop and mobile targets. |
| [`modules/AbsentMotion/docs/RELEASE_PLAN.md`](../modules/AbsentMotion/docs/RELEASE_PLAN.md) | AbsentMotion | `speed-graphs` `alight-absentmotion` | Release process and platform checklist. |
| [`modules/AbsentMotion/shared/README.md`](../modules/AbsentMotion/shared/README.md) | AbsentMotion | — | Shared C++/Kotlin engine layer overview. |
| [`modules/AbsentMotion/android/README.md`](../modules/AbsentMotion/android/README.md) | AbsentMotion | — | Android target notes. |
| [`modules/AbsentMotion/ios/SPIKE.md`](../modules/AbsentMotion/ios/SPIKE.md) | AbsentMotion | — | iOS target spike notes. |

---

Back to [README](../README.md) · [SKILL.md](../SKILL.md) · [Full index](../INDEX.md) · [INDEX.json](../INDEX.json)
