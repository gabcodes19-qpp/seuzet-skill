# Motion, Speed & Camera — Seuzet sub-index

> Velocity edits, speed graphs, easing physics, 3D camera choreography, transitions, impacts, color and procedural VFX.
>
> Generated from [`INDEX.json`](../INDEX.json) by [`tools/build_subindexes.py`](../tools/build_subindexes.py). Paths are repo-root-relative; links are adjusted for `indexes/`.

**Sub-indexes:** **Motion, Speed & Camera** · [Kinetic Typography, Lyrics & Captions](typography.md) · [After Effects Automation](after-effects.md) · [CapCut & JianYing](capcut.md) · [AbsentMotion & Alight Motion XML](absentmotion.md) · [FFmpeg, Audio & QA](ffmpeg-audio-qa.md) · [Full index](../INDEX.md)

## Start here

| Load this | Kind | Why |
|---|---|---|
| [`playbooks/molob-flow-and-graphs.md`](../playbooks/molob-flow-and-graphs.md) | playbook | Overlap physics, cubic-bezier curve table, velocity ramps, impact envelopes. |
| [`playbooks/camera-vfx-and-compositing.md`](../playbooks/camera-vfx-and-compositing.md) | playbook | 3D camera rigs, shake decks, parallax, halation, LUTs and VFX order. |
| [`playbooks/format-bridges.md`](../playbooks/format-bridges.md) | playbook | Remotion ↔ AE ↔ CapCut ↔ AbsentMotion ↔ FFmpeg bake boundaries. |
| [`upgrades/motion-core/easing.ts`](../upgrades/motion-core/easing.ts) | upgrade | Executable curve table, ping-pong schedules, non-drifting beat grid. |
| [`upgrades/motion-core/camera.ts`](../upgrades/motion-core/camera.ts) | upgrade | Pose algebra, handheld drift, shake decks, dolly zoom, orbit, camera-space type. |
| [`upgrades/motion-core/impact-kit.tsx`](../upgrades/motion-core/impact-kit.tsx) | upgrade | Flash, shake, RGB split, scale punch, whip blur with anticipation and recovery. |
| [`modules/Gainmotion/shared/reference-skills/kinetic-mograph-master/SKILL.md`](../modules/Gainmotion/shared/reference-skills/kinetic-mograph-master/SKILL.md) | entry | Gainmotion physics master: additive keyframe overlap and curve taxonomy. |
| [`modules/Gainmotion/skills/gainmotion/SKILL.md`](../modules/Gainmotion/skills/gainmotion/SKILL.md) | entry | Gainmotion studio router for the 60 fps lyric/motion worlds. |
| [`modules/remotion-dev__skills/skills/remotion-best-practices/SKILL.md`](../modules/remotion-dev__skills/skills/remotion-best-practices/SKILL.md) | entry | Official Remotion router: compositions, timing, media, render. |
| [`modules/OpenChatCut/src/agent/skills/beat-sync-montage/SKILL.md`](../modules/OpenChatCut/src/agent/skills/beat-sync-montage/SKILL.md) | entry | Beat-sync montage method: density arcs, anchors, breathing room. |
| [`modules/video-shotcraft/SKILL.md`](../modules/video-shotcraft/SKILL.md) | entry | Shot-card library, product film pipeline and Remotion templates. |
| [`modules/OpenMontage/.agents/skills/create-video/SKILL.md`](../modules/OpenMontage/.agents/skills/create-video/SKILL.md) | entry | OpenMontage full-studio router (93 skills, generation + render). |

## Skills

### Speed, timing & impact

| Path | Module | Tags | Use for |
|---|---|---|---|
| [`modules/motion-design-skills/skills/animation-principles/SKILL.md`](../modules/motion-design-skills/skills/animation-principles/SKILL.md) | motion-design-skills | `speed-graphs` `transitions` `qa-review` | This skill should be used when the user asks to "make this animation feel natural", "fix motion that… |
| [`modules/motion-design-skills/skills/beat-sync-editing/SKILL.md`](../modules/motion-design-skills/skills/beat-sync-editing/SKILL.md) | motion-design-skills | `transitions` `audio` `speed-graphs` | This skill should be used when the user asks to "cut to the beat", "fix the pacing", "edit this… |
| [`modules/motion-skills/skills/animation-principles/SKILL.md`](../modules/motion-skills/skills/animation-principles/SKILL.md) | motion-skills | `speed-graphs` `transitions` `qa-review` | This skill should be used when the user asks to "make this animation feel natural", "fix motion that… |
| [`modules/motion-skills/skills/javascript-animation/SKILL.md`](../modules/motion-skills/skills/javascript-animation/SKILL.md) | motion-skills | `shaders-vfx` `audio` `rendering` | This skill should be used when the user asks to "draw every frame in JavaScript", "make an animation… |
| [`modules/frontend-design-pro/catalog/animations/SKILL.md`](../modules/frontend-design-pro/catalog/animations/SKILL.md) | frontend-design-pro | `web-ui-motion` `speed-graphs` `transitions` | Motion — easing and timing rules, Framer Motion, GSAP, scroll-driven experiences, view transitions… |
| [`modules/vibe-motion__skills/disney-animation-rule-skill/SKILL.md`](../modules/vibe-motion__skills/disney-animation-rule-skill/SKILL.md) | vibe-motion__skills | `speed-graphs` `camera-3d` `shaders-vfx` | Apply Disney's 12 principles as practical design and engineering rules for procedural animation. Use… |
| [`modules/vibe-motion__skills/brand-launch-video-star/SKILL.md`](../modules/vibe-motion__skills/brand-launch-video-star/SKILL.md) | vibe-motion__skills | `rendering` `impacts-shakes` `storyboard` | Create fast, high-impact 15-30 second brand and product marketing videos from an official company… |
| [`modules/vibe-motion__skills/pixel2motion/SKILL.md`](../modules/vibe-motion__skills/pixel2motion/SKILL.md) | vibe-motion__skills | `qa-review` `speed-graphs` `rendering` | Turn a raster logo (PNG/JPG/WebP/screenshot) into a clean minimal SVG with edge smoothness as the… |
| [`modules/editor-pro-max/.agents/skills/awwwards-animations/SKILL.md`](../modules/editor-pro-max/.agents/skills/awwwards-animations/SKILL.md) | editor-pro-max | `web-ui-motion` `shaders-vfx` `kinetic-typography` | Professional React animation skill for creating Awwwards/FWA-level animations using GSAP (useGSAP)… |
| [`modules/remotion-dev__skills/skills/remotion-markup/SKILL.md`](../modules/remotion-dev__skills/skills/remotion-markup/SKILL.md) | remotion-dev__skills | `rendering` `speed-graphs` `ae-automation` | Content, animation and effects best practices |

### Camera, transitions, color & procedural VFX

| Path | Module | Tags | Use for |
|---|---|---|---|
| [`modules/Gainmotion/skills/cobalt-paper-pop/SKILL.md`](../modules/Gainmotion/skills/cobalt-paper-pop/SKILL.md) | Gainmotion | `camera-3d` `transitions` `shaders-vfx` | Create 60 fps vertical 4:5-style (1088x1344 default or custom even resolution, H.264 BT.709, AAC 192k)… |
| [`modules/Gainmotion/skills/saas-product-launch/SKILL.md`](../modules/Gainmotion/skills/saas-product-launch/SKILL.md) | Gainmotion | `shaders-vfx` `camera-3d` `kinetic-typography` | Create 60 fps widescreen (1920x1080 default or custom even resolution, H.264 BT.709, AAC 192k)… |
| [`modules/Gainmotion/skills/kinetic-3d-sculpture/SKILL.md`](../modules/Gainmotion/skills/kinetic-3d-sculpture/SKILL.md) | Gainmotion | `kinetic-typography` `camera-3d` `lyric-sync` | Create 60 fps 3D kinetic typography sculpture lyric videos (1920x1080 default 16:9 or custom even… |
| [`modules/Gainmotion/skills/noir-halation-lyric/SKILL.md`](../modules/Gainmotion/skills/noir-halation-lyric/SKILL.md) | Gainmotion | `color-grading` `lyric-sync` `camera-3d` | Create 60 fps hybrid 2D-on-footage and sculptural 3D-in-void 35mm darkroom noir halation lyric films… |
| [`modules/OpenChatCut/src/agent/skills/shader-gen/SKILL.md`](../modules/OpenChatCut/src/agent/skills/shader-gen/SKILL.md) | OpenChatCut | `shaders-vfx` `color-grading` `transitions` | AI shader generator for WebGL video effects, transitions, masks, and color grading (LUT / 调色 / 电影感 /… |
| [`modules/motion-design-skills/skills/motion-background/SKILL.md`](../modules/motion-design-skills/skills/motion-background/SKILL.md) | motion-design-skills | `shaders-vfx` `transitions` `camera-3d` | This skill should be used when the user asks to "add an animated background", "build a mesh/gradient… |
| [`modules/motion-skills/skills/motion-art-direction/SKILL.md`](../modules/motion-skills/skills/motion-art-direction/SKILL.md) | motion-skills | `web-ui-motion` `storyboard` `shaders-vfx` | This skill should be used when the user asks to "direct a motion graphics video", "do creative/art… |
| [`modules/frontend-design-pro/catalog/threejs-3d/SKILL.md`](../modules/frontend-design-pro/catalog/threejs-3d/SKILL.md) | frontend-design-pro | `shaders-vfx` `web-ui-motion` `camera-3d` | 3D web experiences with React Three Fiber — scenes, geometry, materials, lighting, shaders… |
| [`modules/vibe-motion__skills/threejs-earth-render/SKILL.md`](../modules/vibe-motion__skills/threejs-earth-render/SKILL.md) | vibe-motion__skills | `shaders-vfx` `rendering` `storyboard` | Clone or update https://github.com/vibe-motion/threejs-earth and render the Three.js Earth route… |
| [`modules/vibe-motion__skills/perspective-illusion/SKILL.md`](../modules/vibe-motion__skills/perspective-illusion/SKILL.md) | vibe-motion__skills | `camera-3d` `rendering` `qa-review` | Make a looping illustrated 3D video in the Japanese perspective-illusion style (e.g. @garments__) of… |

### OpenMontage studio & Three.js

| Path | Module | Tags | Use for |
|---|---|---|---|
| [`modules/OpenMontage/.agents/skills/threejs-animation/SKILL.md`](../modules/OpenMontage/.agents/skills/threejs-animation/SKILL.md) | OpenMontage | `speed-graphs` `shaders-vfx` `transitions` | Three.js animation - keyframe animation, skeletal animation, morph targets, animation mixing. Use when… |
| [`modules/OpenMontage/.agents/skills/threejs-postprocessing/SKILL.md`](../modules/OpenMontage/.agents/skills/threejs-postprocessing/SKILL.md) | OpenMontage | `color-grading` `rendering` `shaders-vfx` | Three.js post-processing - EffectComposer, bloom, DOF, screen effects. Use when adding visual effects… |
| [`modules/OpenMontage/.agents/skills/threejs-shaders/SKILL.md`](../modules/OpenMontage/.agents/skills/threejs-shaders/SKILL.md) | OpenMontage | `shaders-vfx` `camera-3d` `agent-ops` | Three.js shaders - GLSL, ShaderMaterial, uniforms, custom effects. Use when creating custom visual… |
| [`modules/OpenMontage/.agents/skills/canvas-procedural-animation/SKILL.md`](../modules/OpenMontage/.agents/skills/canvas-procedural-animation/SKILL.md) | OpenMontage | `shaders-vfx` `rendering` `qa-review` | Use p5.js/canvas for local procedural character effects: particles, weather, squash/stretch, walk… |
| [`modules/OpenMontage/.agents/skills/visual-style/SKILL.md`](../modules/OpenMontage/.agents/skills/visual-style/SKILL.md) | OpenMontage | `kinetic-typography` `agent-ops` `transitions` | Create, extract, and apply portable visual design systems via visual-style.md files. Use when: (1)… |
| [`modules/OpenMontage/.agents/skills/remotion/SKILL.md`](../modules/OpenMontage/.agents/skills/remotion/SKILL.md) | OpenMontage | `transitions` `rendering` `agent-ops` | Toolkit-specific Remotion patterns — custom transitions, shared components, and project conventions… |
| [`modules/OpenMontage/.agents/skills/framer-motion/SKILL.md`](../modules/OpenMontage/.agents/skills/framer-motion/SKILL.md) | OpenMontage | `speed-graphs` `ae-automation` `transitions` | Use when implementing Disney's 12 animation principles with Framer Motion in React applications |

## Reference docs

| Path | Module | Tags | Covers |
|---|---|---|---|
| [`modules/vibe-motion__skills/disney-animation-rule-skill/references/twelve-principles.md`](../modules/vibe-motion__skills/disney-animation-rule-skill/references/twelve-principles.md) | vibe-motion__skills | `agent-ops` | Twelve animation principles translated into practical engineering rules. |
| [`modules/vibe-motion__skills/brand-launch-video-star/references/motion-quality.md`](../modules/vibe-motion__skills/brand-launch-video-star/references/motion-quality.md) | vibe-motion__skills | `qa-review` | Motion quality bar for short brand/product films. |
| [`modules/bang-motion/references/techniques.md`](../modules/bang-motion/references/techniques.md) | bang-motion | `agent-ops` | Anti-PowerPoint motion technique catalog from bang-motion. |
| [`modules/bang-motion/references/anti-ppt.md`](../modules/bang-motion/references/anti-ppt.md) | bang-motion | `agent-ops` | The original anti-slide-motion brief. |

---

Back to [README](../README.md) · [SKILL.md](../SKILL.md) · [Full index](../INDEX.md) · [INDEX.json](../INDEX.json)
