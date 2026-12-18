#!/usr/bin/env bash
# Seuzet upgrades / ffmpeg / looks.sh
# ---------------------------------------------------------------------------
# Verified CLI look recipes for FFmpeg 6.1+ (tested on 9.1).
# Each recipe is a single pass, keeps the audio stream untouched, and writes
# faststart H.264. These are the "texture" layer that the plain ffmpeg-skill
# deliberately leaves to a calling agent.
#
# Usage:
#   looks.sh halation  -i in.mp4 -o out.mp4 [--amount 0.35] [--radius 18]
#   looks.sh grain     -i in.mp4 -o out.mp4 [--amount 8]
#   looks.sh ca        -i in.mp4 -o out.mp4 [--px 2]
#   looks.sh grade     -i in.mp4 -o out.mp4 [--contrast medium] [--sat 0.94]
#   looks.sh whip      -i in.mp4 -o out.mp4 [--px 24]
#   looks.sh ramp      -i in.mp4 -o out.mp4 --at 2.0 [--fast 3] [--slow 0.5] [--hold 0.10] [--pre 0.25] [--post 0.30]
#   looks.sh film      -i in.mp4 -o out.mp4 [--amount 0.3] [--grain 7]
#   looks.sh lut       -i in.mp4 -o out.mp4 --cube look.cube
#   looks.sh probe     -i in.mp4
#
# Never overwrites the input: if -o equals -i the script refuses.
set -euo pipefail

die() { printf 'looks.sh: %s\n' "$1" >&2; exit 2; }
need() { command -v "$1" >/dev/null 2>&1 || die "missing dependency: $1"; }

# atempo accepts 0.5..2.0 only; chain factors outside that range.
atempo_chain() {
  awk -v f="$1" 'BEGIN{
    while (f > 2.0) { printf "atempo=2.0,"; f /= 2.0 }
    while (f < 0.5) { printf "atempo=0.5,"; f /= 0.5 }
    printf "atempo=%.6f", f
  }'
}

need ffmpeg
need ffprobe

CMD="${1:-}"; shift || true

IN=""; OUT=""
AMOUNT=""; RADIUS=""; PX=""; CRF="18"; PRESET="medium"
CONTRAST="medium_contrast"; SAT="0.94"
AT="2.0"; FAST="3"; SLOW="0.5"; HOLD="0.10"; PRE="0.25"; POST="0.30"; FPS="0"
CUBE=""

while [ $# -gt 0 ]; do
  case "$1" in
    -i|--input) IN="$2"; shift 2 ;;
    -o|--output) OUT="$2"; shift 2 ;;
    --amount) AMOUNT="$2"; shift 2 ;;
    --radius) RADIUS="$2"; shift 2 ;;
    --px) PX="$2"; shift 2 ;;
    --crf) CRF="$2"; shift 2 ;;
    --preset) PRESET="$2"; shift 2 ;;
    --contrast) CONTRAST="$2"; shift 2 ;;
    --sat) SAT="$2"; shift 2 ;;
    --at) AT="$2"; shift 2 ;;
    --fast) FAST="$2"; shift 2 ;;
    --slow) SLOW="$2"; shift 2 ;;
    --hold) HOLD="$2"; shift 2 ;;
    --pre) PRE="$2"; shift 2 ;;
    --post) POST="$2"; shift 2 ;;
    --fps) FPS="$2"; shift 2 ;;
    --cube) CUBE="$2"; shift 2 ;;
    *) die "unknown argument: $1" ;;
  esac
done

[ -n "$IN" ] || die "missing -i input"

if [ "$CMD" = "probe" ]; then
  exec ffprobe -v error \
    -show_entries format=duration,size,bit_rate,format_name \
    -show_entries stream=index,codec_type,codec_name,width,height,r_frame_rate,avg_frame_rate,pix_fmt,color_space,color_transfer,color_primaries,sample_rate,channels,nb_frames \
    -of json "$IN"
fi

[ -n "$OUT" ] || die "missing -o output"
[ "$(cd "$(dirname "$IN")" && pwd)/$(basename "$IN")" != "$(cd "$(dirname "$OUT")" 2>/dev/null && pwd)/$(basename "$OUT")" ] \
  || die "refusing to overwrite the input; write to a new file"

ENC=(-c:v libx264 -preset "$PRESET" -crf "$CRF" -pix_fmt yuv420p -movflags +faststart -c:a copy)
ENC_NOA=(-c:v libx264 -preset "$PRESET" -crf "$CRF" -pix_fmt yuv420p -movflags +faststart -an)

case "$CMD" in
  halation)
    # Warm highlight bleed: threshold, tint orange-red, blur, screen back.
    # amount 0.2–0.4, radius 12–40 px at 1080p.
    AMOUNT="${AMOUNT:-0.35}"; RADIUS="${RADIUS:-18}"
    FILTER="[0:v]split=2[base][hl];\
[hl]lutrgb=r='if(gt(val,190),val,0)':g='if(gt(val,190),val*0.55,0)':b='if(gt(val,190),val*0.3,0)',\
gblur=sigma=${RADIUS}[glow];\
[base][glow]blend=all_mode=screen:all_opacity=${AMOUNT},format=yuv420p"
    ffmpeg -hide_banner -loglevel error -y -i "$IN" -filter_complex "$FILTER" "${ENC[@]}" "$OUT"
    ;;

  grain)
    # Animated grain at final resolution. amount 4–12 (8 is 35 mm-ish).
    AMOUNT="${AMOUNT:-8}"
    ffmpeg -hide_banner -loglevel error -y -i "$IN" \
      -vf "noise=alls=${AMOUNT}:allf=t+u,format=yuv420p" "${ENC[@]}" "$OUT"
    ;;

  ca)
    # Chromatic aberration. 1–2 px is lens character, 4–6 px is an impact.
    PX="${PX:-2}"
    ffmpeg -hide_banner -loglevel error -y -i "$IN" \
      -vf "rgbashift=rh=${PX}:bh=-${PX},format=yuv420p" "${ENC[@]}" "$OUT"
    ;;

  grade)
    # Filmic contrast + slight desat + subtle vignette. Never a per-clip LUT.
    ffmpeg -hide_banner -loglevel error -y -i "$IN" \
      -vf "curves=preset=${CONTRAST},eq=saturation=${SAT}:contrast=1.02,vignette=PI/5,format=yuv420p" \
      "${ENC[@]}" "$OUT"
    ;;

  whip)
    # Directional smear (horizontal). Pair with a matching pan in the edit.
    PX="${PX:-24}"
    ffmpeg -hide_banner -loglevel error -y -i "$IN" \
      -vf "avgblur=sizeX=${PX}:sizeY=1,format=yuv420p" "${ENC[@]}" "$OUT"
    ;;

  ramp)
    # Impact velocity ramp in five segments around --at:
    #   A normal | B fast (accelerate in) | C slow (hold the hit) | D fast (whip out) | E normal
    # Picture and sound are retimed by the SAME factor per segment, so sync survives.
    # Output duration changes; that is the point of a ramp.
    DUR=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$IN")
    HAS_AUDIO=$(ffprobe -v error -select_streams a -show_entries stream=index -of csv=p=0 "$IN" | head -n 1)
    RATE="$FPS"
    if [ "$RATE" = "0" ]; then
      RATE=$(ffprobe -v error -select_streams v:0 -show_entries stream=avg_frame_rate -of csv=p=0 "$IN")
      case "$RATE" in ""|"0/0"|"0") RATE=$(ffprobe -v error -select_streams v:0 -show_entries stream=r_frame_rate -of csv=p=0 "$IN") ;; esac
      case "$RATE" in ""|"0/0"|"0") RATE=30 ;; esac
    fi

    SEGS=$(awk -v dur="$DUR" -v at="$AT" -v pre="$PRE" -v post="$POST" -v hold="$HOLD" \
                -v fast="$FAST" -v slow="$SLOW" 'BEGIN{
      if (fast <= 0 || slow <= 0) { print "ERR speed must be > 0"; exit 1 }
      a = at - pre;                      # fast begins
      b = at - hold;                     # hold begins
      c = at + hold;                     # hold ends
      d = at + post;                     # fast ends
      if (a < 0) { a = 0 }
      if (d > dur) { d = dur }
      if (b <= a) { b = a + 0.001 }
      if (c <= b) { c = b + 0.001 }
      if (d <= c) { d = c + 0.001 }
      if (a >= b || d > dur) { print "ERR window does not fit inside the clip"; exit 1 }
      printf "0 %.6f 1\n%.6f %.6f %s\n%.6f %.6f %s\n%.6f %.6f %s\n%.6f %.6f 1\n",
             a, a, b, fast, b, c, slow, c, d, fast, d, dur
    }') || true

    case "$SEGS" in
      ERR*) die "ramp: ${SEGS#ERR }" ;;
      "") die "ramp: could not compute segments" ;;
    esac

    FC=""; LABELS=""; I=0
    while read -r s e sp; do
      [ -n "$s" ] || continue
      SKIP=$(awk -v s="$s" -v e="$e" 'BEGIN{ print (e - s > 0.0005) ? 0 : 1 }')
      [ "$SKIP" = "1" ] && continue
      I=$((I + 1))
      FC="${FC}[0:v]trim=start=${s}:end=${e},setpts=(PTS-STARTPTS)/${sp}[v${I}];"
      LABELS="${LABELS}[v${I}]"
      if [ -n "$HAS_AUDIO" ]; then
        CHAIN=$(atempo_chain "$sp")
        FC="${FC}[0:a]atrim=start=${s}:end=${e},asetpts=PTS-STARTPTS,${CHAIN}[a${I}];"
        LABELS="${LABELS}[a${I}]"
      fi
    done <<EOF
$SEGS
EOF

    if [ -n "$HAS_AUDIO" ]; then
      FC="${FC}${LABELS}concat=n=${I}:v=1:a=1[vcat][acat];"
    else
      FC="${FC}${LABELS}concat=n=${I}:v=1:a=0[vcat];"
    fi
    if [ "$FPS" != "0" ]; then
      FC="${FC}[vcat]fps=${FPS},format=yuv420p[vout]"
    else
      FC="${FC}[vcat]fps=${RATE},format=yuv420p[vout]"
    fi

    if [ -n "$HAS_AUDIO" ]; then
      ffmpeg -hide_banner -loglevel error -y -i "$IN" -filter_complex "$FC" \
        -map "[vout]" -map "[acat]" -c:v libx264 -preset "$PRESET" -crf "$CRF" \
        -pix_fmt yuv420p -movflags +faststart -c:a aac -b:a 192k -shortest "$OUT"
    else
      ffmpeg -hide_banner -loglevel error -y -i "$IN" -filter_complex "$FC" \
        -map "[vout]" -c:v libx264 -preset "$PRESET" -crf "$CRF" \
        -pix_fmt yuv420p -movflags +faststart -an "$OUT"
    fi
    ;;

  lut)
    [ -n "$CUBE" ] || die "missing --cube for lut"
    [ -f "$CUBE" ] || die "cube not found: $CUBE"
    ffmpeg -hide_banner -loglevel error -y -i "$IN" \
      -vf "lut3d=file='${CUBE}',format=yuv420p" "${ENC[@]}" "$OUT"
    ;;

  film)
    # Combined 35 mm pass: halation + filmic curve + grain + vignette.
    AMOUNT="${AMOUNT:-0.3}"; RADIUS="${RADIUS:-22}"; GRAIN="${GRAIN:-7}"
    FILTER="[0:v]split=2[base][hl];\
[hl]lutrgb=r='if(gt(val,190),val,0)':g='if(gt(val,190),val*0.55,0)':b='if(gt(val,190),val*0.3,0)',gblur=sigma=${RADIUS}[glow];\
[base][glow]blend=all_mode=screen:all_opacity=${AMOUNT},\
noise=alls=${GRAIN}:allf=t+u,curves=preset=${CONTRAST},eq=saturation=${SAT},vignette=PI/5,format=yuv420p"
    ffmpeg -hide_banner -loglevel error -y -i "$IN" -filter_complex "$FILTER" "${ENC[@]}" "$OUT"
    ;;

  *)
    die "unknown command: $CMD (try: halation grain ca grade whip ramp lut film probe)"
    ;;
esac

printf 'wrote %s\n' "$OUT"
ffprobe -v error -show_entries format=duration -show_entries stream=codec_name,width,height,avg_frame_rate -of csv=p=0 "$OUT" \
  | tr '\n' ' '
printf '\n'
