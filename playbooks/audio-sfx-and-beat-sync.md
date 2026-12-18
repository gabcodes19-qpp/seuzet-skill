# Audio, SFX & Beat Sync

**Purpose.** Make the picture answer to the sound. This playbook covers measurement, section
mapping, SFX placement, mixing/loudness, and the exact contracts the preserved audio/FFmpeg skills
expect, so an agent can go from a raw track to a beat-locked, delivery-legal mix.

**Load with:** `playbooks/molob-flow-and-graphs.md` (density arcs), `upgrades/audio/beatgrid.py`.

**Primary sources:**
- `modules/OpenChatCut/src/agent/skills/music-intelligence/SKILL.md` (BPM, downbeats, sections, plan/apply contract)
- `modules/OpenChatCut/src/agent/skills/beat-sync-montage/SKILL.md` + `references/beat-density.md`, `references/shot-fitness.md`
- `modules/audio-production-skill/SKILL.md` + `README.md` (EBU R128, ducking, stems, automix)
- `modules/ffmpeg-skill/SKILL.md` + `references/` (`loudness`, `silence`, `sync`, `mix`)
- `modules/video-shotcraft/references/sound-design.md`, `references/sfx-sourcing.md`, `music-beat-sync.md`
- `modules/AGI-Super-Team/skills/lyrics-video-sync/SKILL.md` (audio segmentation + mix)

---

## 1. Measure before you cut

Never trust a filename, a BPM website, or your ear for the grid. Measure:

```
ffprobe -v error -show_entries format=duration,bit_rate -show_entries stream=codec_name,
sample_rate,channels,channel_layout -of json TRACK
ffmpeg -i TRACK -af ebur128=peak=true -f null -          # integrated LUFS + true peak
ffmpeg -i TRACK -af silencedetect=n=-40dB:d=0.3 -f null - # gaps / breaths
```

Then derive:

- **BPM** (with confidence), **meter**, **beat phase offset** (the time of beat 1).
- **Downbeats** (bar starts) — not the same as beats.
- **Sections** with energy: intro / verse / build / drop / chorus / bridge / outro.
- **Transient onsets** (kick, snare, hat, vocal consonant) with ±1 frame accuracy.
- **Loudness curve** over time (short-term LUFS), for ducking and impact planning.

**Verification:** tap the grid against 8 bars of the track. If a click drifts by a frame by bar 8,
your BPM is wrong (or the track is not constant-tempo; then use beat markers, not a grid).

### 1.1 Beat grid that doesn't drift

```
fpb  = fps * 60 / bpm
t_i  = offset + i * fpb / fps
frame_i = round(t_i * fps)
carry = t_i * fps - frame_i          # carry the remainder into the next calculation
```

Keep the carry; do not recompute from `frame_i`. Quantizing each beat independently from a rounded
value compounds error. Over 64 bars, a 0.4-frame-per-bar error becomes 25 frames.

### 1.2 Tempo edge cases

- **Half/double time:** a 70 BPM trap track often analyzes at 140. Cut on the *felt* pulse. If the
  chorus hits on every 2 beats at 140, that is a 70 BPM cut with eighth-note fills.
- **Swing:** grid on the straight beat, place fills at 55–62% of the subdivision.
- **Tempo changes:** detect section boundaries and rebuild the grid per section. Do not stretch a
  single grid across a ritardando.
- **Rubato / live drums:** use transient markers, not a metronome.

---

## 2. Section mapping (picture follows structure)

| Section | Musical cue | Picture behavior | SFX |
|---|---|---|---|
| Intro | filtered, sparse | 1 shot, slow push, type late | Room tone, riser start |
| Verse | kick + bass established | Medium cuts, relay pans | Hats, subtle whooshes |
| Build | snare roll, filter open, riser | Accelerating cuts, tightening scale | Riser, reverse cymbal, snare build |
| Pre-drop | 0.3–0.8 s of near-silence or a held note | Hold the hero shot, desaturate | Drop-out, breath, tape stop |
| Drop | full mix, sub | Widest shot + biggest hit, dense cuts | Bass drop, impact, sub boom |
| Chorus | full mix, vocal hook | Dense, whips, type slams | Whooshes, clicks, vocal chops |
| Bridge | strip back | Hold, slow orbit, negative space | Reverb tail, vinyl noise |
| Final | layer added, key change | Biggest camera move | Final impact + long tail |
| Outro | decay | Logo/freeze, fade | Reverb, room tone out |

**The pre-drop silence is the most valuable 0.5 s in the edit.** Cutting picture during it wastes
the drop. Hold, then hit.

---

## 3. SFX palette and placement

### 3.1 The seven essential SFX

| SFX | Length | Placement | Level |
|---|---|---|---|
| Whoosh | 0.3–0.8 s | 1–3 f **before** the visual move, tail through it | −18 to −12 dBFS |
| Riser | 2–8 s | Ends exactly on the drop/hit | −22 → −12 dB ramp |
| Impact / boom | 0.4–1.2 s | Frame 0 of the hit | −12 to −6 dBFS |
| Sub drop | 1–3 s | Starts on the drop | −14 dBFS, high-pass at 30 Hz |
| Click / tick | 20–60 ms | On type slams, small cuts | −24 to −18 dBFS |
| Glitch / tape stop | 0.2–0.6 s | Transitions, stutters | −20 dBFS |
| Room tone / texture | loop | Under holds, bridges | −36 to −30 dBFS |

### 3.2 The 2-frame rule

**Audio leads picture.** Perceptually, a sound that starts 1–2 frames *before* its visual lands
feels tighter than one that starts with it. Place whooshes and risers 2 frames early; place
impacts on the exact frame (or 1 frame early for a heavier feel). Never place sound late.

### 3.3 Density matching

- One SFX per cut maximum in dense sections; two sounds on one cut is a collision, not emphasis.
- Layer for size, not for count: impact = sub (30–80 Hz) + body (200–800 Hz) + crack (2–5 kHz).
  Three layers on one hit is correct; three different hits on one cut is noise.
- Alternate whoosh pitches (up/down) so consecutive transitions do not sound identical.
- **Silence is an SFX.** Remove all sound for 0.2–0.5 s before a major hit; the absence does more
  than any riser.

---

## 4. Mixing: the delivery chain

Order: **clean → balance → dynamics → EQ → space → loudness → verify**.

### 4.1 Targets

| Delivery | Integrated | True peak | Notes |
|---|---|---|---|
| TikTok / Reels / Shorts | −14 LUFS | ≤ −1.0 dBTP | Platform normalizes up/down |
| YouTube | −14 LUFS | ≤ −1.0 dBTP | −13 to −15 acceptable |
| Spotify / streaming audio | −14 LUFS | ≤ −1.0 dBTP | −1 dBTP is a hard ceiling |
| Apple Music | −16 LUFS | ≤ −1.0 dBTP | |
| Broadcast EBU R128 | −23 LUFS | ≤ −1.0 dBTP | ±1 LU tolerance |
| Broadcast ATSC A/85 | −24 LKFS | ≤ −2.0 dBTP | US |
| Cinema / festival DCP | −27 to −20 LUFS | ≤ −3 dBTP | Leave headroom |

Measure with `ebur128=peak=true`, not with a peak meter alone. A mix at −14 LUFS with +1.8 dBTP
true peak will clip on every consumer DAC.

### 4.2 Music vs. voice

- Duck music **−6 to −12 dB** under voice, with 120–250 ms attack and 300–600 ms release.
- Sidechain-style ducking is better than static automation for long passages; static is better for
  short stings.
- Carve a 2–4 dB dip at 1–4 kHz in the music rather than turning it down globally; preserves
  energy while making dialogue intelligible.
- Voice: high-pass 80–100 Hz, de-ess 6–9 kHz if sibilant, gentle 2–4 kHz presence, compressor
  3:1 with 3–6 dB gain reduction, then limiter.

### 4.3 Loudness normalization (exact commands)

```
# Two-pass loudnorm (preferred for files)
ffmpeg -i in.wav -af loudnorm=I=-14:TP=-1.0:LRA=11:print_format=json -f null -
ffmpeg -i in.wav -af loudnorm=I=-14:TP=-1.0:LRA=11:measured_I=...:measured_TP=...:measured_LRA=...:measured_thresh=...:offset=... -ar 48000 out.wav

# Verification
ffmpeg -i out.wav -af ebur128=peak=true -f null -
```

The `audio-production-skill` wraps this as typed operations (`NORMALIZE`, `LOUDNESS_SET`,
`DUCK`, `AUTOMIX`, `STEMS`, `MATCH_REFERENCE`). It has **no defaults for production values** —
you supply `target_lufs`, `true_peak_db`, tolerance, window and max gain rate. Use it when you need
validated outputs and provenance; use raw FFmpeg when you need a one-off.

### 4.4 Stems and automix

- Deliver stems (dialogue / music / effects) at programme length, summing exactly to the mix.
- `AUTOMIX` for multi-mic recordings: inputs that carry no sound stay down while total gain stays
  constant. Needs `window_ms` and `max_gain_rate_db_per_s`.
- Never normalize stems independently after the mix is approved; it breaks the sum.

---

## 5. Beat-sync QA

- [ ] BPM verified by tapping 8 bars; grid drift < 1 frame over the piece.
- [ ] Section map matches the audible structure (drop, chorus, bridge).
- [ ] Hook hit within 3 s.
- [ ] Density varies by section; no uniform cut rate for > 4 bars.
- [ ] One held shot per 15 s.
- [ ] Every impact has 2-frame-early SFX and a visual hit on the same frame.
- [ ] No SFX collisions (two sounds on one cut).
- [ ] Pre-drop has 0.2–0.5 s of silence or near-silence.
- [ ] Music ducked under voice, intelligibility check at phone speaker level.
- [ ] Integrated loudness on target ±1 LU; true peak ≤ −1 dBTP.
- [ ] No clipping, no DC offset, no abrupt cut at the end (fade 150–400 ms).
- [ ] Audio and video durations match within 1 frame; no drift over long exports.

---

## 6. Engine routing for audio

| Need | Use | Exact entry |
|---|---|---|
| Measure BPM/sections | OpenChatCut music-intelligence | `modules/OpenChatCut/src/agent/skills/music-intelligence/SKILL.md` |
| Plan cuts to music | `music_edit_plan` contract | same file, §Plan |
| Loudness / duck / stems | audio-production-skill | `modules/audio-production-skill/SKILL.md` |
| One-off FFmpeg mix | ffmpeg-skill | `modules/ffmpeg-skill/SKILL.md` (`loudness`, `mix`, `sync`) |
| SFX sourcing + design | video-shotcraft | `modules/video-shotcraft/references/sound-design.md`, `sfx-sourcing.md` |
| Lyric audio segmentation | AGI Super Team | `modules/AGI-Super-Team/skills/lyrics-video-sync/SKILL.md` |
| Generated score | Mort1d motion-graphics | `modules/motion-graphics-skills/skills/motion-graphics/SKILL.md` |
| Music generation | OpenMontage | `modules/OpenMontage/.agents/skills/music/SKILL.md` |
