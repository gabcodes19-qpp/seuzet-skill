/**
 * Seuzet motion-core / camera.ts
 * ---------------------------------------------------------------------------
 * Camera choreography primitives: poses, parallax, handheld drift, shake decks,
 * orbit, dolly zoom, whip pans and camera-space type coefficients.
 *
 * Built on the physics in modules/Gainmotion/.../keyframe-overlapping-physics.md
 * and the 9-move grammar in playbooks/camera-vfx-and-compositing.md.
 *
 * No dependencies. Angles in degrees, positions in "stage units" where 1 unit =
 * 1% of frame width (so 50 = half a frame). Times in seconds.
 */

import {
  CameraMove, CurveName, Pose, ZERO_POSE, addPose, clamp01, curve, decay, evalCamera, lerp,
} from "./easing";

export type Vec3 = { x: number; y: number; z: number };

/* ------------------------------------------------------------- rig layouts */

export interface RigNode {
  id: string;
  parent: string | null;
  /** additive delta applied on this node */
  delta: Partial<Pose>;
  start: number;
  duration: number;
  label?: string;
}

/**
 * Build a relay rig (null chain) from camera moves. Alternating nulls hand off
 * momentum; the returned nodes are ordered parent → child, so applying them in
 * order reproduces additive summation exactly.
 */
export function buildRelayRig(moves: CameraMove[], nullCount = 3): RigNode[] {
  const nodes: RigNode[] = [];
  const names = Array.from({ length: nullCount }, (_, i) =>
    i === 0 ? "Null 1" : `Null 1 Copy${i > 1 ? ` ${i}` : ""}`);

  let parent: string | null = null;
  moves.forEach((m, i) => {
    const id = names[i % nullCount] + (i >= nullCount ? `#${Math.floor(i / nullCount)}` : "");
    nodes.push({
      id,
      parent,
      delta: m.delta,
      start: m.start,
      duration: m.duration,
      label: m.label,
    });
    parent = id;
  });
  return nodes;
}

/* ------------------------------------------------------------- handheld */

export interface DriftOptions {
  /** px at 1080p */
  amplitude?: number;
  /** degrees */
  rotation?: number;
  /** 0..1, use 0 during freezes */
  weight?: number;
  seed?: number;
}

/**
 * Two incommensurate frequencies per axis so the pattern never visibly repeats.
 * 0.8–2 px translation and 0.08–0.18° rotation is the believable band.
 */
export function handheldDrift(t: number, o: DriftOptions = {}) {
  const a = (o.amplitude ?? 1.4) * (o.weight ?? 1);
  const r = (o.rotation ?? 0.12) * (o.weight ?? 1);
  const s = o.seed ?? 0;
  return {
    x: a * Math.sin(2 * Math.PI * 0.27 * t + 0.3 + s) + a * 0.35 * Math.sin(2 * Math.PI * 0.61 * t + 1.1),
    y: a * 0.7 * Math.sin(2 * Math.PI * 0.19 * t + 1.7 + s) + a * 0.25 * Math.sin(2 * Math.PI * 0.53 * t),
    rotZ: r * Math.sin(2 * Math.PI * 0.13 * t + s),
    rotX: r * 0.4 * Math.sin(2 * Math.PI * 0.11 * t + 0.9),
  };
}

/* ------------------------------------------------------------ shake decks */

export type ShakeDeck = "micro" | "impact" | "rumble" | "earthquake" | "whipResidual";

export const SHAKE_DECKS: Record<ShakeDeck, { amp: number; hz: number; seconds: number; directional: number }> = {
  micro: { amp: 1.5, hz: 0.3, seconds: Infinity, directional: 0.5 },
  impact: { amp: 8, hz: 11, seconds: 0.18, directional: 0.7 },
  rumble: { amp: 3, hz: 3.5, seconds: 1.0, directional: 0.4 },
  earthquake: { amp: 18, hz: 2.0, seconds: 1.6, directional: 0.6 },
  whipResidual: { amp: 10, hz: 8, seconds: 0.28, directional: 0.85 },
};

/**
 * Directional shake: 70% along the impact vector, 30% perpendicular, decaying.
 * `age` is seconds since the hit; `angle` is the impact direction in degrees.
 */
export function shake(deck: ShakeDeck, age: number, angle = 0, scale = 1) {
  const d = SHAKE_DECKS[deck];
  if (age < 0 || age > d.seconds) return { x: 0, y: 0, rotZ: 0 };
  const env = decay(age, Math.max(0.03, d.seconds * 0.28));
  const osc = Math.sin(2 * Math.PI * d.hz * age);
  const perp = Math.cos(2 * Math.PI * d.hz * age * 0.5);
  const rad = (angle * Math.PI) / 180;
  const along = d.amp * env * osc * d.directional * scale;
  const across = d.amp * env * perp * (1 - d.directional) * scale;
  return {
    x: Math.cos(rad) * along - Math.sin(rad) * across,
    y: Math.sin(rad) * along + Math.cos(rad) * across,
    rotZ: 0.2 * env * osc * scale,
  };
}

/* -------------------------------------------------------------- parallax */

/** Parallax coefficient by named depth. */
export const PARALLAX = {
  far: 0.2,
  background: 0.35,
  mid: 0.55,
  subject: 1.0,
  foreground: 1.15,
  near: 1.35,
} as const;

export interface ParallaxLayer {
  depth: keyof typeof PARALLAX | number;
  /** scale-up so movement never reveals an edge; 1.08–1.25 */
  overscan: number;
  /** px blur at 1080p */
  blur: number;
  /** 0..1 atmospheric haze */
  haze?: number;
}

/**
 * Apply a camera pose to a parallax layer. Rotation pivots on the vanishing
 * point (cx, cy) rather than the layer center, which is what stops layers from
 * sliding apart on a turn.
 */
export function parallaxTransform(pose: Pose, layer: ParallaxLayer, pivot = { x: 0, y: 0 }) {
  const k = typeof layer.depth === "number" ? layer.depth : PARALLAX[layer.depth];
  const dx = (pose.x - pivot.x) * k;
  const dy = (pose.y - pivot.y) * k;
  const scale = (1 + (pose.scale - 1) * k) * layer.overscan;
  return {
    translateX: dx,
    translateY: dy,
    scale,
    rotateZ: pose.rotZ * k,
    rotateY: pose.rotY * k,
    rotateX: pose.rotX * k,
    blur: layer.blur,
    haze: layer.haze ?? 0,
  };
}

/* ----------------------------------------------------------- move library */

/** Horizontal FOV (degrees) for a full-frame-equivalent focal length. */
export function fovForFocalLength(mm: number): number {
  // 36 mm full-frame sensor width
  return (2 * Math.atan(36 / (2 * mm)) * 180) / Math.PI;
}

export type MoveName =
  | "pushIn" | "pullBack" | "truck" | "pedestal" | "pan" | "tilt"
  | "roll" | "orbit" | "dollyZoom";

export interface MoveSpec {
  name: MoveName;
  duration: number;
  amount: number;
  curve?: CurveName;
}

/**
 * Translate a named move + amount into a delta Pose. Amount is in stage units
 * (1 = 1% frame width), degrees, or scale delta depending on the move.
 */
export function namedMove(spec: MoveSpec): { delta: Partial<Pose>; duration: number; curve: CurveName } {
  const { name, duration, amount } = spec;
  const base: Partial<Pose> = {};
  switch (name) {
    case "pushIn": base.z = -amount; base.scale = 1 + amount / 100; break;
    case "pullBack": base.z = amount; base.scale = 1 - amount / 200; break;
    case "truck": base.x = amount; break;
    case "pedestal": base.y = amount; break;
    case "pan": base.rotY = amount; break;
    case "tilt": base.rotX = amount; break;
    case "roll": base.rotZ = amount; break;
    case "orbit": base.rotY = amount; base.x = Math.sin((amount * Math.PI) / 180) * 40; break;
    case "dollyZoom": base.z = -amount; base.fov = amount * 1.6; break;
  }
  return { delta: base, duration, curve: spec.curve ?? "amMid" };
}

/** Orbit position around a target at radius r, angle in degrees. */
export function orbitPosition(angle: number, radius: number, height = 0): Vec3 {
  const rad = (angle * Math.PI) / 180;
  return { x: Math.cos(rad) * radius, y: height, z: Math.sin(rad) * radius };
}

/** Dolly zoom: keep subject size constant while FOV opens/closes. */
export function dollyZoom(t: number, z0: number, z1: number, fov0: number, fov1: number) {
  const k = clamp01(t);
  const z = lerp(z0, z1, k);
  const fov = lerp(fov0, fov1, k);
  // distance that preserves subject height: d = h / (2 tan(fov/2))
  const d = 1 / (2 * Math.tan((fov * Math.PI) / 360));
  return { z, fov, distance: d };
}

/* ----------------------------------------------------------- whip & match */

export interface WhipSpec {
  /** seconds of blur-out on the outgoing shot */
  out: number;
  /** seconds of blur-in on the incoming shot */
  in: number;
  /** px at 1080p */
  blur: number;
  /** "left" | "right" | "up" | "down" */
  direction: "left" | "right" | "up" | "down";
}

/**
 * Directional blur envelope across a whip. Returns blur px and offset % for the
 * outgoing (phase < 0.5) and incoming (phase >= 0.5) sides.
 */
export function whipEnvelope(phase: number, spec: WhipSpec) {
  const dir = spec.direction;
  const sign = dir === "left" || dir === "up" ? -1 : 1;
  const outK = clamp01(phase / 0.5);
  const inK = clamp01((phase - 0.5) / 0.5);
  const blurPx = phase < 0.5
    ? spec.blur * Math.pow(outK, 0.7)
    : spec.blur * (1 - Math.pow(inK, 0.45));
  const offset = phase < 0.5
    ? sign * 30 * Math.pow(outK, 1.6)
    : sign * 30 * (1 - Math.pow(inK, 0.5));
  return { blurPx, offset, horizontal: dir === "left" || dir === "right" };
}

/* --------------------------------------------------- camera-space type */

export interface CameraSpaceOptions {
  /** 0..1+; 1 = locked to camera */
  coefficient: number;
  /** counter-roll to keep text level; 0..1 */
  counterRotate?: number;
  /** extra scale from depth: 1 + (scale-1)*coefficient */
  depthScale?: boolean;
}

/**
 * Project a camera pose into a text layer's transform so type lives in the
 * scene instead of pasted on top. Foreground 1.0, mid 0.6, background 0.25.
 */
export function cameraSpaceType(pose: Pose, o: CameraSpaceOptions) {
  const k = o.coefficient;
  const cr = o.counterRotate ?? 0.7;
  return {
    x: pose.x * k,
    y: pose.y * k,
    rotateZ: pose.rotZ * k - pose.rotZ * cr,
    rotateY: pose.rotY * k,
    scale: o.depthScale === false ? 1 : 1 + (pose.scale - 1) * k,
    fov: pose.fov,
  };
}

/* ---------------------------------------------------------------- compose */

export interface CameraFrameInput {
  moves: CameraMove[];
  /** local time, seconds */
  time: number;
  drift?: DriftOptions;
  shake?: { deck: ShakeDeck; age: number; angle?: number; scale?: number };
  from?: Pose;
}

/** One call that produces the final camera pose for a frame. */
export function cameraForFrame(input: CameraFrameInput): Pose {
  const base = addPose(input.from ?? ZERO_POSE, evalCamera(input.moves, input.time));
  const drift = input.drift ? handheldDrift(input.time, input.drift) : { x: 0, y: 0, rotZ: 0, rotX: 0 };
  const sh = input.shake ? shake(input.shake.deck, input.shake.age, input.shake.angle ?? 0, input.shake.scale ?? 1) : { x: 0, y: 0, rotZ: 0 };
  return {
    ...base,
    x: base.x + drift.x + sh.x,
    y: base.y + drift.y + sh.y,
    rotZ: base.rotZ + drift.rotZ + sh.rotZ,
    rotX: base.rotX + drift.rotX,
  };
}

export default {
  buildRelayRig, handheldDrift, SHAKE_DECKS, shake,
  PARALLAX, parallaxTransform,
  fovForFocalLength, namedMove, orbitPosition, dollyZoom, whipEnvelope,
  cameraSpaceType, cameraForFrame,
};
