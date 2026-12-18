/**
 * Seuzet motion-core / typography.ts
 * ---------------------------------------------------------------------------
 * Layout, stagger and readability math for kinetic typography.
 * Extracted/upgraded from:
 *  - modules/Gainmotion/skills/motion-text + lyric skills (per-word choreography)
 *  - modules/frontend-design-pro/catalog/canvas-typography (DPR, variable axes)
 *  - modules/motion-skills/skills/lower-thirds (safe placement)
 *  - playbooks/kinetic-typography.md (numbers)
 *
 * No dependencies. Sizes in CSS px at the given canvas; times in seconds.
 */

export type Canvas = { w: number; h: number };
export type Platform = "tiktok" | "reels" | "shorts" | "youtube" | "square" | "cinema";

export const CANVASES: Record<Platform, Canvas> = {
  tiktok: { w: 1080, h: 1920 },
  reels: { w: 1080, h: 1920 },
  shorts: { w: 1080, h: 1920 },
  youtube: { w: 1920, h: 1080 },
  square: { w: 1080, h: 1080 },
  cinema: { w: 2048, h: 858 },
};

/**
 * Safe areas. Vertical platforms reserve the bottom ~15% for UI and the top
 * ~8% for the header; keep copy inside the center-safe band.
 */
export function safeArea(p: Platform, canvas = CANVASES[p]) {
  const marginX = Math.round(canvas.w * 0.08);
  const top = Math.round(canvas.h * 0.08);
  const bottomReserved = p === "tiktok" || p === "reels" || p === "shorts"
    ? Math.round(canvas.h * 0.15)
    : Math.round(canvas.h * 0.05);
  return {
    left: marginX,
    right: canvas.w - marginX,
    top,
    bottom: canvas.h - bottomReserved,
    width: canvas.w - marginX * 2,
    height: canvas.h - top - bottomReserved,
  };
}

/** Cap height from font size, given a font's cap ratio (0.68–0.75 typical). */
export const capHeight = (fontSize: number, ratio = 0.7) => fontSize * ratio;
export const fontSizeForCapHeight = (cap: number, ratio = 0.7) => cap / ratio;

/** Minimum legible cap height on a phone at the given canvas width. */
export function minCapHeight(canvasWidth: number): number {
  // 28 px at 1080 wide, scaled linearly
  return Math.round(28 * (canvasWidth / 1080));
}

/* ----------------------------------------------------------------- stagger */

export type StaggerMode = "linear" | "accelerating" | "decelerating";

/**
 * Per-unit delays across a total window T (seconds).
 *  - linear: even
 *  - accelerating (exp 1.35): starts slow, ends fast — whip feel
 *  - decelerating: front-loaded — settle feel
 */
export function staggerDelays(n: number, T: number, mode: StaggerMode = "linear"): number[] {
  if (n <= 1) return [0];
  return Array.from({ length: n }, (_, i) => {
    const x = i / (n - 1);
    if (mode === "accelerating") return T * Math.pow(x, 1.35);
    if (mode === "decelerating") return T * (1 - Math.pow(1 - x, 2));
    return T * x;
  });
}

/** Practical stagger window for a word of n letters (seconds). */
export function letterStaggerWindow(n: number): number {
  return Math.min(0.26, Math.max(0.08, n * 0.022));
}

/** Practical stagger window for a line of n words (seconds). */
export function wordStaggerWindow(n: number): number {
  return Math.min(0.5, Math.max(0.12, n * 0.075));
}

/* -------------------------------------------------------------- entrances */

export type Entrance = "riseFade" | "maskWipe" | "scaleSlam" | "trackingIn" | "blurIn" | "cutIn" | "drawOn";
export type Exit = "riseOut" | "maskOut" | "scaleOut" | "trackingOut" | "blurOut" | "cutOut";

export interface TextPhase {
  opacity: number;
  y: number;
  scale: number;
  blur: number;
  /** 0..1 mask progress */
  mask: number;
  /** em units */
  tracking: number;
}

/**
 * Enter → Live → Exit as one function of local time.
 * `inDur`, `hold`, `outDur` in seconds; `t` is local time from the line's start.
 */
export function textPhases(
  t: number,
  opts: { inDur: number; hold: number; outDur: number; entrance: Entrance; exit: Exit; drift?: boolean },
): TextPhase {
  const { inDur, hold, outDur, entrance, exit } = opts;
  const liveStart = inDur;
  const outStart = inDur + hold;

  const base: TextPhase = { opacity: 1, y: 0, scale: 1, blur: 0, mask: 1, tracking: 0 };

  if (t < liveStart) {
    const k = Math.max(0, t / Math.max(1e-6, inDur));
    const e = easeOut(k);
    switch (entrance) {
      case "riseFade": return { ...base, opacity: e, y: 18 * (1 - e), blur: 6 * (1 - e) };
      case "maskWipe": return { ...base, opacity: 1, mask: e };
      case "scaleSlam": return { ...base, opacity: Math.min(1, k * 3), scale: 1.18 - 0.18 * e, blur: 3 * (1 - e) };
      case "trackingIn": return { ...base, opacity: e, tracking: 0.3 * (1 - e) };
      case "blurIn": return { ...base, opacity: e, blur: 12 * (1 - e) };
      case "cutIn": return { ...base };
      case "drawOn": return { ...base, mask: e };
    }
  }

  if (t < outStart) {
    const d = opts.drift ? Math.sin(t * 2 * Math.PI * 0.25) * 1.2 : 0;
    return { ...base, y: d };
  }

  const k = Math.min(1, (t - outStart) / Math.max(1e-6, outDur));
  const e = easeIn(k);
  switch (exit) {
    case "riseOut": return { ...base, opacity: 1 - e, y: -10 * e, blur: 4 * e };
    case "maskOut": return { ...base, mask: 1 - e };
    case "scaleOut": return { ...base, opacity: 1 - e, scale: 0.96 - 0.02 * e };
    case "trackingOut": return { ...base, opacity: 1 - e, tracking: 0.12 * e };
    case "blurOut": return { ...base, opacity: 1 - e, blur: 6 * e };
    case "cutOut": return { ...base, opacity: 0 };
  }
}

const easeOut = (t: number) => 1 - Math.pow(1 - t, 3);
const easeIn = (t: number) => t * t;

/* ------------------------------------------------------------ readability */

export interface ReadabilityInput {
  text: string;
  /** seconds on screen */
  duration: number;
  canvasWidth: number;
  fontSize: number;
  capRatio?: number;
  contrastRatio?: number;
}

export interface ReadabilityResult {
  ok: boolean;
  charsPerSecond: number;
  capPx: number;
  problems: string[];
}

/**
 * The four numbers that decide whether type survives the export.
 * Thresholds from playbooks/kinetic-typography.md §6.
 */
export function checkReadability(i: ReadabilityInput): ReadabilityResult {
  const problems: string[] = [];
  const chars = i.text.replace(/\s+/g, " ").trim().length;
  const cps = chars / Math.max(0.001, i.duration);
  const cap = capHeight(i.fontSize, i.capRatio ?? 0.7);
  const minCap = minCapHeight(i.canvasWidth);

  if (cap < minCap) problems.push(`cap height ${cap.toFixed(0)}px < minimum ${minCap}px`);
  if (cps > 20) problems.push(`reading speed ${cps.toFixed(1)} chars/s > 20`);
  if (i.duration < 0.6) problems.push(`line hold ${i.duration.toFixed(2)}s < 0.6s`);
  if (i.contrastRatio !== undefined && i.contrastRatio < 4.5) {
    problems.push(`contrast ${i.contrastRatio.toFixed(2)}:1 < 4.5:1`);
  }
  if (i.canvasWidth <= 1080 && chars > 34) problems.push(`line length ${chars} > 34 chars on vertical`);

  return { ok: problems.length === 0, charsPerSecond: cps, capPx: cap, problems };
}

/** Relative luminance + WCAG contrast, for checking type over sampled frames. */
export function relativeLuminance(rgb: [number, number, number]): number {
  const [r, g, b] = rgb.map((v) => {
    const c = v / 255;
    return c <= 0.03928 ? c / 12.92 : Math.pow((c + 0.055) / 1.055, 2.4);
  });
  return 0.2126 * r + 0.7152 * g + 0.0722 * b;
}

export function contrastRatio(a: [number, number, number], b: [number, number, number]): number {
  const la = relativeLuminance(a);
  const lb = relativeLuminance(b);
  const hi = Math.max(la, lb);
  const lo = Math.min(la, lb);
  return (hi + 0.05) / (lo + 0.05);
}

/* ------------------------------------------------------------- layout math */

/** Split a line into balanced rows no longer than maxChars, at word boundaries. */
export function balancedLines(text: string, maxChars: number): string[] {
  const words = text.split(/\s+/).filter(Boolean);
  const lines: string[] = [];
  let cur = "";
  for (const w of words) {
    const next = cur ? `${cur} ${w}` : w;
    if (next.length > maxChars && cur) {
      lines.push(cur);
      cur = w;
    } else {
      cur = next;
    }
  }
  if (cur) lines.push(cur);
  // rebalance the last two lines if the tail is a single short word
  if (lines.length > 1 && lines[lines.length - 1].length < maxChars * 0.35) {
    const last = lines.pop()!;
    const prev = lines.pop()!;
    const prevWords = prev.split(" ");
    const tail = prevWords.pop()!;
    lines.push(prevWords.join(" "));
    lines.push(`${tail} ${last}`);
  }
  return lines;
}

/** Em-based tracking to px, per glyph count. */
export function trackingPx(em: number, fontSize: number): number {
  return em * fontSize;
}

/** Approximate text width without a canvas/font engine (weighted glyph widths). */
export function estimateTextWidth(text: string, fontSize: number, weight = 1): number {
  let units = 0;
  for (const ch of text) {
    if (/\s/.test(ch)) units += 0.28;
    else if (/[ilI1.,:;'!|]/.test(ch)) units += 0.26;
    else if (/[mwMW@]/.test(ch)) units += 0.92;
    else if (/[A-Z]/.test(ch)) units += 0.68;
    else if (/[0-9]/.test(ch)) units += 0.55;
    else if (/[\u3040-\u30ff\u4e00-\u9fff\uac00-\ud7af]/.test(ch)) units += 1.0;
    else units += 0.52;
  }
  return units * fontSize * (0.92 + weight * 0.08);
}

/** Scale type down only to the block's width, never below the legibility floor. */
export function fitToWidth(text: string, maxWidth: number, startSize: number, minSize: number, weight = 1) {
  let size = startSize;
  while (size > minSize && estimateTextWidth(text, size, weight) > maxWidth) size -= 1;
  return { size, fits: estimateTextWidth(text, size, weight) <= maxWidth };
}

/* --------------------------------------------------------- in-camera type */

export interface ParallaxSample { poseScale: number; poseX: number; poseY: number; poseRotZ: number }

/**
 * Text should scale and rotate with the camera but not one-to-one: 1.0 locks
 * it to the scene, 0.6 midground, 0.25 background. Counter-rotation keeps it
 * readable during rolls.
 */
export function cameraTypeTransform(s: ParallaxSample, coefficient: number, counterRotate = 0.7) {
  return {
    x: s.poseX * coefficient,
    y: s.poseY * coefficient,
    scale: 1 + (s.poseScale - 1) * coefficient,
    rotateZ: s.poseRotZ * coefficient - s.poseRotZ * counterRotate,
  };
}

/* --------------------------------------------------------------- export */

export default {
  CANVASES, safeArea, capHeight, fontSizeForCapHeight, minCapHeight,
  staggerDelays, letterStaggerWindow, wordStaggerWindow,
  textPhases, checkReadability, relativeLuminance, contrastRatio,
  balancedLines, trackingPx, estimateTextWidth, fitToWidth, cameraTypeTransform,
};
