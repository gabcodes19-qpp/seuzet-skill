# Camera, VFX & Compositing

**Purpose.** Build a camera that behaves like a camera, a VFX stack that behaves like film, and
composites that survive a 60 fps export. This is the depth and texture layer of Seuzet.

**Load with:** `playbooks/molob-flow-and-graphs.md` (overlap physics), `playbooks/kinetic-typography.md`
(type in camera space), `upgrades/motion-core/camera.ts`, `upgrades/ffmpeg/looks.sh`.

**Primary sources:**
- `modules/Gainmotion/shared/reference-skills/kinetic-mograph-master/references/keyframe-overlapping-physics.md`
- `modules/Gainmotion/skills/kinetic-3d-sculpture/SKILL.md` (SDF text, 18-move camera, C² quintic)
- `modules/Gainmotion/skills/noir-halation-lyric/SKILL.md` (35mm halation, C¹ PCHIP camera)
- `modules/Gainmotion/skills/editorial-loop-lyric/SKILL.md` (orbital loop, shutter blur)
- `modules/openmotion/` (WebGL editor source), `modules/vibe-motion__skills/*` (Chladni, fisheye, perspective illusion, 3D earth)
- `modules/OpenMontage/.agents/skills/canvas-procedural-animation/SKILL.md`, `threejs`/`gsap` skills
- `modules/video-shotcraft/references/aesthetic-rules.md`
- `modules/ffmpeg-skill/references/` (filter graphs, LUTs, HDR)

---

## 1. Camera grammar

A camera move is defined by four numbers: **start pose**, **end pose**, **duration**, **curve**.
Pose = position (x, y, z), rotation (x, y, z), focal length / FOV, and focus distance.

### 1.1 The nine moves you actually need

| Move | Motion | Typical duration | Use |
|---|---|---|---|
| Push-in | z −, scale + | 24–60 f | Reveal, intensity |
| Pull-back | z +, scale − | 18–40 f | Context, finales |
| Truck (lateral) | x ± | 20–48 f | Follow subject, parallax |
| Pedestal | y ± | 20–40 f | Reveal height, titles |
| Pan | rot y ± | 16–36 f | Connect spaces |
| Tilt | rot x ± | 12–28 f | Reveal verticals |
| Roll | rot z ± | 8–24 f | Disorientation, music hits |
| Orbit | arc around target | 40–120 f | Product, sculpture |
| Dolly zoom | z − while FOV + | 20–40 f | Dread, realization |

Everything else is a combination. Name the combination ("push + roll + truck") in the shot plan so
the curve and overlap decisions are obvious.

### 1.2 Focal length as emotional language

| Equivalent | Feel | Composition |
|---|---|---|
| 18–24 mm | Expansive, distorted, energetic | Wide establishing, skate, dance |
| 35 mm | Natural reportage | Dialogue, walk-and-talk |
| 50 mm | Neutral portrait | Product, talking head |
| 85 mm | Compressed, flattering | Beauty, close-up |
| 135 mm+ | Isolated, voyeuristic | Detail, compression |

In code-rendered work, simulate this with FOV: 18 mm ≈ 90°, 35 mm ≈ 54°, 50 mm ≈ 40°, 85 mm ≈ 24°,
135 mm ≈ 15° (full-frame horizontal). Changing FOV mid-move is a dolly zoom and must be deliberate.

### 1.3 Handheld micro-drift (the "not a robot" layer)

Add, on top of every camera hold:

```
x += 1.2 * sin(2π * 0.27 * t + 0.3)
y += 0.8 * sin(2π * 0.19 * t + 1.7)
rot += 0.12° * sin(2π * 0.13 * t)
```

- 0.8–2 px translation, 0.08–0.18° rotation at 1080p. More reads as earthquake.
- Use **two** incommensurate frequencies per axis so the pattern never visibly repeats.
- Disable drift during a deliberate freeze (impact hold) and ramp it back in over 8–12 f.
- Handheld should also react to impacts: a 1-frame 2–3 px kick on the hit, decaying in 6 f.

---

## 2. 2.5D parallax: depth from stills

The cheapest way to make a static image feel filmed:

1. **Segment** the plate into 2–4 depth layers (sky/bg, mid, subject, foreground).
2. Fill the holes left by segmentation (content-aware fill, clone, or extend the plate).
3. Move each layer by `camera_translation * parallax_coefficient`:
   - far 0.15–0.25, mid 0.45–0.6, subject 0.9–1.0, near 1.2–1.5.
4. Scale each layer up by **1.08–1.25×** so parallax never reveals an edge.
5. Add depth-of-field per layer: near and far blurred 4–12 px, subject sharp.
6. Add atmospheric haze between layers (2–6% white/blue at far layer) to sell distance.

Pitfalls:
- Parallax without hole-filling shows smeared edges — the #1 tell.
- Too much coefficient difference (0.1 vs 1.6) looks like cardboard cutouts.
- Rotating a layered still needs a **vanishing-point** pivot, not the layer center, or the layers
  slide apart.

---

## 3. The camera rig (layer editors)

### 3.1 Ping-Pong Null chain

```
[Scene content]
   └─ Null 1        (move 1, then rests)
        └─ Null 1 Copy      (move 2, then rests)
             └─ Null 1 Copy 2   (move 3, then rests)
                  └─ Null 1 Copy   (move 4, re-used)
                       └─ Null 1 Copy 2 (move 5, re-used)
```

- Each null carries **one** move and returns to identity when it rests.
- Handoff at 65–84% of the previous move (see flow playbook §1.1).
- In AE: parent chain with `Transform` keyframes; use `Easy Ease` and then type the handles to
  match the curve table. In Alight/AbsentMotion: same chain using null layers and parent links.
- In CapCut, which has no nulls: emulate with **nested compound clips** (each nested clip gets one
  move) or bake the combined motion into keyframes on a single adjustment layer.

### 3.2 Additive evaluation (code)

```
pose(t) = pose0 ⊕ Σ_i delta_i(clamp((t - start_i)/dur_i, 0, 1))
```

where `delta_i` is the *delta* pose, not an absolute one. This is what makes the rig work without
nulls: order-independent, overlap-friendly, and trivially parallel.

Important: clamp each delta to its own window and let windows overlap. Summing un-clamped deltas
past the end causes the camera to keep drifting off-frame — the most common implementation bug.

### 3.3 Camera shake decks

| Deck | Amplitude | Frequency | Duration | Use |
|---|---|---|---|---|
| Micro handheld | 1–2 px | 0.2–0.4 Hz | continuous | Always |
| Impact kick | 4–10 px | 8–14 Hz | 120–200 ms | Cuts, hits |
| Rumble | 2–4 px | 2–5 Hz | 0.5–1.5 s | Bass, engines |
| Earthquake | 12–24 px | 1–3 Hz | 1–2 s | Drops, chaos |
| Whip residual | 6–14 px | 6–10 Hz | 200–300 ms | After a whip pan |

Shake is **directional first, random second**: 70% along the impact vector, 30% perpendicular.
Purely random shake looks like a bug.

---

## 4. The VFX stack (order matters)

Composite in this order; swapping layers changes the look more than any parameter:

```
1. Source grade (balance, exposure, contrast)
2. Keying / rotoscoping / matte
3. Cleanup (remove objects, extend edges)
4. Depth effects (DOF, atmosphere, parallax)
5. Motion effects (blur, smear, echo, stutter)
6. Light effects (glow, halation, flares, streaks)
7. Chromatic / lens (CA, distortion, vignette)
8. Grain / texture (film grain, dust, scanlines)
9. Global grade (LUT, split-tone, curve)
10. Titles / UI (usually above grade, sometimes below for "in-world" type)
11. Output transform (tone map for HDR→SDR, gamut, legal range)
```

### 4.1 Film emulation recipe (35 mm halation look)

| Stage | Parameter | Range |
|---|---|---|
| Halation | red-orange bloom around highlights | threshold 0.75–0.85, radius 18–40 px, opacity 10–25% |
| Bloom | neutral highlight bleed | threshold 0.9, radius 6–14 px, opacity 8–18% |
| Contrast | filmic S-curve | black lift +0.02, white roll-off −0.03 |
| Saturation | slight desat in shadows | 90–96% global, 80% shadows |
| Grain | 35 mm, 2–4 px at 1080p | 4–10% opacity, animated per frame |
| Vignette | edge falloff | −0.15 to −0.35 EV at corners |
| Chromatic aberration | radial, 1–3 px at edges | only if the lens is part of the story |
| Gate weave | 0.5–1.5 px vertical drift | 0.5–2 Hz, very subtle |

Halation is **red/orange**, bloom is **neutral**. Using a single white glow for both is why most
"film look" presets read as a phone filter.

### 4.2 Glow without mush

- Two-radius approach: tight (4–8 px) at 25–35% + wide (24–48 px) at 8–15%.
- Threshold high (0.8+) so only true highlights glow. Glowing midtones flattens the image.
- Glow in **linear light** where possible; sRGB glow clips to white and loses color.
- On text, glow must not reduce edge contrast below 3:1.

### 4.3 RGB split / chromatic aberration

```
r_offset = +d * dir
b_offset = -d * dir
d = strength * (r / r_max)^1.5      // radial falloff
```

- d = 2–6 px at 1080p for an impact; 0.5–1.5 px for a subtle lens character.
- Collapse over 3–6 frames after a hit. Static split = broken export.
- Directional split (horizontal only) reads as a glitch; radial reads as a lens.

### 4.4 Blend modes (and what they do in practice)

| Mode | Effect | Use |
|---|---|---|
| Screen | Adds light, drops black | Glow, flares, light leaks |
| Add | Linear add, blows out fast | Sparks, practicals |
| Multiply | Darkens, keeps black | Shadows, texture overlays |
| Overlay | Contrast-preserving blend | Grain, subtle texture |
| Soft Light | Gentle contrast | Grade adjustments, atmosphere |
| Color / Hue | Recolor without luminance shift | Grading overlays, duotones |
| Difference | Inversion-like | Glitch, transitions |
| Linear Burn | Aggressive darkening | Grunge, ink |

In Alight/AbsentMotion, all Alight blend modes import; Multiply, Subtract, Screen, Lighten and
Darken additionally get their opacity remapped so they *look* the same. Verify after import
(`modules/AbsentMotion/docs/ALIGHT_COMPATIBILITY.md`).

---

## 5. Masks, rotoscoping, cleanup

- **Mask feather** should be ≥ 2× the motion per frame. A mask moving 4 px/frame needs 8 px feather.
- **Roto strategy:** track first (point or planar), then correct every 10–15 frames, then check
  every frame on the matte, not on the composite. A matte that looks fine over a busy background
  can still be 3 px off.
- **Edge treatment:** light wrap (2–6 px) where the foreground meets a bright background; color
  spill suppression on green screen; 1 px shrink before blur to kill fringing.
- **Cleanup:** clone/heal in patches no larger than 30% of the source texture scale; a large patch
  loses grain continuity and looks plastic. Re-grain after cleanup.
- **Object removal** in video needs temporal consistency: check ±2 frames, not just the current.

---

## 6. Transitions taxonomy

| Family | Mechanism | Duration | When |
|---|---|---|---|
| Hard cut | none | 0 | Default; 80% of cuts |
| Whip pan | directional blur + motion | 6–12 f | Energy, scene change |
| Match cut | shape/motion alignment | 0 | Sophisticated flow |
| Zoom transition | scale through a feature | 10–18 f | Product, UI |
| Mask wipe | shape-driven reveal | 8–20 f | Graphic, chapter change |
| Page peel / curl | 3D deform | 12–24 f | Playful, scrapbook |
| Iris | circular reveal | 8–16 f | Retro, focus |
| Light leak | additive wash | 10–20 f | Warmth, time passage |
| Glitch / datamosh | block displacement | 3–8 f | Tech, impact |
| Film burn | organic orange bloom | 12–30 f | Nostalgia, section change |
| Luma wipe | luminance-driven | 8–16 f | Custom shapes |
| Invisible cut | continuous motion across cut | 0 | One-take illusion |

Rules:
- **80/20:** at most 20% of cuts get a visible transition. A piece where every cut is a whip is
  a montage of transitions, not an edit.
- A transition must be motivated by motion or sound; decorative transitions are slop.
- Never transition on a frame where the subject is mid-gesture (hands, mouth open) unless it is a
  deliberate match cut.
- Invisible cuts are built in-camera: end shot A on a motion that continues into shot B's first
  frame, then cut on the fastest part of the motion.

---

## 7. Particles, overlays and practical elements

- **Particles** need three layers to feel real: core (bright, small), mid (colored, medium), haze
  (large, low opacity). One-layer particles look like confetti.
- Depth-sort and blur by z; particles at the same focus plane as the subject must be sharp.
- **Overlays** (dust, scratches, light leaks, paper texture) go above the grade at 10–30% in
  Screen/Overlay, and must be **animated** — a static overlay is a visible still image.
- **UI/doodle props** (browser tabs, cards, stickers, arrows) should obey the same camera physics
  as everything else: they get inertia, they cast shadows, they occlude correctly.
- **Grain must be applied after all scaling.** Scaling grain makes it mushy; grain at final
  resolution reads as film.

---

## 8. Color pipeline

1. **Balance** first (white balance, exposure), **look** second (LUT/grade), **texture** last.
2. Use one grade per scene family, not per clip. Shot-to-shot consistency is what reads as
   "graded"; a different LUT per clip reads as stock.
3. **Skin tones** are the anchor: protect them in the vector scope, then push the rest.
4. **Split tone:** cool shadows (+blue 2–5%), warm highlights (+orange 2–4%) is the safest
   cinematic default. Equal split looks Instagram.
5. **HDR → SDR:** tone map (BT.2390 or a filmic curve), then gamut compress, then legalize to
   64–940 in 10-bit. Never just "convert to Rec.709" — highlights clip.
6. **LUT application** must happen in the same color space the LUT was built for (usually LogC or
   Rec.709). Applying a Log LUT to Rec.709 footage is the most common grade error.

---

## 9. Composting checklist (per shot)

- [ ] Camera move has a named start/end pose and a curve from the table.
- [ ] Overlap ≥ 65% with the previous move, or a deliberate hold.
- [ ] Micro-drift present during holds, disabled during freezes.
- [ ] Parallax layers scaled 1.08×+ with filled holes.
- [ ] DOF matches the focal length story, not random blur.
- [ ] Glow thresholded to highlights; halation is warm, bloom neutral.
- [ ] Grain applied at final resolution, animated.
- [ ] Vignette subtle and consistent across shots.
- [ ] No static CA, no static overlay, no double grade.
- [ ] Transition count ≤ 20% of cuts.
- [ ] Every layer obeys the same camera and light direction.
