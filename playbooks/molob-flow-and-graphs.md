# Molob Flow & Speed Graphs

**Purpose.** This is the timing brain of Seuzet. It converts a track and a pile of clips into
motion that *carries* — the thing that separates a velocity edit from a slideshow. Every number
here is either measured from the preserved sources or derived from them, and every rule has a
failure mode it prevents.

**Load with:** `playbooks/kinetic-typography.md` (text timing), `playbooks/audio-sfx-and-beat-sync.md`
(the grid this all rides on), `upgrades/motion-core/easing.ts` (executable curves).

**Primary sources (untouched, read them when you need depth):**
- `modules/Gainmotion/shared/reference-skills/kinetic-mograph-master/SKILL.md`
- `modules/Gainmotion/shared/reference-skills/kinetic-mograph-master/references/keyframe-overlapping-physics.md`
- `modules/Gainmotion/shared/reference-skills/kinetic-mograph-master/references/claude-thought-playbook.md`
- `modules/OpenChatCut/src/agent/skills/beat-sync-montage/SKILL.md` + `references/beat-density.md`
- `modules/video-shotcraft/references/music-beat-sync.md`

---

## 1. The one law: velocity never dies at a cut you didn't choose

A slideshow is not "too few effects." It is **velocity collapsing to zero at every boundary**.
Sequential keyframes that each decelerate to a full stop produce the robotic stop-start look that
reads as amateur even when every cut is on a beat.

```
WRONG  ──▶ move A (ease-out to V=0) │ CUT │ move B (ease-in from V=0) ──▶
RIGHT  ──▶ move A ╲___ overlap ___╱ move B ──▶  (V stays > 0 across the seam)
```

Two implementations, same physics:

1. **Layer editors (Alight Motion / After Effects / CapCut)** — a *Ping-Pong Null relay*:
   alternating parent nulls hand off momentum so the camera never rests between moves.
2. **Code (Remotion / GSAP / canvas / WebGL)** — additive delta summation:

```
P_total(t) = P0 + Σ ΔP_i(t)        V_total(t) = Σ V_i(t)
```

Additive deltas mean residual velocity from move *i* blends into the acceleration vector of move
*i+1*. On a direction change this traces a natural inertia arc instead of a 90° corner.

### 1.1 The overlap table (from a real 9.58 s Alight project, 4 objects, 3-tier null chain)

| Move | Null layer | Start → end (ms) | Duration | Overlap with prior | Curve |
|---|---|---|---|---|---|
| 1 | Null 1 | 0 → 1500 | 1500 | — (opening) | `(0.42, 0, 0.356, 1)` |
| 2 | Null 1 Copy | 1039 → 2455 | 1416 | 461 ms — starts at **69%** | `(0.42, 0, 0.439, 1)` |
| 3 | Null 1 Copy 2 | 1955 → 3512 | 1557 | 500 ms — starts at **65%** | `(0.42, 0, 0.580, 1)` |
| 4 | Null 1 Copy | 3270 → 4612 | 1342 | 242 ms — starts at **84%** | `(0.42, 0, 0.403, 1)` |
| 5 | Null 1 Copy 2 | 4296 → 5623 | 1327 | 316 ms — starts at **76%** | `(0.42, 0, 0.498, 1)` |

Result: **0 ms of camera dead air** across 5.6 s. Rules extracted:

- Overlap the next move at **65–84% progress** of the current one (240–500 ms on a 1.3–1.6 s move).
- Below 65% the moves fight; above 84% the handoff is too late and a micro-stall appears.
- Long moves (2 s+) can overlap 500–700 ms; short snaps (<400 ms) overlap by a fixed 80–120 ms
  rather than a percentage, or they become mush.
- Every direction change gets an overlap. Straight-line continuation can share a single null.

### 1.2 When overlap is mandatory vs. forbidden

| Situation | Overlap | Hold / do not overlap |
|---|---|---|
| Camera pans across lyrics/cards | **Yes** | Intentional freeze on a vocal drop |
| Zoom → pan → tilt chains | **Yes** | Deliberate robotic/digital snap step |
| Direction changes / heading shifts | **Yes** (inertia arc) | Mechanical clock ticks |
| Scene-to-scene transition | **Yes** (whip or match cut) | Hard blackout used as punctuation |
| Incoming card / UI element | **Yes** (pull-in before outgoing exits) | Vocal-locked typing slots |
| Dense small text reads | No — gentle micro-drift instead | — |

---

## 2. The curve vocabulary (copy these exact values)

`cubic-bezier(x1, y1, x2, y2)` with control points written as the sources use them:

| Name | Cubic-bezier | Use it for | Feel |
|---|---|---|---|
| `amTail` | `(0.42, 0.0, 0.356, 1.0)` | Move 1, pull-backs, hero entrances | Assertive launch, long braking tail |
| `amMid` | `(0.42, 0.0, 0.439, 1.0)` | Default relay camera tracking | Neutral, continuous |
| `amSym` | `(0.42, 0.0, 0.580, 1.0)` | Balanced S-curve, move 3 of a chain | Symmetric ease-in-out |
| `amSmooth` | `(0.42, 0.0, 0.498, 1.0)` | Gentle settles, continuous drift | Soft, never fully stops |
| `amOut` | `(0.42, 0.0, 0.0, 1.0)` | Snappy pop-in with long deceleration | Fast in, huge tail |
| `whip` | `(0.68, 0.0, 0.280, 1.0)` | Whip-pan / scene transition | Violent mid, smooth ends |
| `slam` | `(0.16, 1.0, 0.30, 1.0)` | Scale slams onto a beat | Instant, overshoot-free |
| `snapBack` | `(0.34, 1.56, 0.64, 1.0)` | Overshoot-and-settle on text/props | 5–8% overshoot, quick settle |
| `linear` | `(0, 0, 1, 1)` | **Only** for continuous loops, marquees, EQ bars | Constant velocity |
| `hold` | step | Freeze frames, typing pauses | Zero motion |

Rules that keep graphs from becoming decoration:

- **Never** use `ease-in-out` defaults from a UI library for camera work; they are too symmetric
  and read as software, not cinematography.
- A ramp that *slows* into a beat needs `amTail`; a ramp that *launches off* a beat needs
  `amOut`. Do not use the same curve on both sides of an impact.
- One overshoot per shot maximum. `snapBack` on every element looks like jelly, not impact.
- In AE, paste the value into the speed graph as influence `33.3% / 66.6%` equivalents, or set
  keyframe interpolation to Bezier and type the handles. In CapCut, use the curve presets and then
  nudge the two handles until the graph matches the table above.
- The curve is only half the motion. **Duration** sets perceived weight: a 6-frame move is a snap,
  a 12-frame move is a gesture, a 24-frame move is a camera.

### 2.1 Velocity ramps on footage (the "velocity edit")

A velocity ramp is not a speed change with a smooth edge. It is a **three-part gesture**:

```
[ pre-roll 2–4 frames @ 0.6–0.9x ] → [ snap 1–2 frames @ 3–6x ] → [ settle 4–8 frames @ 0.5–14x→1x ]
```

- Pre-roll gives the eye a reference speed so the snap reads as acceleration. Without it, the
  snap just looks like a skipped frame.
- The snap must land **on the transient**, not near it. Snap peak within ±1 frame of the hit.
- The settle decays exponentially, never linearly. In CapCut: `1.0 → 0.35 → 0.9 → 1.0` keyframe
  pair with the middle key pulled toward the impact.
- On a 60 fps timeline, a 4-frame snap at 6x covers 24 frames of source in 66 ms. That is the
  sweet spot for a "whoosh through the frame" feel. Beyond 8x it reads as a glitch, which is a
  different effect and must be deliberate.
- Never ramp the *audio* with the video unless the pitch shift is intentional; mute or crossfade
  the source audio under a ramp and let the music carry it.

### 2.2 Beat grid math (do this before choosing a single cut)

```
frames_per_beat = fps * 60 / BPM
frames_per_bar  = frames_per_beat * beats_per_bar      (4 for 4/4)
```

At 60 fps / 128 BPM: beat = 28.125 frames, bar = 112.5 frames. Non-integer beats are normal —
quantize cuts to the **nearest frame**, then carry the sub-frame remainder forward so the grid does
not drift over a 30 s edit. Drift of 0.5 frame per bar becomes a visible 4-frame error by the outro.

Useful landmarks at 120 BPM / 60 fps: 1 beat = 30 frames, 1 bar = 120 frames (2 s), 8 bars = 16 s.
At 140 BPM: beat = 25.714, bar = 102.857. At 90 BPM: beat = 40, bar = 160.

**Half-time and double-time are your friends.** A chorus that feels twice as fast is often the
same BPM cut on eighth notes with the camera moving on quarters. Decide the *felt* rate, then
derive the grid.

---

## 3. Density arcs: the anti-metronome rule

The single most common failure in AI beat edits is **uniform density** — every cut on every beat
for 40 seconds. It is technically perfect and exhausting. The fix is to plan density as a property
of the *whole piece* before picking cut points.

| Section | Density | Cuts per bar | Camera | Text |
|---|---|---|---|---|
| Intro (0–4 s) | Sparse | 0–1 | One slow push-in | One line, late |
| Verse | Medium | 2 | Relay pans, micro-drift | Line-by-line |
| Build | Rising | 2 → 4 | Accelerating pans, tighter | Word clusters |
| Drop / chorus | Dense | 4–8 (peak) | Whips, impacts, pushes | Slam / stagger |
| Bridge / break | Rest | 0–1 | Hold, slow orbit | None or one word |
| Final chorus | Dense+ | 4–8 with 1 held hero shot | Bigger moves than first chorus | Full choreography |
| Outro | Sparse | 0–1 | Pull-out or freeze | Resolve line |

Hard rules from the preserved beat-sync workflow:

1. **Anchors over uniformity.** Pick 3–6 moments that *must* hit a downbeat or section boundary.
   Everything else is filler rhythm between them.
2. **Protect the hook.** The first downbeat hit lands within the first 3 seconds. An edit that
   eases in has wasted its advantage.
3. **Breathe.** At least one held shot per 15 seconds unless the brief explicitly asks for
   relentless pace.
4. **Never cut a strong shot short to satisfy a beat.** If a moment needs four beats, give it four
   and adjust around it.
5. **Density follows the music, not the maximum.** Dense is a choice for a section, not a default.
6. **Motion must be legible.** A cut that lands mid-action with no visible onset reads as an error.
   Cut on motion onset or on a rest, not in the middle of a blur.
7. Report honestly when the material cannot support the requested density.

### 3.1 Anchor selection algorithm (deterministic)

```
1. Detect beats, downbeats, section boundaries (see audio playbook §2).
2. Score every candidate moment by:
     content_impact (0–1)  × 0.5
   + motion_onset   (0–1)  × 0.3
   + section_weight (drop/chorus = 1, verse = 0.6, intro = 0.3) × 0.2
3. Take the top 3–6 non-adjacent candidates as anchors.
4. Fill between anchors using the section's density, snapping each cut to the nearest
   grid subdivision (beat / half-beat / eighth).
5. Insert breathing holds where fill would exceed the density cap.
```

---

## 4. Anticipation → impact → recovery (the Molob hit)

An impact without anticipation is a loud noise. An impact without recovery is a broken render.
The three-part envelope, in frames at 60 fps:

| Phase | Duration | What moves | Curve |
|---|---|---|---|
| Anticipation | 6–10 f before hit | Camera pulls back 2–4%, subject scales to 0.96, text tightens tracking | `amTail` reverse / ease-in |
| Impact | 1–2 f | Scale snap 1.0 → 1.06–1.12, exposure +0.3–0.8 stop, 2–4 px directional shake | `slam` |
| Decay | 3–5 f | Shake amplitude ×0.25 per frame, flash fades, RGB split collapses | exponential decay |
| Recovery | 8–14 f | Everything returns to rest **while already drifting toward the next move** | `amSmooth` |

Implementation notes:

- **Directional shake**, not random. Offset along the impact vector, then perpendicular, with
  decaying amplitude: `offset = A * e^(-t/τ) * sin(2π f t)`, A = 4–10 px, τ = 90–140 ms.
- **Exposure pulse** belongs on an adjustment layer above everything except the final grade, so
  text and background flash together. 1–2 frames at +0.5 stop, then a 6-frame decay.
- **RGB split** peaks at the hit (2–6 px at 1080p, scaled by resolution) and collapses within
  4–6 frames. Do not leave a static chromatic aberration on the whole shot; it reads as a broken
  export.
- **Motion blur**: 180° shutter is the film default; impacts can push to 270–360° for one frame.
  The sources' Alight rigs use 4×–6× shutter for whip sections — that is intentionally smeary and
  must be a *choice*, not a global setting.
- **Recovery is part of the next shot.** Exit motion starts before the recovery finishes (see §1).

### 4.1 Hit menu (pick one per impact, never stack all)

| Hit | Visual | Audio pairing | Best for |
|---|---|---|---|
| Scale slam | 1.12 → 1.0 in 4 f with `snapBack` | Bass drop / sub hit | Title words, cuts to close-up |
| Directional shake | 6–10 px, 3 f decay | Whoosh tail + impact | Camera cuts |
| Flash frame | White 8–12% for 1–2 f | Click / camera shutter | Beat accents |
| RGB split | 4 px, 4 f collapse | Glitch tick | Digital/tech edits |
| Zoom punch | 1.0 → 1.18 → 1.05 | Riser tail | Drop entry |
| Whip blur | Directional blur 20–40 px + 2 f | Whoosh | Scene transitions |
| Freeze + invert | 2 f hold, color invert 60% | Tape stop | Comedic / dramatic punctuation |
| Strobe | 2 f on / 1 f off ×3 | Stutter hat | High-energy chorus only |

---

## 5. Shot-to-shot flow (the part nobody documents)

A cut is a sentence break. Flow means the *next* shot answers the previous one:

- **Match on motion vector.** If the subject exits frame right, the next shot enters from the left
  or continues right — never a dead stop then a fresh left-to-right pan.
- **Match on scale.** Wide → medium → close → detail, or deliberately invert it for a jolt.
  Random scale changes read as stock footage.
- **Match on color temperature.** Cut from a warm shot to a cool shot only at a section change;
  within a section, keep the grade family and let the edit carry the rhythm.
- **Match on eyeline / horizon.** A tilted horizon on one shot and level on the next is a visible
  error unless the tilt is the point.
- **Carry one element across the cut** — a light streak, a hand, a text baseline, a color block.
  This is the "invisible" bridge that makes a hard cut feel like one take.
- **Whip-pan handoff:** outgoing shot blurs in the pan direction for 3–5 f, incoming shot starts
  blurred in the *same* direction and resolves in 4–6 f. The blur must be directional, not gaussian.
- **Match cut:** align a shape or motion path across the cut (circle → moon, hand → wing). Hold
  both sides for 6+ frames so the eye can complete the match.

---

## 6. Building a 15-second velocity edit (worked plan)

Assumptions: 60 fps, 128 BPM (28.125 f/beat, 112.5 f/bar), 9:16, 12 clips, one drop at 7.5 s.

| Time | Beat | Section | Visual | Audio | Curve |
|---|---|---|---|---|---|
| 0.0–0.7 | 0–3 | Cold open | Black, one word appears at 0.4 | Room tone, riser starts | `amOut` |
| 0.7–2.1 | 3–9 | Verse 1 | 3 medium shots, 0.45 s each, relay pan | Kick in, hats | `amMid` |
| 2.1–3.6 | 9–15 | Build | 6 shots, 0.25 s, tightening scale | Snare roll, riser up | `amSym` |
| 3.6–4.3 | 15–18 | Pre-drop | 1 held hero shot, push-in 4%, desaturate 20% | Music drops out 0.3 s before | `amTail` |
| 4.3–4.5 | 18 | **Drop hit** | Flash + shake + scale slam, cut to widest shot | Bass drop + impact | `slam` |
| 4.5–7.5 | 18–32 | Chorus | 8 cuts, whip transitions, RGB ticks on 2 and 4 | Full mix | `whip` |
| 7.5–8.2 | 32–35 | Breath | Hold the best frame, slow orbit, no text | Music thins | `amSmooth` |
| 8.2–11.0 | 35–47 | Chorus 2 | 6 cuts, bigger camera, text slams on syllables | Layer added | `amMid` |
| 11.0–12.0 | 47–51 | Final hit | Big pull-back, title lockup lands on downbeat | Final impact + tail | `amTail` |
| 12.0–15.0 | 51–64 | Outro | Logo hold, grain, fade to black at 14.4 | Reverb tail | `hold` |

Deliverable checks for this edit: 3 anchors (0.4 s word, 4.3 s drop, 11.0 s lockup), one held shot
at 7.5 s, hook within 3 s, no uniform 4-cut bar anywhere.

---

## 7. Anti-slop timing checklist

Reject your own draft if any answer is "no":

- [ ] Every boundary has either an overlap, a deliberate hold, or a hard cut motivated by content.
- [ ] No two consecutive shots move at the same speed in the same direction.
- [ ] At least one section is sparse enough to make the chorus feel fast.
- [ ] The hook lands within 3 s.
- [ ] All impacts are anticipated and recovered.
- [ ] Curves come from the table, not from a UI default.
- [ ] Beat grid drift < 1 frame over the whole piece.
- [ ] One held shot per 15 s.
- [ ] Nothing moves linearly except loops and EQ bars.
- [ ] The last frame is a composed frame, not a fade caught mid-motion.

---

## 8. Executable companion

`upgrades/motion-core/easing.ts` implements every curve above plus:

- `additiveCamera(moves)` — additive delta summation with overlap enforcement.
- `pingPongRig(moves)` — generates the alternating null/keyframe schedule from §1.1.
- `velocityRamp({pre, snap, settle})` — the three-part footage ramp.
- `impactEnvelope()` — anticipation/impact/decay/recovery as a single time function.
- `beatGrid(bpm, fps, offset)` — non-drifting quantizer.

Use it in Remotion, GSAP, canvas, or transpile the math into Expressions for AE. The numbers are
the contract; the implementation language is not.
