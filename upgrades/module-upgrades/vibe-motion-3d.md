# Upgrade: vibe-motion 3D renders — integrate the object, don't present the demo

**Source (untouched):** `modules/vibe-motion__skills/*` — Chladni patterns, 3D Earth, vinyl player,
candlestick, fisheye, perspective illusion, light/spotlight, printed curtain, procedural fish,
pixel2motion, Disney-rule skill.

**What the source does well:** genuinely interesting procedural 3D/2D scenes, real WebGL/Three.js
setups, reusable renderers.

**The gap:** demo-framing. A centered object on a gradient with a slow auto-rotate is a tech demo,
not a shot. It has no place in an edit: no matched perspective, no grade, no interaction with
footage, and it usually renders at the wrong frame rate or with no motion blur.

## Integration layer

### 1. Match the scene's camera

Before rendering, read the plate's camera: horizon line, vanishing point, lens (from the edit's
focal-length story), and grade. Then:

- Set the 3D camera's FOV to the plate's equivalent (table in
  `playbooks/camera-vfx-and-compositing.md` §1.2).
- Place the horizon at the same height in frame; a 3D object on a different horizon reads as a
  sticker.
- Match light direction: one key, consistent with the plate's practicals. Two lights from opposite
  sides flatten the object.
- Render with a transparent background (`alpha: true`, `preserveDrawingBuffer`) whenever the object
  must sit in a real scene.

### 2. Grade to the plate, not to the demo

- Render in linear, tone map to the delivery space, then apply the same LUT/film pass as the plate.
- Add grain **after** compositing, at final resolution.
- Add a contact shadow or ambient occlusion pass where the object meets a surface; a floating
  object without grounding is the #1 demo tell.
- Match black level: a pure #000 object over a lifted plate looks cut out.

### 3. Motion that belongs to the edit

| Demo default | Edit version |
|---|---|
| Slow constant auto-rotate | Orbit paused on the beat, 8-frame acceleration into the drop |
| Linear camera | `amMid` / `amTail` from the curve table |
| No motion blur | 180° shutter; 360° on whip frames |
| Object centered | Rule-of-thirds placement, with parallax against the plate |
| Loop seam hidden | Deliberate 2-frame hold at the loop point, or a cut on the seam |

### 4. Determinism

- Seed every procedural system (`seed = hash(shotId)`), or two renders differ and frame-diff QA
  becomes impossible.
- Fix the frame rate at the project's rate (60 for edits, 30 for TV), never "as fast as it runs".
- Render to an image sequence when the object needs post (grain, halation, CA); encode once at the end.
- Verify: `ffprobe` + frame diff against a re-render must be zero for static frames.

## Acceptance

- [ ] Horizon, FOV, light direction and grade match the plate.
- [ ] Contact shadow / grounding present where needed.
- [ ] Grain applied after composite at final resolution.
- [ ] Motion curves from the table; orbit/turn has anticipation and settle.
- [ ] Seeded and deterministic; two renders identical.
- [ ] Rendered at project fps with motion blur.
- [ ] Object placement is composed, not centered by default.
