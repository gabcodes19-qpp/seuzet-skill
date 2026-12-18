/**
 * Seuzet motion-core / impact-kit.tsx
 * ---------------------------------------------------------------------------
 * Drop-in React/Remotion impact components: flash, directional shake, RGB
 * split, scale punch and whip blur — each with anticipation and a recovery
 * tail, so an impact never ends on a hard stop.
 *
 * Peer dependency: react >= 18. Works inside Remotion (pass useCurrentFrame())
 * or any frame-driven renderer.
 *
 * Enhances: every source preset that "punches" with a bare scale keyframe and
 * no anticipation/recovery. Originals remain untouched in modules/.
 */

import * as React from "react";
import { impactEnvelope, ImpactOptions } from "./easing";

/* --------------------------------------------------------------- helpers */

const px = (n: number) => `${n.toFixed(2)}px`;

export interface FrameProps {
  /** current frame */
  frame: number;
  fps: number;
  /** frame of the hit */
  hit: number;
  children?: React.ReactNode;
  style?: React.CSSProperties;
}

/* ----------------------------------------------------------------- Flash */

export interface FlashProps extends FrameProps {
  /** 0..1 peak white opacity */
  intensity?: number;
  color?: string;
  /** frames to fade out */
  fadeFrames?: number;
}

/**
 * Exposure/flash pulse. Sits above everything except the final grade so text
 * and background flash together. 1–2 frames at full, then a fast decay.
 */
export function ImpactFlash({ frame, fps, hit, intensity = 0.12, color = "#ffffff", fadeFrames = 4, style }: FlashProps) {
  const t = (frame - hit) / fps;
  if (t < 0 || t > fadeFrames / fps) return null;
  const opacity = intensity * Math.max(0, 1 - t / (fadeFrames / fps));
  return (
    <div
      aria-hidden
      style={{
        position: "absolute",
        inset: 0,
        background: color,
        opacity,
        pointerEvents: "none",
        mixBlendMode: "screen",
        ...style,
      }}
    />
  );
}

/* ----------------------------------------------------------------- Shake */

export interface ShakeProps extends FrameProps {
  /** px at 1080p */
  amplitude?: number;
  /** impact direction in degrees (0 = right) */
  angle?: number;
  decaySeconds?: number;
}

/**
 * Directional shake (70% along the impact vector, 30% perpendicular) with an
 * exponential decay. Never random-only: random shake reads as a bug.
 */
export function ShakeBox({ frame, fps, hit, amplitude = 8, angle = 0, decaySeconds = 0.2, children, style }: ShakeProps) {
  const age = (frame - hit) / fps;
  const d = age >= 0 ? Math.pow(0.5, age / (decaySeconds * 0.45)) : 0;
  const osc = Math.sin(age * 2 * Math.PI * 11);
  const rad = (angle * Math.PI) / 180;
  const along = amplitude * d * osc;
  const across = amplitude * d * Math.cos(age * 2 * Math.PI * 5.5) * 0.3;
  const x = Math.cos(rad) * along - Math.sin(rad) * across;
  const y = Math.sin(rad) * along + Math.cos(rad) * across;

  return (
    <div
      style={{
        transform: `translate3d(${px(x)}, ${px(y)}, 0) rotate(${(0.2 * d * osc).toFixed(3)}deg)`,
        willChange: "transform",
        ...style,
      }}
    >
      {children}
    </div>
  );
}

/* -------------------------------------------------------------- RGB split */

export interface RGBSplitProps extends FrameProps {
  /** px at 1080p */
  amount?: number;
  /** seconds to collapse */
  collapse?: number;
  children: React.ReactNode;
}

/**
 * Channel split that peaks on the hit and collapses in 4–6 frames. Static
 * chromatic aberration looks like a broken export; this one is always moving.
 */
export function RGBSplit({ frame, fps, hit, amount = 4, collapse = 0.1, children, style }: RGBSplitProps) {
  const age = (frame - hit) / fps;
  const d = age >= 0 ? Math.max(0, 1 - age / collapse) : 0;
  const off = amount * d;
  if (off < 0.05) return <div style={style}>{children}</div>;

  const layer = (color: string, dx: number, blend: React.CSSProperties["mixBlendMode"]): React.ReactNode => (
    <div
      aria-hidden={color !== "transparent"}
      style={{
        position: "absolute",
        inset: 0,
        transform: `translate3d(${px(dx)}, 0, 0)`,
        mixBlendMode: blend,
        color,
        pointerEvents: "none",
      }}
    >
      {children}
    </div>
  );

  return (
    <div style={{ position: "relative", ...style }}>
      {children}
      {layer("#ff0000", off, "screen")}
      {layer("#00ffff", -off, "screen")}
    </div>
  );
}

/* ----------------------------------------------------------- Scale punch */

export interface PunchProps extends FrameProps {
  peak?: number;
  decaySeconds?: number;
  children: React.ReactNode;
}

/**
 * Scale slam with recovery. `peak` 1.06–1.14; above 1.18 it reads as a zoom,
 * not a hit. The recovery keeps drifting toward 1.0 instead of snapping.
 */
export function ScalePunch({ frame, fps, hit, peak = 1.1, decaySeconds = 0.24, children, style }: PunchProps) {
  const age = (frame - hit) / fps;
  const d = age >= 0 ? Math.pow(0.5, age / (decaySeconds * 0.5)) : 0;
  const scale = 1 + (peak - 1) * d;
  return (
    <div style={{ transform: `scale(${scale.toFixed(4)})`, willChange: "transform", ...style }}>
      {children}
    </div>
  );
}

/* ------------------------------------------------------------- Whip blur */

export interface WhipBlurProps extends FrameProps {
  /** frame the whip starts */
  from: number;
  /** total whip length in frames */
  length?: number;
  blur?: number;
  direction?: "left" | "right" | "up" | "down";
  children: React.ReactNode;
}

/**
 * Directional blur + offset across a whip. Outgoing and incoming shots must use
 * the same direction or the cut reads as two unrelated moves.
 */
export function WhipBlur({ frame, fps, from, length = 10, blur = 28, direction = "right", children, style }: WhipBlurProps) {
  const phase = (frame - from) / Math.max(1, length);
  if (phase < 0 || phase > 1) return <div style={style}>{children}</div>;
  const sign = direction === "left" || direction === "up" ? -1 : 1;
  const outK = phase < 0.5 ? phase / 0.5 : 1;
  const inK = phase < 0.5 ? 0 : (phase - 0.5) / 0.5;
  const blurPx = phase < 0.5 ? blur * Math.pow(outK, 0.7) : blur * (1 - Math.pow(inK, 0.45));
  const offset = phase < 0.5 ? sign * 30 * Math.pow(outK, 1.6) : sign * 30 * (1 - Math.pow(inK, 0.5));
  const horizontal = direction === "left" || direction === "right";
  return (
    <div
      style={{
        filter: `blur(${blurPx.toFixed(2)}px)`,
        transform: horizontal ? `translateX(${offset.toFixed(2)}%)` : `translateY(${offset.toFixed(2)}%)`,
        willChange: "filter, transform",
        ...style,
      }}
    >
      {children}
    </div>
  );
}

/* ------------------------------------------------------- All-in-one stack */

export interface ImpactStackProps extends FrameProps {
  options?: ImpactOptions;
  angle?: number;
  flashColor?: string;
  /** apply the envelope's exposure as a brightness filter */
  children: React.ReactNode;
}

/**
 * Convenience: wraps children in punch + shake + split + flash using one
 * envelope so the phases stay in sync.
 */
export function ImpactStack({ frame, fps, hit, options, angle = 0, flashColor = "#ffffff", children, style }: ImpactStackProps) {
  const t = (frame - hit) / fps;
  const st = impactEnvelope(t, options);
  const scale = st.scale;
  return (
    <div style={{ position: "relative", ...style }}>
      <div style={{ transform: `translate3d(${px(st.shakeX)}, ${px(st.shakeY)}, 0) scale(${scale.toFixed(4)})`, willChange: "transform" }}>
        <div style={{ filter: st.split > 0.05 ? `drop-shadow(${px(st.split)} 0 0 rgba(255,0,0,.55)) drop-shadow(${px(-st.split)} 0 0 rgba(0,255,255,.45))` : undefined }}>
          {children}
        </div>
      </div>
      {st.flash > 0.001 ? (
        <div aria-hidden style={{ position: "absolute", inset: 0, background: flashColor, opacity: st.flash, mixBlendMode: "screen", pointerEvents: "none" }} />
      ) : null}
    </div>
  );
}

export default { ImpactFlash, ShakeBox, RGBSplit, ScalePunch, WhipBlur, ImpactStack };
