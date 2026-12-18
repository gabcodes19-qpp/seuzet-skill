#!/usr/bin/env python3
"""Seuzet upgrades / absentmotion / absproj_builder.py

Deterministic generator for Alight-Motion-compatible scene XML, based on the
real fixture schema shipped in AbsentMotion (`testdata/alight/*.xml`) rather
than a guessed format:

    <scene title= width= height= exportWidth= exportHeight= bgcolor="#aarrggbb"
           totalTime="ms" fps= amver= am= amplatform=>
      <shape id= label= startTime= endTime= fillType= s=".rect">
        <transform>
          <location value="x,y,z"/>
          <scale value="sx,sy"/>
          <rotation value="deg"/>
          <opacity value="0..1"/>
        </transform>
        <fillColor value="#aarrggbb"/>
        <effect id="..."><property name= type=><kf t="0..1" v= e="cubicBezier ..."/></property></effect>
        <property name="size" type="vec2" value="w,h"/>
      </shape>
      <text ...><transform>…</transform><fillColor/><content>…</content></text>
      <audio id= startTime= endTime= src= outTime=><gain value="0.8"/></audio>
    </scene>

Keyframes use normalized time (0..1 of the layer's own start→end), verified in
the fixtures. Easing strings match `cubicBezier x1 y1 x2 y2`.

The source module is untouched. This builder is additive.

Usage
-----
    python3 absproj_builder.py --demo -o scene.xml
    python3 absproj_builder.py --plan edit.json -o scene.xml
    python3 absproj_builder.py --plan edit.json --check       # validate only

Plan format (JSON)
------------------
{
  "title": "seuzet-demo", "width": 1080, "height": 1920, "fps": 60,
  "duration_ms": 6000, "bgcolor": "#ff000000",
  "layers": [
    {"type": "shape", "shape": ".rect", "label": "bg", "start": 0, "end": 6000,
     "fill": "#ff121216", "size": [1080, 1920], "location": [540, 960, 0]},
    {"type": "text", "label": "title", "text": "SEUZET", "start": 200, "end": 4000,
     "font": "googlefonts?name=Inter&weight=900", "size": 140, "fill": "#ffffffff",
     "align": "center", "wrapWidth": 900,
     "keyframes": {
       "scale": [{"t": 0, "v": [1.18, 1.18], "e": "cubicBezier 0.16 1 0.3 1"},
                 {"t": 0.18, "v": [1, 1], "e": "cubicBezier 0.42 0 0.498 1"},
                 {"t": 1, "v": [1, 1]}]}}
  ]
}

Times in the plan may be milliseconds (`start`, `end`) or seconds (`start_s`,
`end_s`). Keyframe `t` is normalized 0..1; `at_ms` is accepted and converted.
"""
from __future__ import annotations

import argparse
import json
import math
import re
import sys
import xml.sax.saxutils as sax

CURVES = {
    "amTail": "cubicBezier 0.42 0 0.356 1",
    "amMid": "cubicBezier 0.42 0 0.439 1",
    "amSym": "cubicBezier 0.42 0 0.58 1",
    "amSmooth": "cubicBezier 0.42 0 0.498 1",
    "amOut": "cubicBezier 0.42 0 0 1",
    "whip": "cubicBezier 0.68 0 0.28 1",
    "slam": "cubicBezier 0.16 1 0.3 1",
    "snapBack": "cubicBezier 0.34 1.56 0.64 1",
    "linear": "linear",
    "hold": "hold",
}
SHAPES = {".rect", ".circle", ".roundrect", ".plus", ".arc", ".star", ".polygon", ".heart"}


class PlanError(ValueError):
    pass


# --------------------------------------------------------------------- colors
def color(value: str, default_alpha: str = "ff") -> str:
    """Normalize to #aarrggbb (lowercase), the fixtures' format."""
    if not isinstance(value, str):
        raise PlanError(f"color must be a string, got {type(value).__name__}")
    s = value.strip().lstrip("#")
    if len(s) == 3:
        s = "".join(c * 2 for c in s)
    if len(s) == 6:
        s = default_alpha + s
    if len(s) != 8 or not re.fullmatch(r"[0-9a-fA-F]{8}", s):
        raise PlanError(f"bad color {value!r}; use #rrggbb or #aarrggbb")
    return "#" + s.lower()


def num(v, what: str) -> float:
    if isinstance(v, bool) or not isinstance(v, (int, float)):
        raise PlanError(f"{what} must be a number, got {v!r}")
    if math.isnan(float(v)) or math.isinf(float(v)):
        raise PlanError(f"{what} must be finite, got {v!r}")
    return float(v)


def vec(v, n: int, what: str) -> str:
    if isinstance(v, (int, float)):
        vals = [num(v, what)] * n
    else:
        vals = [num(x, what) for x in v]
        if len(vals) not in (n, 2, 3):
            raise PlanError(f"{what} expects {n} numbers, got {len(vals)}")
        while len(vals) < n:
            vals.append(vals[-1])
    return ",".join(f"{x:.6f}" for x in vals)


# ------------------------------------------------------------------ keyframes
def kf_rows(prop: str, kfs: list, start_ms: float, end_ms: float, ptype: str) -> str:
    if not kfs:
        raise PlanError(f"keyframes for {prop} are empty")
    span = max(1.0, end_ms - start_ms)
    rows = []
    last = -1.0
    for i, k in enumerate(kfs):
        if "t" in k:
            t = num(k["t"], f"{prop}[{i}].t")
            if t < 0 or t > 1:
                raise PlanError(f"{prop}[{i}].t must be 0..1 (normalized), got {t}")
        elif "at_ms" in k:
            t = (num(k["at_ms"], f"{prop}[{i}].at_ms") - start_ms) / span
            if t < 0 or t > 1:
                raise PlanError(f"{prop}[{i}].at_ms outside the layer's time range")
        else:
            raise PlanError(f"{prop}[{i}] needs 't' (0..1) or 'at_ms'")
        if t < last - 1e-9:
            raise PlanError(f"{prop} keyframes must be ascending in time")
        last = t
        if ptype == "vec2":
            v = vec(k["v"], 2, f"{prop}[{i}].v")
        elif ptype == "vec3":
            v = vec(k["v"], 3, f"{prop}[{i}].v")
        elif ptype == "color":
            v = color(k["v"])
        else:
            v = f"{num(k['v'], f'{prop}[{i}].v'):.6f}"
        e = k.get("e")
        if e is None:
            e = "cubicBezier 0.42 0 0.439 1"
        elif e in CURVES:
            e = CURVES[e]
        attr = f' e="{sax.escape(e)}"' if e not in ("", "linear") else ""
        rows.append(f'<kf t="{t:.6f}" v="{v}"{attr} />')
    return "".join(rows)


def kf_nodes(prop: str, kfs: list, start_ms: float, end_ms: float, ptype: str) -> str:
    rows = kf_rows(prop, kfs, start_ms, end_ms, ptype)
    return f'<property name="{sax.escape(prop)}" type="{ptype}">' + rows + "</property>"


# ---------------------------------------------------------------------- layer
def write_transform(layer: dict, start_ms: float, end_ms: float) -> list[str]:
    out = ["    <transform>"]
    loc = layer.get("location")
    kf = layer.get("keyframes", {})
    if "location" in kf:
        out.append("      <location>" + kf_rows("location", kf["location"], start_ms, end_ms, "vec3") + "</location>")
    elif loc is not None:
        out.append(f'      <location value="{vec(loc, 3, "location")}" />')
    if "scale" in kf:
        out.append("      <scale>" + kf_rows("scale", kf["scale"], start_ms, end_ms, "vec2") + "</scale>")
    elif layer.get("scale") is not None:
        out.append(f'      <scale value="{vec(layer["scale"], 2, "scale")}" />')
    if "rotation" in kf:
        out.append("      <rotation>" + kf_rows("rotation", kf["rotation"], start_ms, end_ms, "float") + "</rotation>")
    elif layer.get("rotation") is not None:
        out.append(f'      <rotation value="{num(layer["rotation"], "rotation"):.6f}" />')
    if "opacity" in kf:
        out.append("      <opacity>" + kf_rows("opacity", kf["opacity"], start_ms, end_ms, "float") + "</opacity>")
    elif layer.get("opacity") is not None:
        out.append(f'      <opacity value="{num(layer["opacity"], "opacity"):.6f}" />')
    out.append("    </transform>")
    return out


def write_effects(layer: dict, start_ms: float, end_ms: float) -> list[str]:
    out = []
    for i, eff in enumerate(layer.get("effects", [])):
        eid = eff.get("id")
        if not eid:
            raise PlanError(f"effect[{i}] needs an id (e.g. absent.softglow)")
        hidden = ' hidden="true"' if eff.get("hidden") else ""
        out.append(f'    <effect id="{sax.escape(eid)}"{hidden} locallyApplied="true">')
        for pname, p in (eff.get("params") or {}).items():
            if isinstance(p, dict) and ("kf" in p or "keyframes" in p):
                ptype = p.get("type", "float")
                out.append("      " + kf_nodes(pname, p.get("kf", p.get("keyframes")), start_ms, end_ms, ptype))
            elif isinstance(p, dict) and "value" in p:
                ptype = p.get("type", "float")
                val = p["value"]
                if ptype == "color":
                    val = color(val)
                elif ptype == "vec2":
                    val = vec(val, 2, pname)
                elif ptype == "vec3":
                    val = vec(val, 3, pname)
                elif ptype == "bool":
                    val = "true" if val else "false"
                elif ptype in ("int", "float"):
                    val = f"{num(val, pname):.6f}"
                out.append(f'      <property name="{sax.escape(pname)}" type="{ptype}" value="{val}" />')
            else:
                ptype = "float"
                out.append(f'      <property name="{sax.escape(pname)}" type="{ptype}" value="{num(p, pname):.6f}" />')
        out.append("    </effect>")
    return out


def layer_times(layer: dict, duration_ms: float, fps: float) -> tuple[float, float]:
    if "start_ms" in layer:
        start = num(layer["start_ms"], "start_ms")
    elif "start" in layer:
        start = num(layer["start"], "start")
    elif "start_s" in layer:
        start = num(layer["start_s"], "start_s") * 1000.0
    else:
        start = 0.0

    if "end_ms" in layer:
        end = num(layer["end_ms"], "end_ms")
    elif "end" in layer:
        end = num(layer["end"], "end")
    elif "end_s" in layer:
        end = num(layer["end_s"], "end_s") * 1000.0
    elif "duration_ms" in layer:
        end = start + num(layer["duration_ms"], "duration_ms")
    else:
        end = duration_ms

    if end <= start:
        raise PlanError(f"layer {layer.get('label')!r}: end must be after start")
    if end > duration_ms + 1e-6:
        raise PlanError(f"layer {layer.get('label')!r}: end {end} exceeds scene duration {duration_ms}")
    start, end = round(start), round(end)
    if fps:
        frame = 1000.0 / fps
        start, end = round(start / frame) * frame, round(end / frame) * frame
    return float(start), float(end)


# ---------------------------------------------------------------------- build
def build(plan: dict) -> str:
    width = int(num(plan.get("width", 1080), "width"))
    height = int(num(plan.get("height", 1920), "height"))
    fps = int(num(plan.get("fps", 60), "fps"))
    duration = int(num(plan.get("duration_ms", 6000), "duration_ms"))
    title = str(plan.get("title", "seuzet-scene"))
    bg = color(plan.get("bgcolor", "#ff000000"))
    export_w = int(plan.get("exportWidth", width))
    export_h = int(plan.get("exportHeight", height))

    if duration <= 0:
        raise PlanError("duration_ms must be positive")
    layers = plan.get("layers") or []
    if not layers:
        raise PlanError("plan has no layers")

    body: list[str] = []
    used_ids = set()
    for i, layer in enumerate(layers):
        if not isinstance(layer, dict):
            raise PlanError(f"layer[{i}] must be an object")
        kind = layer.get("type", "shape")
        lid = int(layer.get("id", i + 1))
        if lid in used_ids:
            raise PlanError(f"duplicate layer id {lid}")
        used_ids.add(lid)
        start, end = layer_times(layer, duration, fps)
        label = sax.escape(str(layer.get("label", kind + str(i))))
        st, en = int(round(start)), int(round(end))

        if kind == "shape":
            shape = layer.get("shape", ".rect")
            if shape not in SHAPES:
                raise PlanError(f"layer[{i}]: unknown shape {shape!r}; known: {sorted(SHAPES)}")
            fill_type = layer.get("fillType", "color")
            body.append(f'  <shape id="{lid}" label="{label}" startTime="{st}" endTime="{en}" '
                        f'fillType="{fill_type}" mediaFillMode="fill" s="{shape}">')
            body.extend(write_transform(layer, start, end))
            body.append(f'    <fillColor value="{color(layer.get("fill", "#ffffffff"))}" />')
            body.extend(write_effects(layer, start, end))
            if layer.get("size"):
                body.append(f'    <property name="size" type="vec2" value="{vec(layer["size"], 2, "size")}" />')
            if layer.get("cornerRadius") is not None:
                body.append(f'    <property name="cornerRadius" type="float" value="{num(layer["cornerRadius"], "cornerRadius"):.6f}" />')
            body.append("  </shape>")

        elif kind == "text":
            text = str(layer.get("text", ""))
            if not text:
                raise PlanError(f"layer[{i}]: text layer needs text")
            font = sax.escape(str(layer.get("font", "googlefonts?name=Inter&weight=700")))
            size = num(layer.get("size", 64), "size")
            align = str(layer.get("align", "center"))
            if align not in ("left", "center", "right"):
                raise PlanError(f"layer[{i}]: align must be left/center/right")
            wrap = int(num(layer.get("wrapWidth", width), "wrapWidth"))
            body.append(f'  <text id="{lid}" label="{label}" startTime="{st}" endTime="{en}" '
                        f'fillType="color" mediaFillMode="fill" size="{size:.6f}" font="{font}" '
                        f'wrapWidth="{wrap}" align="{align}">')
            body.extend(write_transform(layer, start, end))
            body.append(f'    <fillColor value="{color(layer.get("fill", "#ffffffff"))}" />')
            body.extend(write_effects(layer, start, end))
            body.append(f'    <content>{sax.escape(text)}</content>')
            body.append("  </text>")

        elif kind == "audio":
            src = layer.get("src")
            if not src:
                raise PlanError(f"layer[{i}]: audio layer needs src")
            gain = num(layer.get("gain", 1.0), "gain")
            out_time = int(num(layer.get("outTime", en), "outTime"))
            body.append(f'  <audio id="{lid}" label="{label}" startTime="{st}" endTime="{en}" '
                        f'src="{sax.escape(str(src))}" outTime="{out_time}" mediaFillMode="fill">')
            body.append(f'    <gain value="{gain:.6f}" />')
            body.append("  </audio>")

        else:
            raise PlanError(f"layer[{i}]: unknown type {kind!r} (shape|text|audio)")

    head = (f'<?xml version="1.0" encoding="UTF-8"?>\n'
            f'<scene title="{sax.escape(title)}" width="{width}" height="{height}" '
            f'exportWidth="{export_w}" exportHeight="{export_h}" bgcolor="{bg}" '
            f'totalTime="{duration}" fps="{fps}" amver="1028425" '
            f'am="com.alightcreative.motion/5.0.273.1028425" amplatform="android">')
    return head + "\n" + "\n".join(body) + "\n</scene>\n"


# ----------------------------------------------------------------------- demo
def demo() -> dict:
    return {
        "title": "seuzet-demo",
        "width": 1080, "height": 1920, "fps": 60, "duration_ms": 6000,
        "bgcolor": "#ff0b0b0f",
        "layers": [
            {"type": "shape", "shape": ".rect", "label": "bg", "start": 0, "end": 6000,
             "fill": "#ff121218", "size": [1080, 1920], "location": [540, 960, 0]},
            {"type": "shape", "shape": ".circle", "label": "accent", "start": 0, "end": 6000,
             "fill": "#ffff4d5e", "size": [180, 180], "location": [540, 700, 0],
             "opacity": 0.85,
             "keyframes": {
                 "scale": [
                     {"t": 0, "v": [1.0, 1.0], "e": "amTail"},
                     {"t": 0.35, "v": [1.35, 1.35], "e": "slam"},
                     {"t": 1, "v": [1.0, 1.0], "e": "amSmooth"},
                 ]}},
            {"type": "text", "label": "title", "text": "SEUZET", "start": 300, "end": 5200,
             "font": "googlefonts?name=Inter&weight=900", "size": 132,
             "fill": "#ffffffff", "align": "center", "wrapWidth": 920,
             "location": [540, 960, 0],
             "scale": [1, 1],
             "keyframes": {
                 "scale": [
                     {"t": 0, "v": [1.18, 1.18], "e": "slam"},
                     {"t": 0.16, "v": [1.0, 1.0], "e": "amSmooth"},
                     {"t": 1, "v": [1.0, 1.0]},
                 ],
                 "opacity": [
                     {"t": 0, "v": 0, "e": "amOut"},
                     {"t": 0.12, "v": 1, "e": "linear"},
                     {"t": 0.9, "v": 1, "e": "amSmooth"},
                     {"t": 1, "v": 0},
                 ]}},
        ],
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="Generate Alight/AbsentMotion scene XML")
    ap.add_argument("--plan", help="path to JSON plan")
    ap.add_argument("--demo", action="store_true", help="write a demo scene")
    ap.add_argument("-o", "--output", default="scene.xml")
    ap.add_argument("--check", action="store_true", help="validate only, write nothing")
    ap.add_argument("--json", action="store_true", help="print a small report as JSON")
    args = ap.parse_args()

    if not args.plan and not args.demo:
        ap.error("pass --plan FILE or --demo")

    try:
        plan = demo() if args.demo else json.load(open(args.plan, encoding="utf-8"))
        xml = build(plan)
    except (PlanError, json.JSONDecodeError, OSError) as e:
        print(f"absproj_builder.py: {e}", file=sys.stderr)
        return 2

    if args.check:
        print(f"valid: {len(plan.get('layers', []))} layers, {len(xml)} bytes")
        return 0

    with open(args.output, "w", encoding="utf-8") as fh:
        fh.write(xml)

    if args.json:
        print(json.dumps({"output": args.output, "layers": len(plan.get("layers", [])), "bytes": len(xml)}))
    else:
        print(f"wrote {args.output} ({len(plan.get('layers', []))} layers, {len(xml)} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
