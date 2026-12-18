# Seuzet Upgrades — non-destructive enhancement layer

Every source module in `modules/` is preserved **exactly** as cloned. Nothing here edits, moves,
renames or deletes a source file. This directory adds a layer *on top*: better numbers, better
defaults, missing primitives, and executable tooling for the places where the upstream material is
thin, generic or stops at "looks good".

## Why this exists

The 26 repositories are strong but uneven. Some describe taste without numbers ("smooth",
"cinematic"); some ship a renderer with no motion vocabulary; some have presets that are
technically correct and emotionally flat. The rule is: **never rewrite the source, upgrade beside
it.** Each upgrade below names the module it improves and what specifically it adds.

## Inventory

| Upgrade | Improves (module, untouched) | What it adds |
|---|---|---|
| `motion-core/easing.ts` | Gainmotion physics, OpenChatCut density, editor-pro-max timing | Executable curve table, additive camera summation, Ping-Pong schedule generator, velocity ramps, impact envelope, non-drifting beat grid |
| `motion-core/camera.ts` | Gainmotion 3D camera skills, openmotion, vibe-motion 3D renders | Pose algebra, handheld drift, shake decks, parallax coefficients, dolly zoom, orbit, camera-space type |
| `motion-core/typography.ts` | Gainmotion lyric skills, frontend-design-pro canvas typography, iart lower-thirds | Stagger math, safe areas, reading-speed validator, tracking curves, entrance/exit presets |
| `motion-core/impact-kit.tsx` | Every preset that "punches" without anticipation or recovery | Ready impact components: flash, shake, RGB split, scale punch, whip blur |
| `ffmpeg/looks.sh` | ffmpeg-skill (correct but plain), video-shotcraft grade notes | Halation, grain, chromatic aberration, whip blur, filmic grade, velocity ramp — as verified CLI recipes |
| `qa/contact_sheet.py` | Gainmotion QA script (numpy-dependent), ffmpeg-skill look | Dependency-free 2 fps/12 fps sheets with tile math and center crops |
| `qa/metrics.py` | The same QA script | Dependency-free near-static %, mean diff, jerk on full frame and center crop |
| `after-effects/seuzet-impact-suite.jsx` | adobe-agent-skills (broad but generic expressions) | ES3-safe rig builder, impact keyframer, shake/split/wiggle expressions, text stagger |
| `absentmotion/absproj_builder.py` | AbsentMotion (format + app, few authoring examples) | Deterministic Alight-compatible scene XML generator using the real fixture schema |
| `capcut/draft_keyframes.md` | capcut-mcp (tool calls), video-shotcraft export (structure) | Speed-curve and keyframe recipes with µs math and lane packing |
| `module-upgrades/*.md` | Named weak spots in 6 modules | Concrete upgraded specs: timing, choreography, typography, VFX, QA |

## How to use an upgrade

1. Read the source file first. The upgrade is not a replacement and assumes you know the original.
2. Copy or import the upgrade into your project (they have no runtime dependency on `modules/`).
3. Keep the module path in your manifest so provenance survives (see `MERGE_MANIFEST.md`).
4. If an upgrade contradicts a source, the source wins for **behavior**, the upgrade wins for
   **numbers you can test**. Document the choice.

## Compatibility

- `motion-core/*.ts` — framework-agnostic TypeScript, no dependencies. Works in Remotion, Next,
  Vite, Node (with a bundler), and transpiles cleanly to ES5 for AE ExtendScript if you strip types.
- `motion-core/impact-kit.tsx` — React 18+ peer dependency only.
- `ffmpeg/looks.sh` — POSIX shell + FFmpeg 6.1+ (tested on FFmpeg 9.1).
- `qa/*.py` — Python 3.10+, standard library only.
- `after-effects/*.jsx` — ES3 ExtendScript, AE 2020+.
- `absentmotion/*.py` — Python 3.10+, standard library only.

## Verification

Every executable upgrade was syntax-checked and, where FFmpeg is involved, run against a generated
test clip before being listed here. See each file's header for its exact contract and limitations.
