# Upgrade: iart-ai motion skills — lower-thirds and animation principles with teeth

**Source (untouched):** `modules/motion-skills/skills/lower-thirds/SKILL.md`,
`.../animation-principles/SKILL.md`, and the sibling `modules/motion-design-skills/` package.

**What the source does well:** clean component structure, sensible defaults, broad coverage
(lower-thirds, explainer, charts, infographics).

**The gap:** lower-thirds and principle lists are *correct* but static. A lower-third that fades in
at 0.3 s and out at 0.3 s is a caption, not motion design; and "12 principles" without numbers
cannot be executed.

## Upgraded lower-third recipe

### Timing (60 fps)

| Phase | Frames | Motion | Curve |
|---|---|---|---|
| Anticipation | 3 | bar scales from 0.92, y +6 px | `amOut` |
| Entry | 8 | bar wipes from left, text rises 12 px | `amTail` |
| Live | 45–120 | 1.5 px drift, subtle sheen every 3 s | `linear` (drift only) |
| Exit | 6 | bar wipes right, text drops 8 px | `amSym` |

### Composition

- Bar height = 1.6× cap height of the name, not a fixed 64 px.
- Name and role: 2 tiers maximum; role at 60% of name size, 70% opacity.
- Left-align to the same optical margin as the frame's subject, not the canvas edge.
- Add a 1 px inner stroke at 25% white for separation on busy footage.
- If the shot has camera movement, parent the lower-third with coefficient 0.9 and counter-rotate
  70% so it stays readable while feeling attached.

### Typography

- Name: display/semi-bold, 44–56 px at 1080p.
- Role: workhorse, 28–34 px, uppercase, tracking +0.04em.
- Never animate both the bar and the text with the same curve; the bar leads by 2 frames.

## Upgraded animation-principles card

Convert each principle into a measurable parameter:

| Principle | Parameter | Default |
|---|---|---|
| Squash & stretch | non-uniform scale at impact | 1.08 × 0.96, 3 frames |
| Anticipation | frames before the hit | 6–10 |
| Staging | focal contrast ratio | subject 1.4× background contrast |
| Follow-through | secondary element lag | 1–3 frames |
| Slow in/out | curve | `amTail` / `amSym` |
| Arcs | path curvature | ≥ 8% of travel distance |
| Exaggeration | overshoot | 5–8% |
| Timing | frames per gesture | snap 4, gesture 12, camera 24 |

## Acceptance

- [ ] Lower-third has anticipation, entry, live drift and exit — four phases, not two.
- [ ] Bar height derived from cap height.
- [ ] Text and bar staggered by 2 frames.
- [ ] Readable at 28 px minimum in the exported frame.
- [ ] Principle parameters named in the shot spec, not adjectives.
