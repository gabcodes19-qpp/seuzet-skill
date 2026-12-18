# Upgrade: capcut-ai-editor (SmartCut) — from fixed 1 s heuristic to adaptive, beat-aware cutting

**Source (untouched):** `modules/capcut-ai-editor/README.md` + `src/`.

**What the source does well:** reads CapCut's auto-captions to find speech, removes gaps > 1 s,
keeps the last take of a repeated phrase, works offline with no API key.

**The gap:** a fixed 1 s threshold is wrong in both directions. Fast banter has 0.7 s gaps that are
*not* dead air; slow narration has 1.2 s pauses that are *intentional*. Deleting either changes the
performance. And the final cut still has to breathe with the music.

## Adaptive silence policy

Classify each gap by both duration and context:

| Gap | Context | Action |
|---|---|---|
| < 0.45 s | any | keep (breath, consonant, natural rhythm) |
| 0.45–0.9 s | mid-sentence | keep |
| 0.45–0.9 s | sentence end | shorten to 0.35 s |
| 0.9–1.6 s | sentence end | shorten to 0.5 s |
| 0.9–1.6 s | paragraph end | shorten to 0.8 s (or keep if it is a beat) |
| > 1.6 s | any | cut to 0.4 s unless a visual beat lands there |
| any | immediately before a music drop | keep — silence is the setup |

Sentence boundaries come from punctuation in the caption text plus a prosody check (pitch fall +
energy decay). Do not trust punctuation alone; ASR punctuation is unreliable.

## Retake detection that does not eat the good take

The source keeps the last take. That is usually right, but not when the last take is a stumble.
Score each take on:

1. **Completeness** — does it contain the sentence's final content words?
2. **Fluency** — words-per-second within 20% of the speaker's median.
3. **Energy** — ends with a falling contour, not a rising/questioning one.
4. **Overlap** — shares ≥70% of content words with the previous take.

Keep the highest-scoring complete take; discard earlier ones only when overlap ≥70%. Log every
discarded range with timestamps so the user can restore it in one click.

## Beat-aware assembly

After the cut list exists:

- Detect BPM and downbeats (see `playbooks/audio-sfx-and-beat-sync.md` §1).
- Snap *section* boundaries (not every cut) to the nearest downbeat within ±4 frames.
- Keep at least one full sentence uncut per 20 s; a talking-head edit that never rests is
  exhausting.
- Add 150–300 ms of room tone under every cut so the joins are not audible as hard splices.

## QA

- [ ] No cut inside a word, breath or laugh.
- [ ] Total duration reduction reported (and per-gap reasons).
- [ ] Restored-take list available.
- [ ] Room tone under joins; no click at any splice (check waveform at 1:100 zoom).
- [ ] Sync intact after cut (audio and video both trimmed; no drift).
- [ ] Section boundaries within ±4 frames of a downbeat.
