# After Effects Automation — Seuzet sub-index

> After Effects ExtendScript automation, expressions, built-in script library, live AE MCP bridges and Lottie/Framer bridges.
>
> Generated from [`INDEX.json`](../INDEX.json) by [`tools/build_subindexes.py`](../tools/build_subindexes.py). Paths are repo-root-relative; links are adjusted for `indexes/`.

**Sub-indexes:** [Motion, Speed & Camera](motion.md) · [Kinetic Typography, Lyrics & Captions](typography.md) · **After Effects Automation** · [CapCut & JianYing](capcut.md) · [AbsentMotion & Alight Motion XML](absentmotion.md) · [FFmpeg, Audio & QA](ffmpeg-audio-qa.md) · [Full index](../INDEX.md)

## Start here

| Load this | Kind | Why |
|---|---|---|
| [`playbooks/format-bridges.md`](../playbooks/format-bridges.md) | playbook | When to stay editable in AE versus bake to MP4, and how to label the bake. |
| [`playbooks/qa-and-anti-slop.md`](../playbooks/qa-and-anti-slop.md) | playbook | Proof packet and rejection rules every AE delivery must pass. |
| [`upgrades/after-effects/seuzet-impact-suite.jsx`](../upgrades/after-effects/seuzet-impact-suite.jsx) | upgrade | ES3-safe rig builder, impact keyframer, shake/split/wiggle expressions. |
| [`modules/adobe-agent-skills/skills/after-effects/SKILL.md`](../modules/adobe-agent-skills/skills/after-effects/SKILL.md) | entry | Primary AE automation entry: ExtendScript runner, batch, templates. |
| [`modules/adobe-agent-skills/skills/after-effects/rules/expressions.md`](../modules/adobe-agent-skills/skills/after-effects/rules/expressions.md) | entry | Expression vs ExtendScript rules, wiggle/loopOut patterns. |
| [`modules/Dakkshin__after-effects-mcp/README.md`](../modules/Dakkshin__after-effects-mcp/README.md) | entry | Live After Effects MCP bridge setup and tool surface. |

## Skills

### AE skills & bridges

| Path | Module | Tags | Use for |
|---|---|---|---|
| [`modules/ishu86__after-effects-mcp/SKILL/SKILL.md`](../modules/ishu86__after-effects-mcp/SKILL/SKILL.md) | ishu86__after-effects-mcp | `ae-automation` `rendering` `agent-ops` | Drive Adobe After Effects through the ae-mcp tools. Use when the user wants to create, edit, animate… |
| [`modules/motion-design-skills/skills/after-effects/SKILL.md`](../modules/motion-design-skills/skills/after-effects/SKILL.md) | motion-design-skills | `ae-automation` `ffmpeg` `rendering` | This skill should be used when the user asks anything about Adobe After Effects — to "write an After… |
| [`modules/OpenMontage/.agents/skills/lottie-bodymovin/SKILL.md`](../modules/OpenMontage/.agents/skills/lottie-bodymovin/SKILL.md) | OpenMontage | `speed-graphs` `ae-automation` `web-ui-motion` | Use when implementing Disney's 12 animation principles with Lottie animations exported from After… |
| [`modules/OpenMontage/.agents/skills/framer-motion/SKILL.md`](../modules/OpenMontage/.agents/skills/framer-motion/SKILL.md) | OpenMontage | `speed-graphs` `ae-automation` `transitions` | Use when implementing Disney's 12 animation principles with Framer Motion in React applications |
| [`modules/OpenMontage/.agents/skills/remotion-to-hyperframes/SKILL.md`](../modules/OpenMontage/.agents/skills/remotion-to-hyperframes/SKILL.md) | OpenMontage | `rendering` `web-ui-motion` `ae-automation` | Port an existing Remotion (React) composition to HyperFrames HTML. Use ONLY when the user explicitly… |

### ExtendScript rule files (adobe-agent-skills)

| Path | Module | Tags | Use for |
|---|---|---|---|
| [`modules/adobe-agent-skills/skills/after-effects/rules/extendscript-fundamentals.md`](../modules/adobe-agent-skills/skills/after-effects/rules/extendscript-fundamentals.md) | adobe-agent-skills | — | ES3 syntax, file access and runtime fundamentals. |
| [`modules/adobe-agent-skills/skills/after-effects/rules/keyframes-animation.md`](../modules/adobe-agent-skills/skills/after-effects/rules/keyframes-animation.md) | adobe-agent-skills | — | Keyframe, easing and animation scripting rules. |
| [`modules/adobe-agent-skills/skills/after-effects/rules/layer-manipulation.md`](../modules/adobe-agent-skills/skills/after-effects/rules/layer-manipulation.md) | adobe-agent-skills | — | Layer creation, selection, transforms and timing. |
| [`modules/adobe-agent-skills/skills/after-effects/rules/composition-management.md`](../modules/adobe-agent-skills/skills/after-effects/rules/composition-management.md) | adobe-agent-skills | — | Comp creation, settings and project structure. |
| [`modules/adobe-agent-skills/skills/after-effects/rules/effects.md`](../modules/adobe-agent-skills/skills/after-effects/rules/effects.md) | adobe-agent-skills | — | Applying and animating effect properties. |
| [`modules/adobe-agent-skills/skills/after-effects/rules/batch-operations.md`](../modules/adobe-agent-skills/skills/after-effects/rules/batch-operations.md) | adobe-agent-skills | — | Batch execution over comps, layers and projects. |
| [`modules/adobe-agent-skills/skills/after-effects/rules/rendering.md`](../modules/adobe-agent-skills/skills/after-effects/rules/rendering.md) | adobe-agent-skills | — | Render queue, output modules and export. |
| [`modules/adobe-agent-skills/skills/after-effects/rules/assets-footage.md`](../modules/adobe-agent-skills/skills/after-effects/rules/assets-footage.md) | adobe-agent-skills | — | Footage import, relinking and asset dependencies. |

### Handy built-in scripts (adobe-agent-skills)

| Path | Module | Tags | Use for |
|---|---|---|---|
| [`modules/adobe-agent-skills/skills/after-effects/scripts/easing-presets.jsx`](../modules/adobe-agent-skills/skills/after-effects/scripts/easing-presets.jsx) | adobe-agent-skills | — | Apply reusable easing presets to selected keyframes. |
| [`modules/adobe-agent-skills/skills/after-effects/scripts/layer-stagger.jsx`](../modules/adobe-agent-skills/skills/after-effects/scripts/layer-stagger.jsx) | adobe-agent-skills | — | Stagger layer in/out timing across a selection. |
| [`modules/adobe-agent-skills/skills/after-effects/scripts/contact-sheet.jsx`](../modules/adobe-agent-skills/skills/after-effects/scripts/contact-sheet.jsx) | adobe-agent-skills | — | Build an in-AE contact sheet for frame QA. |
| [`modules/adobe-agent-skills/skills/after-effects/scripts/preflight.jsx`](../modules/adobe-agent-skills/skills/after-effects/scripts/preflight.jsx) | adobe-agent-skills | — | Preflight checks before render or handoff. |

## Reference docs

| Path | Module | Tags | Covers |
|---|---|---|---|
| [`modules/adobe-agent-skills/docs/script-descriptions.md`](../modules/adobe-agent-skills/docs/script-descriptions.md) | adobe-agent-skills | `ae-automation` `storyboard` `agent-ops` | Catalog of every bundled ExtendScript tool and what it does. |
| [`modules/adobe-agent-skills/docs/benchmark.md`](../modules/adobe-agent-skills/docs/benchmark.md) | adobe-agent-skills | `ae-automation` `agent-ops` | Benchmark results for the AE automation suite. |
| [`modules/adobe-agent-skills/skills/after-effects/references/ae-api-versions.md`](../modules/adobe-agent-skills/skills/after-effects/references/ae-api-versions.md) | adobe-agent-skills | — | After Effects scripting API availability by version. |
| [`modules/ishu86__after-effects-mcp/SKILL/examples.md`](../modules/ishu86__after-effects-mcp/SKILL/examples.md) | ishu86__after-effects-mcp | — | Worked ae-mcp examples for live AE editing. |
| [`modules/bang-motion/references/ae-bridge-higgsfield.md`](../modules/bang-motion/references/ae-bridge-higgsfield.md) | bang-motion | `ae-automation` | bang-motion → After Effects bridge notes. |

---

Back to [README](../README.md) · [SKILL.md](../SKILL.md) · [Full index](../INDEX.md) · [INDEX.json](../INDEX.json)
