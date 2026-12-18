# Kinetic Typography & Lyric Choreography

**Purpose.** Type that moves *inside the frame the camera built*, synced to syllables, not to
paragraphs. This playbook covers hierarchy, syncing, per-letter motion, masks, slams, tracking,
font pairing, and the layout math that keeps words readable at 9:16.

**Load with:** `playbooks/molob-flow-and-graphs.md` (curves, overlap), `playbooks/audio-sfx-and-beat-sync.md`
(word timings), `upgrades/motion-core/typography.ts` (stagger + layout helpers).

**Primary sources:**
- `modules/Gainmotion/skills/motion-text/SKILL.md` and the eight lyric variants in `modules/Gainmotion/skills/`
- `modules/Gainmotion/skills/desktop-atlas-lyric/SKILL.md`, `noir-halation-lyric`, `poetic-spotlight-lyric`, `vscode-oled-lyric`, `os-world-lyric`, `kinetic-3d-sculpture`, `editorial-loop-lyric`
- `modules/AGI-Super-Team/skills/lyrics-video-sync/SKILL.md` (LRC/SRT/JSON + Whisper pipeline)
- `modules/frontend-design-pro/catalog/canvas-typography/SKILL.md` (particles, scramble, variable axes, DPR)
- `modules/frontend-design-pro/catalog/design-system/SKILL.md`, `design-principles`
- `modules/motion-skills/skills/*` (typography/kinetic skills), `modules/bang-motion/references/techniques.md`
- `modules/remotion-dev__skills/skills/remotion-captions/SKILL.md`

---

## 1. Type is choreography, not decoration

Three decisions, in this order, before any keyframe:

1. **What is the line's job?** Declare / narrate / punctuate / answer. A declaration gets a slam.
   Narration gets a tracking line. Punctuation gets one word. An answer gets a beat of silence first.
2. **Where does it live in depth?** Foreground (over subject), midground (in the scene), background
   (environmental type). Never mix depths within one line.
3. **What is its motion verb?** Enter, track, scale, mask, hand off. One verb per line; the verb may
   change at a comma, never mid-word.

**Anti-slop rule:** if the words could be replaced by a static lower-third without changing the
edit, the motion is decorative. Either commit to choreography or set the type still and let the
camera carry it.

---

## 2. Hierarchy that survives motion

A moving frame destroys fine hierarchy. Build with three tiers, maximum:

| Tier | Size (1080×1920) | Weight | Motion allowance |
|---|---|---|---|
| Hero line | 96–160 px cap height | 700–900 | Full: slam, mask, per-letter |
| Support line | 44–64 px | 400–600 | Tracking reveal, fade+rise |
| Utility (credit, source, CTA) | 24–32 px | 400–500 | Position shift only |

- Minimum readable size on a phone: **28 px** at 1080×1920, **24 px** at 1080×1350. Below that,
  it is texture, not text — use it deliberately as texture.
- Cap height, not font size, is what the eye reads. A 120 px display face with a 0.68 cap ratio is
  visually smaller than a 100 px face with 0.75.
- **Line length:** 18–32 characters for hero lines on vertical. Anything longer must break into
  beats, not shrink.
- **Safe areas:** keep type inside 8% margins (86 px at 1080 wide) and above the bottom 15% where
  platform UI sits. Center-safe zone for TikTok/Reels: 1080×1420.

### 2.1 Font pairing (expressive, not default)

Pick a **contrast pair**, never two similar sans:

| Pairing | Example character | Works for |
|---|---|---|
| High-contrast serif + grotesque | Didone display + neutral sans | Editorial, cinematic lyrics |
| Condensed grotesque + mono | Tight caps + monospace utility | Velocity edits, tech |
| Rounded display + humanist sans | Soft, friendly + clean body | Lifestyle, pop |
| Variable sans (one family, two axes) | `wght` 300↔900, `wdth` 75↔125 | Modern, cohesive, cheap |
| Blackletter/script accent + sans | One word maximum | Drill, dark pop, heritage |

Rules:
- One expressive face for hero, one workhorse for everything else. A third face is a mistake.
- Match x-height when pairing; mismatched x-heights make mixed lines look broken.
- Never animate more than one variable axis at a time (`wght` **or** `wdth`), and never beyond the
  range the font defines — the browser silently clamps and the motion stalls at the limit.
- In code, `await document.fonts.ready` before measuring; early measurements silently use a
  fallback and every glyph position is wrong.

---

## 3. Sync: syllable-level, not line-level

### 3.1 Timing data

Accept any of: LRC (`[00:15.00]line`), SRT, or JSON
`{lines:[{text,start_s,end_s,section,emotion,energy}]}`. Generate with Whisper when absent.

The normalized working object (keep this shape across engines):

```json
{
  "bpm": 90,
  "duration": 236.8,
  "lines": [
    {"index": 0, "text": "桜が散る季節に", "start_s": 24.0, "end_s": 28.5,
     "section": "verse1", "emotion": "gentle", "energy": 0.4,
     "words": [{"w": "桜が", "s": 24.0, "e": 25.1}, {"w": "散る", "s": 25.1, "e": 26.0}]}
  ],
  "sections": [{"type": "chorus", "start_s": 94.7, "end_s": 122.3, "energy": 0.8}]
}
```

- **Words are the unit of motion; syllables are the unit of accent.** In English, accent the
  stressed syllable of each content word. In Japanese, mora timing is even — accent the first mora
  of a phrase and the final vowel. In Korean, accent the final syllable of a phrase.
- If word timings are missing, estimate by character weight within the line, then **snap the first
  and last word to measured boundaries** and distribute the middle proportionally. Never let
  estimated words drift past the line's measured end.
- Leave 60–120 ms of air after the last word before the line exits. Cutting on the final phoneme
  reads as a glitch.

### 3.2 Choreography patterns (pick per section, not per line)

| Pattern | Timing | Feel | Where |
|---|---|---|---|
| **Word-by-word cascade** | 1 word per beat subdivision, 4–6 f stagger | Confident, editorial | Verse |
| **Syllable slam** | Each stressed syllable = scale 1.14→1.0 in 3 f | Aggressive | Chorus / drop |
| **Line tracking expand** | Tracking 0 → 0.12em over the line duration | Cinematic, slow burn | Intro / bridge |
| **Mask reveal** | Wipe along reading direction, 8–14 f, linear mask edge | Premium | Hero statements |
| **Per-letter stagger** | 1–2 f per letter, 20–40 ms, from a direction | Playful / chaotic | Hooks, ad-libs |
| **Scramble decode** | Random glyphs resolve left→right over 10–16 f | Tech / glitch | Digital edits |
| **Push-through depth** | Line starts at z=-400, ends z=0, camera-matched | Immersive | 3D lyric worlds |
| **Hold-and-punch** | Still line, single word punches on the hit | Restrained power | Final chorus |

### 3.3 Stagger math

For `n` units (letters, words, lines), total stagger window `T`, per-unit delay:

```
delay_i = T * (i / (n - 1))                 // linear
delay_i = T * (i / (n - 1))^1.35            // accelerating (starts slow, ends fast)
delay_i = T * (1 - (1 - i/(n-1))^2)         // decelerating (front-loaded)
```

- Letters: `T` = 8–16 frames for a 4–8 letter word; beyond 18 f the word stops reading as a word.
- Words: `T` = 6–10 frames per word in a 4-word line; the last word should land on a beat.
- Accelerating stagger (exponent > 1) feels like a whip; decelerating feels like a settle.
- **Do not stagger both letters and words at once.** It reads as noise.

### 3.4 Camera-space type

Type that lives *in* the camera move is what separates a pro lyric video from a karaoke overlay:

- Parent the text to the same null as the scene, with a **different parallax coefficient**
  (foreground text 1.0, midground 0.6, background 0.25). Multiply camera translation by the
  coefficient; rotation by the same coefficient; scale by `1 + (s-1)*coefficient`.
- Add **counter-rotation** to text that must stay level while the camera rolls: `rot_text = -rot_cam * 0.7`.
- Add **micro-drift** so type is never dead still during a hold: 1–2 px sine at 0.2–0.4 Hz,
  plus 0.15° rotation at 0.13 Hz. Amplitudes above 3 px read as a mistake.
- When the camera whips, type should **blur with the whip**, not slide independently.

---

## 4. Entrances that don't look like PowerPoint

Every text element has three phases: **Enter → Live → Exit**. Exit is not optional; a line that
just stops existing is the most common amateur tell.

| Entrance | Recipe | Exit |
|---|---|---|
| Rise + fade | y +18 px → 0, opacity 0→1, 8–12 f, `amOut` | y −10 px + fade, 6 f |
| Mask wipe | clip-path 0→100% along reading dir, 10–14 f, 2 px feather | wipe out opposite, 6 f |
| Scale slam | 1.18 → 1.0, 4 f `slam`, opacity 0→1 in 2 f | scale 0.96 + fade 4 f |
| Tracking in | letter-spacing 0.3em → 0.02em, 16–24 f | tracking out + fade |
| Blur-in | blur 12 px → 0, 8 f, opacity 0→1 | blur 6 px + fade 5 f |
| Cut-in | appears on the frame of a hard cut, no transition | cut out on the next cut |
| Draw-on | stroke path 0→100%, then fill, 12–20 f | stroke out or cut |

Rules:
- **Exit before the next line enters**, unless the design is a deliberate stack (then overlap by
  40–60%).
- A word that slams in must not also fade; pick one.
- Text should never enter and exit on the same beat. That is a flash, not a line.

---

## 5. Masking, strokes, glow and depth

- **Mask reveal** is the highest-value effect per unit of risk. Animate a soft-edged rectangle
  (2–6 px feather) across the line at reading speed, or a hard edge for a graphic look.
- **Stroke layering:** a 1–2 px outer stroke in a contrasting hue at 60–80% opacity adds
  separation from busy footage without looking like a 2012 meme. Offset stroke (drop shadow at
  2–4 px, 30% opacity) beats a centered outline for legibility.
- **Glow:** two passes — tight 4–8 px at 30%, wide 24–40 px at 10–15%. A single huge glow looks
  like a blur filter.
- **Chromatic fringe on text** only during impacts; 1–2 px, 3–4 f. Static fringe looks like a
  misregistered print (which can be a deliberate style, but then commit).
- **Depth stack:** duplicate the line twice — back copy scaled 1.04, blurred 8 px, 20% opacity;
  front copy sharp. Gives an extruded feel without real 3D.
- **Real 3D text** (Gainmotion's SDF/extruded monuments): keep bevel width ≤ 4% of cap height and
  light from a single consistent direction. Two lights from opposite sides flatten the form.

---

## 6. Readability under motion (QA targets)

Test the actual exported frames, not the comp:

| Check | Pass |
|---|---|
| Minimum cap height on phone | ≥ 28 px at 1080×1920 |
| Contrast against busiest frame | ≥ 4.5:1 for body, ≥ 3:1 for hero display |
| Time on screen per word | ≥ 0.18 s for 1–2 syllable words, ≥ 0.25 s for 3+ |
| Max reading speed | ≤ 20 characters/second |
| Line holds | ≥ 0.6 s for 3–5 word lines |
| Motion blur at rest | 0 px (text must resolve sharp for ≥ 2 frames) |
| Safe-area intrusion | 0 elements in platform UI zones |
| Letter collisions | 0 at all keyframes (check animated tracking extremes) |

If a line fails reading speed, **cut words**, not duration. Lyrics videos fail most often by trying
to show every word of a fast verse.

---

## 7. Lyric video structures

### 7.1 The three-act lyric film (2:30–3:30)

```
Act 1  Verse 1 + pre      — establish world, sparse type, one color family
Act 2  Chorus 1 + verse 2 — world expands, type enters camera space, impacts on chorus
Act 3  Bridge + final     — world inverts (light↔dark), type at maximum choreography, resolve
```

- Change **one world parameter** per section (palette, depth, texture, type face), not all four.
- The chorus must be visually distinguishable from the verse within 0.5 s of starting.
- Save the biggest camera move for the final chorus; repeating the first chorus's move is a
  wasted climax.

### 7.2 The 15-second hook

- Line 1 at 0.2–0.5 s, hero word on the first beat.
- 3–5 words total, maximum 7.
- One world, one move, one impact. Loopable: last frame should be able to cut to the first.

---

## 8. Engine-specific notes (exact files)

| Engine | File to load | Critical detail |
|---|---|---|
| Remotion | `modules/remotion-dev__skills/skills/remotion-captions/SKILL.md` | Caption components, frame-accurate word timing |
| Remotion markup | `modules/remotion-dev__skills/skills/remotion-markup/REFERENCE.md` | Editable markup, matting |
| HyperFrames | `modules/hyperframes-skill/SKILL.md` | Scene JSON text layers, `transition_in/out` easing |
| AE | `modules/adobe-agent-skills/skills/after-effects/rules/keyframes-animation.md` + `design.md` | Text animators, per-character range selectors |
| CapCut | `modules/capcut-mcp/skills/capcut/SKILL.md` | `capcut_add_viral_caption`, native text tracks |
| AbsentMotion | `modules/AbsentMotion/docs/ALIGHT_COMPATIBILITY.md` | Alight text effects import matrix |
| Canvas/web | `modules/frontend-design-pro/catalog/canvas-typography/SKILL.md` | Particle sampling, DPR, DOM text fallback |
| Gainmotion | `modules/Gainmotion/skills/motion-text/SKILL.md` | 3D code-poetry, cursor, echo tunnel |

Accessibility is not optional even in a music video: keep the real string in the DOM (or in a
caption track), mark decorative canvas `aria-hidden`, and freeze to the final state under
`prefers-reduced-motion` rather than hiding the words.

---

## 9. Anti-slop typography checklist

- [ ] Type has a job (declare/narrate/punctuate/answer) and one motion verb per line.
- [ ] Maximum three tiers; nothing below 24 px unless it is texture.
- [ ] Hero line ≤ 32 characters on vertical; no downscaling to fit.
- [ ] Font pairing is a contrast pair, not two neutrals.
- [ ] Words synced to measured timings; last word snaps to a measured boundary.
- [ ] One stagger pattern per section; never letters + words together.
- [ ] Every line has an exit.
- [ ] Text participates in the camera move with a deliberate parallax coefficient.
- [ ] Micro-drift is 1–2 px, never a visible wobble.
- [ ] Contrast and reading speed pass on exported frames.
- [ ] No default UI easing, no unmotivated overshoot, no static chromatic fringe.
