/**
 * Seuzet motion-core / easing.ts
 * ---------------------------------------------------------------------------
 * Framework-agnostic timing primitives extracted from the preserved sources:
 *  - Gainmotion `kinetic-mograph-master` (additive keyframe overlapping, curves)
 *  - OpenChatCut beat-density (anchors / density arcs)
 *  - editor-pro-max motion-designer (12 principles, arc timing)
 *
 * No dependencies. Pure functions. All times in SECONDS unless suffixed Frames.
 * This file does not modify any source module; it is an additive layer.
 */

export type Curve = (t: number) => number;

export interface Point2 { x: number; y: number }
export interface Point3 { x: number; y: number; z: number }

/* ------------------------------------------------------------------ curves */

/** Standard CSS/Remotion/AE cubic-bezier evaluator (Newton + bisection fallback). */
export function cubicBezier(x1: number, y1: number, x2: number, y2: number): Curve {
  const cx = 3 * x1;
  const bx = 3 * (x2 - x1) - cx;
  const ax = 1 - cx - bx;
  const cy = 3 * y1;
  const by = 3 * (y2 - y1) - cy;
  const ay = 1 - cy - by;

  const sampleX = (t: number) => ((ax * t + bx) * t + cx) * t;
  const sampleY = (t: number) => ((ay * t + by) * t + cy) * t;
  const sampleDX = (t: number) => (3 * ax * t + 2 * bx) * t + cx;

  const solveT = (x: number): number => {
    let t = x;
    for (let i = 0; i < 6; i++) {
      const dx = sampleX(t) - x;
      if (Math.abs(dx) < 1e-6) return t;
      const d = sampleDX(t);
      if (Math.abs(d) < 1e-6) break;
      t -= dx / d;
    }
    let lo = 0, hi = 1;
    t = x;
    for (let i = 0; i < 24; i++) {
      const v = sampleX(t);
      if (Math.abs(v - x) < 1e-6) return t;
      if (v < x) lo = t; else hi = t;
      t = (lo + hi) / 2;
    }
    return t;
  };

  return (t: number) => {
    if (t <= 0) return 0;
    if (t >= 1) return 1;
    return sampleY(solveT(t));
  };
}

/** The house curve table. Names match playbooks/molob-flow-and-graphs.md §2. */
export const CURVES = {
  amTail: cubicBezier(0.42, 0.0, 0.356, 1.0),
  amMid: cubicBezier(0.42, 0.0, 0.439, 1.0),
  amSym: cubicBezier(0.42, 0.0, 0.580, 1.0),
  amSmooth: cubicBezier(0.42, 0.0, 0.498, 1.0),
  amOut: cubicBezier(0.42, 0.0, 0.0, 1.0),
  whip: cubicBezier(0.68, 0.0, 0.28, 1.0),
  slam: cubicBezier(0.16, 1.0, 0.30, 1.0),
  snapBack: cubicBezier(0.34, 1.56, 0.64, 1.0),
  linear: (t: number) => t,
  hold: (_t: number) => 1,
} as const;

export type CurveName = keyof typeof CURVES;

/** Curve lookup that also accepts a literal cubic-bezier tuple. */
export function curve(c: CurveName | [number, number, number, number]): Curve {
  if (typeof c === "string") return CURVES[c] as Curve;
  return cubicBezier(c[0], c[1], c[2], c[3]);
}

/* ------------------------------------------------------------------- timing */

export const clamp01 = (t: number) => (t < 0 ? 0 : t > 1 ? 1 : t);
export const lerp = (a: number, b: number, t: number) => a + (b - a) * t;
export const invLerp = (a: number, b: number, v: number) => (b === a ? 0 : (v - a) / (b - a));

export function smoothstep(t: number): number {
  const x = clamp01(t);
  return x * x * (3 - 2 * x);
}

/** Exponential settle used after impacts: starts at 1, decays to 0. */
export function decay(t: number, halfLife: number): number {
  if (t <= 0) return 1;
  return Math.pow(0.5, t / halfLife);
}

export const secondsToFrames = (s: number, fps: number) => s * fps;
export const framesToSeconds = (f: number, fps: number) => f / fps;

/* ------------------------------------------------------------ camera motion */

export interface Pose {
  x: number; y: number; z: number;
  rotX: number; rotY: number; rotZ: number;
  scale: number;
  /** horizontal field of view in degrees; used for dolly zoom */
  fov?: number;
}

export const ZERO_POSE: Pose = { x: 0, y: 0, z: 0, rotX: 0, rotY: 0, rotZ: 0, scale: 1, fov: 50 };

export function addPose(a: Pose, b: Pose): Pose {
  return {
    x: a.x + b.x, y: a.y + b.y, z: a.z + b.z,
    rotX: a.rotX + b.rotX, rotY: a.rotY + b.rotY, rotZ: a.rotZ + b.rotZ,
    scale: a.scale * b.scale,
    fov: (a.fov ?? 50) + ((b.fov ?? 50) - 50),
  };
}

export function lerpPose(a: Pose, b: Pose, t: number): Pose {
  return {
    x: lerp(a.x, b.x, t), y: lerp(a.y, b.y, t), z: lerp(a.z, b.z, t),
    rotX: lerp(a.rotX, b.rotX, t), rotY: lerp(a.rotY, b.rotY, t), rotZ: lerp(a.rotZ, b.rotZ, t),
    scale: lerp(a.scale, b.scale, t),
    fov: lerp(a.fov ?? 50, b.fov ?? 50, t),
  };
}

export interface CameraMove {
  /** absolute start time, seconds */
  start: number;
  /** duration, seconds */
  duration: number;
  /** delta from the current accumulated pose (additive, not absolute) */
  delta: Partial<Pose>;
  curve?: CurveName | [number, number, number, number];
  /** optional label for debugging / manifest */
  label?: string;
}

const asPose = (p: Partial<Pose>): Pose => ({ ...ZERO_POSE, ...p });

/**
 * Additive delta summation:
 *   P(t) = P0 + Σ ΔP_i(t),  V(t) = Σ V_i(t)
 * Each move is clamped to its own window, which is what prevents the classic
 * "camera keeps drifting after the move ends" bug and keeps momentum alive
 * across overlaps.
 */
export function evalCamera(moves: CameraMove[], time: number, from: Pose = ZERO_POSE): Pose {
  let total: Pose = { ...from };
  for (const m of moves) {
    const local = (time - m.start) / m.duration;
    if (local <= 0) continue;
    const eased = curve(m.curve ?? "amMid")(clamp01(local));
    const d = asPose(m.delta);
    total = addPose(total, {
      x: d.x * eased, y: d.y * eased, z: d.z * eased,
      rotX: d.rotX * eased, rotY: d.rotY * eased, rotZ: d.rotZ * eased,
      scale: 1 + (d.scale - 1) * eased,
      fov: 50 + ((d.fov ?? 50) - 50) * eased,
    });
  }
  return total;
}

/**
 * Generate a non-dead-air move schedule.
 * Overlap is expressed as a fraction of the previous move (0.65–0.84 per the
 * Gainmotion physics reference). Returns moves with absolute start times.
 */
export function pingPongSchedule(
  segments: Array<{ duration: number; delta: Partial<Pose>; curve?: CurveName; label?: string }>,
  opts: { overlap?: number; firstStart?: number; minOverlapSeconds?: number; maxOverlapSeconds?: number } = {},
): CameraMove[] {
  const overlap = Math.min(0.84, Math.max(0.65, opts.overlap ?? 0.74));
  const minOv = opts.minOverlapSeconds ?? 0.08;
  const maxOv = opts.maxOverlapSeconds ?? 0.7;
  const out: CameraMove[] = [];
  let start = opts.firstStart ?? 0;
  for (let i = 0; i < segments.length; i++) {
    const seg = segments[i];
    if (i > 0) {
      const prev = segments[i - 1];
      const ov = Math.min(maxOv, Math.max(minOv, prev.duration * overlap));
      start = out[i - 1].start + prev.duration - ov;
    }
    out.push({ start, duration: seg.duration, delta: seg.delta, curve: seg.curve ?? "amMid", label: seg.label });
  }
  return out;
}

/** Enumerate the alternating null assignments for a layer-editor rig. */
export function pingPongRig(moves: CameraMove[], nulls = ["Null 1", "Null 1 Copy", "Null 1 Copy 2"]) {
  return moves.map((m, i) => ({
    ...m,
    null: nulls[i % nulls.length],
    segment: Math.floor(i / nulls.length),
    /** overlap with the previous move, seconds */
    overlap: i === 0 ? 0 : Math.max(0, moves[i - 1].start + moves[i - 1].duration - m.start),
    /** percentage progress of the previous move at this move's start */
    startProgressOfPrior:
      i === 0 ? 0 : clamp01((m.start - moves[i - 1].start) / moves[i - 1].duration),
  }));
}

/* ---------------------------------------------------- footage velocity ramps */

export interface RampSpec {
  /** seconds of pre-roll at preSpeed */
  pre: number;
  preSpeed: number;
  /** seconds of the fast snap */
  snap: number;
  snapSpeed: number;
  /** seconds of settle back to 1x */
  settle: number;
  /** settle end speed multiplier before returning to 1 */
  settleSpeed?: number;
}

/**
 * Three-part velocity ramp: pre-roll gives the eye a reference speed, the snap
 * lands on the transient, the settle decays exponentially.
 * Returns playback speed at a local time (0..total).
 */
export function velocityRamp(spec: RampSpec, t: number): number {
  const { pre, preSpeed, snap, snapSpeed, settle } = spec;
  const settleSpeed = spec.settleSpeed ?? 0.6;
  if (t < 0) return preSpeed;
  if (t < pre) return preSpeed;
  if (t < pre + snap) {
    const k = (t - pre) / snap;
    // fast attack, not linear: 70% of the speed jump in the first third
    return lerp(preSpeed, snapSpeed, Math.pow(k, 0.45));
  }
  const s = (t - pre - snap) / settle;
  if (s >= 1) return 1;
  // first 40%: brake hard to the settle speed; remaining 60%: ease back to 1x
  if (s < 0.4) return lerp(snapSpeed, settleSpeed, CURVES.amOut(s / 0.4));
  return lerp(settleSpeed, 1, CURVES.amSym((s - 0.4) / 0.6));
}

/** Map source time for a ramp (integrate speed). Numeric, 240 Hz, deterministic. */
export function rampSourceTime(spec: RampSpec, t: number, hz = 240): number {
  let acc = 0;
  const step = 1 / hz;
  for (let x = 0; x < t; x += step) acc += velocityRamp(spec, x) * Math.min(step, t - x);
  return acc;
}

/* ---------------------------------------------------------------- impacts */

export interface ImpactOptions {
  /** seconds of anticipation before the hit */
  anticipation?: number;
  /** seconds of decay after the hit */
  decay?: number;
  /** seconds of recovery drift */
  recovery?: number;
  /** peak scale during the hit */
  punch?: number;
  /** peak shake in px at 1080p */
  shake?: number;
  /** peak RGB split in px at 1080p */
  split?: number;
  /** peak flash opacity 0..1 */
  flash?: number;
}

export interface ImpactState {
  scale: number;
  shakeX: number;
  shakeY: number;
  rotZ: number;
  split: number;
  flash: number;
  exposure: number;
  /** 0 before, 1 at hit, decays after — handy for gating other effects */
  energy: number;
}

/**
 * Anticipation → impact → decay → recovery as one continuous function.
 * `t` is seconds relative to the hit (negative = before).
 */
export function impactEnvelope(t: number, o: ImpactOptions = {}): ImpactState {
  const anticipation = o.anticipation ?? 0.14;
  const decayT = o.decay ?? 0.22;
  const recovery = o.recovery ?? 0.35;
  const punch = o.punch ?? 1.08;
  const shake = o.shake ?? 8;
  const split = o.split ?? 4;
  const flash = o.flash ?? 0.1;

  if (t < -anticipation) {
    return { scale: 0.985, shakeX: 0, shakeY: 0, rotZ: 0, split: 0, flash: 0, exposure: 0, energy: 0 };
  }
  if (t < 0) {
    // pull back and tighten: anticipation
    const k = CURVES.amOut(clamp01((t + anticipation) / anticipation));
    return {
      scale: lerp(0.985, 1.0, k),
      shakeX: 0, shakeY: 0, rotZ: 0, split: 0, flash: 0,
      exposure: lerp(0, -0.08, k), energy: 0,
    };
  }
  const d = decay(t, decayT * 0.45);
  const rec = clamp01(t / recovery);
  const shakeAmp = shake * d * (1 - 0.7 * rec);
  const wobble = Math.sin(t * 2 * Math.PI * 9.0);
  const dir = Math.cos(t * 2 * Math.PI * 3.0);
  return {
    scale: 1 + (punch - 1) * d,
    shakeX: shakeAmp * dir,
    shakeY: shakeAmp * 0.55 * wobble,
    rotZ: 0.35 * d * wobble,
    split: split * d,
    flash: flash * Math.max(0, 1 - t / 0.06),
    exposure: 0.45 * d,
    energy: d,
  };
}

/* -------------------------------------------------------------- beat grid */

export interface BeatGridOptions {
  bpm: number;
  fps: number;
  /** time of beat 1, seconds */
  offset?: number;
  beatsPerBar?: number;
}

/**
 * Non-drifting beat grid. Quantization carries the sub-frame remainder so a
 * 60 s edit does not slide by 4 frames (the classic independent-rounding bug).
 */
export class BeatGrid {
  readonly bpm: number;
  readonly fps: number;
  readonly offset: number;
  readonly beatsPerBar: number;
  readonly framesPerBeat: number;

  constructor(o: BeatGridOptions) {
    this.bpm = o.bpm;
    this.fps = o.fps;
    this.offset = o.offset ?? 0;
    this.beatsPerBar = o.beatsPerBar ?? 4;
    this.framesPerBeat = (this.fps * 60) / this.bpm;
  }

  /** exact (fractional) frame for beat n (0 = first beat) */
  beatFrame(n: number): number {
    return (this.offset * this.fps) + n * this.framesPerBeat;
  }

  barFrame(n: number): number {
    return this.beatFrame(n * this.beatsPerBar);
  }

  /** nearest frame for beat n */
  beatFrameRounded(n: number): number {
    return Math.round(this.beatFrame(n));
  }

  /** nearest grid frame to an arbitrary time, snapped to a subdivision */
  quantize(seconds: number, subdivision: 1 | 2 | 4 | 8 = 1): number {
    const beats = (seconds - this.offset) * (this.bpm / 60) * subdivision;
    return Math.round(this.beatFrame(Math.round(beats) / subdivision));
  }

  /** all frames in [from, to) on a subdivision (1 = beat, 2 = eighth, 4 = 16th) */
  frames(from: number, to: number, subdivision: 1 | 2 | 4 | 8 = 1): number[] {
    const out: number[] = [];
    const startBeat = Math.ceil((from - this.offset) * (this.bpm / 60) * subdivision);
    const endBeat = Math.floor((to - this.offset) * (this.bpm / 60) * subdivision);
    for (let b = startBeat; b <= endBeat; b++) out.push(Math.round(this.beatFrame(b / subdivision)));
    return out;
  }

  /** draw the grid as an array for a debug overlay */
  debug(from: number, to: number) {
    return this.frames(from, to, 1).map((f) => {
      const bar = Math.round((f / this.fps - this.offset) * (this.bpm / 60) / this.beatsPerBar);
      return { frame: f, bar, kind: "beat" as const };
    });
  }
}

/* ------------------------------------------------------- density planning */

export interface Section { name: string; start: number; end: number; density: "rest" | "sparse" | "medium" | "dense" }

/** Cuts per bar by density; 4/4 assumed. */
const CUTS_PER_BAR = { rest: 0, sparse: 1, medium: 2, dense: 4 } as const;

/**
 * Plan cut frames for a section map, holding anchors fixed.
 * Anchors are absolute seconds that must be cut on; fill is distributed between.
 */
export function planCuts(grid: BeatGrid, sections: Section[], anchors: number[] = []): number[] {
  const cuts = new Set<number>();
  for (const a of anchors) cuts.add(grid.quantize(a, 1));
  for (const s of sections) {
    const bars = Math.max(1, Math.round((s.end - s.start) / ((60 / grid.bpm) * grid.beatsPerBar)));
    const count = CUTS_PER_BAR[s.density] * bars;
    if (count <= 0) continue;
    for (let i = 1; i < count; i++) {
      const t = lerp(s.start, s.end, i / count);
      cuts.add(grid.quantize(t, s.density === "dense" ? 2 : 1));
    }
  }
  return [...cuts].sort((a, b) => a - b);
}

/** Enforce the "one held shot per 15 s" rule; returns frames to hold. */
export function enforceBreathing(cuts: number[], fps: number, maxRun = 15): number[] {
  const out: number[] = [];
  let last = 0;
  for (const c of cuts) {
    if ((c - last) / fps > maxRun) {
      const hold = Math.round(last + (c - last) * 0.5);
      out.push(hold);
      last = hold;
    }
    last = c;
    out.push(c);
  }
  return out;
}

/* --------------------------------------------------------------- exports */

export default {
  cubicBezier, CURVES, curve, clamp01, lerp, invLerp, smoothstep, decay,
  secondsToFrames, framesToSeconds,
  addPose, lerpPose, evalCamera, pingPongSchedule, pingPongRig,
  velocityRamp, rampSourceTime,
  impactEnvelope,
  BeatGrid, planCuts, enforceBreathing,
};
