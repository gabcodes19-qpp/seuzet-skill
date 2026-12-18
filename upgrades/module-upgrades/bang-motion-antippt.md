# Upgrade: bang-motion — anti-PowerPoint with numbers and a QA gate

**Source (untouched):** `modules/bang-motion/references/anti-ppt.md`, `techniques.md`,
`architecture.md`, `ae-bridge-higgsfield.md`, plus the main `SKILL.md`.

**What the source does well:** the anti-slideshow stance is right, the technique catalog is broad,
and the AE bridge document is unusually practical.

**The gap:** "anti-PPT" is stated as taste. Without thresholds, an agent can follow every rule and
still ship a slideshow with nicer easing.

## Quantified anti-slideshow gate

Grade the draft on five measurable axes. Reject if two or more fail.

| Axis | Metric | Pass |
|---|---|---|
| Momentum | longest run with no visible focal motion | ≤ 6 frames |
| Density arc | shot-length variance across sections | ≥ 25% between sparse and dense sections |
| Motion vocabulary | distinct move types per 10 s | ≥ 3 |
| Transition discipline | visible transitions / total cuts | ≤ 0.20 |
| Stillness | held shots per 15 s | 1 (unless relentless-pace brief) |

Momentum is measured on the **center 50% crop** with `upgrades/qa/metrics.py`: a static background
gradient must not count as motion.

## The five slide tells (and the fix)

1. **Centered everything, same size.** → Establish a scale ladder (wide / medium / close / detail)
   and change rung at least every 4 shots.
2. **Fade-in, hold, fade-out.** → Replace with anticipation → entry → live drift → exit.
3. **Every element appears at once.** → Stagger by 1–3 frames; lead with the anchor element.
4. **Motion only on entry.** → Add live micro-drift (1–2 px, 0.2–0.4 Hz) and a camera move that
   continues across the shot.
5. **Decorative transition between every scene.** → Cut hard; reserve whips for section changes.

## Technique upgrades from the source catalog

| Source technique | Add |
|---|---|
| Mask reveal | 2–6 px feather, reading-direction wipe, exit before next line |
| Text scramble | Per-character delay with accelerating stagger; resolve by 70% of the line |
| Camera push | Overlap 65–84% into the next move; never decelerate to zero |
| Glitch | 3–8 frames maximum, directional blocks, collapse before it becomes texture |
| AE bridge | Pass design tokens + timing JSON, not the comp; bake procedural motion as a plate |

## Acceptance

- [ ] All five axes measured and recorded, not asserted.
- [ ] Center-crop metrics attached (near-static %, mean_diff, jerk).
- [ ] Shot-length variance computed.
- [ ] Visible transition ratio computed.
- [ ] Every "anti-PPT" claim has a number or a frame reference behind it.
