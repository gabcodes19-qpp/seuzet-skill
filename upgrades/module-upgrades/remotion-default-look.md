# Upgrade: Remotion official skills — from "renders correctly" to "looks directed"

**Source (untouched):** `modules/remotion-dev__skills/skills/remotion-best-practices/SKILL.md`
and its 14 sub-skills.

**What the source does well:** correct rendering, composition setup, captions, maps, media,
interactivity, licensing. It is the most reliable Remotion knowledge in the swarm.

**The gap:** it is a rendering manual, not a direction manual. The independent evaluation in
`modules/awesome-claude-video-skills/README.md` says it plainly: reliable rendering in ~4.5 minutes,
but *"the film it makes unprompted is close to the default, so bring your own design direction."*

## What this upgrade adds

A **direction contract** that must be filled before any Remotion code is written, so the default
look cannot happen by accident.

### 1. Direction card (required, 10 lines max)

```yaml
concept:        one sentence, one visual idea (not "a promo for X")
palette:        3 colors + 1 accent, with hex and role (bg / type / subject / accent)
type_pair:      display face + workhorse face, with weights
motion_verb:    the one move the whole piece repeats (push / orbit / glide / slam)
texture:        grain / halation / paper / glass / none
pacing:         BPM, density arc by section, one held shot
signature:      the single frame someone would screenshot
anti_reference: what this must NOT look like (e.g. "no purple gradient SaaS", "no zoom-punch on every beat")
```

If any line is blank, do not start coding. A blank signature line means the piece has no image.

### 2. Beat grid before components

Compute `framesPerBeat = fps * 60 / bpm` and write the shot table with frame numbers. Every
`<Sequence from>` must come from that table, not from a round number. See
`upgrades/motion-core/easing.ts` → `BeatGrid`.

### 3. Anti-default guardrails

| Default Remotion look | Replace with |
|---|---|
| Centered text on flat background | Type in camera space with a depth coefficient |
| `spring()` on everything | One overshoot per shot, curve from the table |
| Uniform crossfade | Hard cuts + ≤20% motivated transitions |
| Linear `interpolate` | `Easing.bezier` from the six-preset table |
| Same shot length | Density arc with one held shot per 15 s |
| Pure #000 background | Tinted near-black (#0b0b0f) + grain + vignette |

### 4. Code structure that keeps motion editable

- `theme.ts` — palette, type scale, curve names, BPM; single source of truth.
- `motion.ts` — curve wrappers and `useBeat()` hook; no magic numbers in components.
- `shots/` — one component per shot, each accepting `{ start, duration }` in frames.
- `Master.tsx` — sequences only; no styling.
- `plate` input prop — returns `null` for captions/SFX/BGM so a clean plate can be rendered for
  CapCut/JianYing export (see `playbooks/format-bridges.md` §4).

## Acceptance

- [ ] Direction card complete, including anti-reference.
- [ ] Shot table with frame numbers derived from the BPM grid.
- [ ] At most one spring/overshoot per shot.
- [ ] ≤20% of cuts have a visible transition.
- [ ] A held shot exists if the piece is > 15 s.
- [ ] Plate render verified frame-identical except removed text/audio.
- [ ] Contact sheet at 2 fps and one 12 fps sheet over the densest section.
