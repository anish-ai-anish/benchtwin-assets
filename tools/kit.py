"""Shared helpers for BenchTwin component recipes.

All coordinates are millimetres, Y up, X left→right, Z top→bottom in top-down view.
"""

import json
import math
import os
import sys

HERE = os.path.dirname(__file__)
ROOT = os.path.abspath(os.path.join(HERE, ".."))
sys.path.insert(0, HERE)

from glb_builder import MeshBuilder
from check_glb import check


def _vsub(a, b):
    return (a[0] - b[0], a[1] - b[1], a[2] - b[2])


def _vcross(a, b):
    return (a[1] * b[2] - a[2] * b[1],
            a[2] * b[0] - a[0] * b[2],
            a[0] * b[1] - a[1] * b[0])


def _vnorm(a):
    l = (a[0] ** 2 + a[1] ** 2 + a[2] ** 2) ** 0.5 or 1.0
    return (a[0] / l, a[1] / l, a[2] / l)


def add_tube(m, points, radius, radial_segments, color):
    """Low-poly closed tube along a polyline; outward winding."""
    rings = []
    for i, p in enumerate(points):
        prev = points[max(0, i - 1)]
        nxt = points[min(len(points) - 1, i + 1)]
        t = _vnorm(_vsub(nxt, prev))
        ref = (0.0, 1.0, 0.0) if abs(t[1]) < 0.9 else (1.0, 0.0, 0.0)
        u = _vnorm(_vcross(t, ref))
        v = _vnorm(_vcross(t, u))
        ring = []
        for j in range(radial_segments):
            a = 2 * math.pi * j / radial_segments
            ca, sa = math.cos(a), math.sin(a)
            n = (u[0] * ca + v[0] * sa, u[1] * ca + v[1] * sa, u[2] * ca + v[2] * sa)
            ring.append((tuple(p[k] + radius * n[k] for k in range(3)), n))
        rings.append(ring)
    from glb_builder import _color_bytes
    col = _color_bytes(color, 1.0)
    for i in range(len(rings) - 1):
        r0, r1 = rings[i], rings[i + 1]
        for j in range(radial_segments):
            j2 = (j + 1) % radial_segments
            p0, n0 = r0[j]
            p1, n1 = r0[j2]
            p2, _ = r1[j2]
            p3, _ = r1[j]
            n = _vnorm((n0[0] + n1[0], n0[1] + n1[1], n0[2] + n1[2]))
            m._quad(p0, p1, p2, p3, n, color)
    # caps
    t0 = _vnorm(_vsub(points[1], points[0]))
    t1 = _vnorm(_vsub(points[-1], points[-2]))
    m._tri(points[0], rings[0][1][0], rings[0][0][0], tuple(-a for a in t0), col)
    m._tri(points[-1], rings[-1][0][0], rings[-1][1][0], t1, col)


def add_plate(m, x, y, z, w, d, color, shades=False):
    """Flat upward-facing quad (2 tris, 4 verts) — cheap silkscreen / hole / segment."""
    hx, hz = w / 2.0, d / 2.0
    verts = [(x - hx, y, z - hz), (x - hx, y, z + hz),
             (x + hx, y, z + hz), (x + hx, y, z - hz)]
    m._quad(verts[0], verts[1], verts[2], verts[3], (0, 1, 0), color, 1.0 if shades else 1.0)


def pin(name, role, x, y, z, **extra):
    p = {"name": name, "role": role, "x": round(x, 3), "y": round(y, 3), "z": round(z, 3)}
    p.update(extra)
    return p


def pins_doc(id, board, pins, *, grid_snap=True, pitch_mm=2.54, plug_y_mm=None,
             bounds=None, notes="", **extra):
    d = {
        "id": id,
        "board": board,
        "units": "mm",
        "coordinate_system": {
            "x": "left to right",
            "y": "up, component underside = 0",
            "z": "top to bottom in top-down view",
        },
        "grid_snap": grid_snap,
        "pitch_mm": pitch_mm,
        "glb": f"{id}.glb",
        "pins": pins,
        "notes": notes,
    }
    if plug_y_mm is not None:
        d["plug_y_mm"] = plug_y_mm
    if bounds is not None:
        d["glb_bounds_mm"] = bounds
    d.update(extra)
    return d


def starter_ino(id, title, notes, setup, loop, serial_baud=9600):
    return f"""/*
  {id}_starter.ino — BenchTwin component: {title}
  Model: {id}.glb | Pin map: pins.json | Units: mm

  WIRE / ARC NOTES
{notes}
*/

const long BAUD = {serial_baud};

void setup() {{
  Serial.begin(BAUD);
  Serial.println(F("{id} ready"));
{setup}
}}

void loop() {{
{loop}
}}
"""


def starter_md(id, title, notes, specs, wiring, code=""):
    out = f"""# {title} — BenchTwin component (`{id}`)

Model: `{id}.glb` · Pin map: `pins.json` · Units: mm (1 GLB unit = 1 mm)

## Spec

{specs}

## Wire / arc notes

{notes}

## Wiring

{wiring}
"""
    if code.strip():
        out += f"\n## Example sketch\n\n```cpp\n{code.strip()}\n```\n"
    return out


def write_item(id, m, pdoc, starter, ext="ino", extra_files=None):
    folder = os.path.join(ROOT, id)
    os.makedirs(folder, exist_ok=True)
    glb = os.path.join(folder, f"{id}.glb")
    stats = m.build_glb(glb, id)
    check(glb)
    with open(os.path.join(folder, "pins.json"), "w") as f:
        json.dump(pdoc, f, indent=2)
        f.write("\n")
    stem = f"{id}_starter" if ext == "ino" else f"{id}_spec"
    with open(os.path.join(folder, f"{stem}.{ext}"), "w") as f:
        f.write(starter)
    if extra_files:
        for name, content in extra_files.items():
            with open(os.path.join(folder, name), "w") as f:
                f.write(content if isinstance(content, str) else json.dumps(content, indent=2) + "\n")
    return f"{id}: {stats['bytes']} B, {stats['triangles']} tris, {len(pdoc['pins'])} pins"


def axial_body(m, body_len, body_r, lead_span, body_color, bands, y=2.4, lead_r=0.32):
    """Horizontal axial part along X with two bent leads dropping to y=0 at x=±lead_span/2."""
    # body cylinder along X
    m.add_cylinder((0, y, 0), body_r, body_len, 10, body_color, axis="x")
    # color bands as thin cylinders
    for offset, color in bands:
        m.add_cylinder((offset, y, 0), body_r + 0.04, 0.65, 10, color, axis="x")
    # leads: horizontal stub then vertical drop
    tip = lead_span / 2.0
    stub_start = body_len / 2.0 - 0.2
    for sgn in (-1, 1):
        mid = (stub_start + tip) / 2.0
        m.add_box((sgn * mid, y, 0), (tip - stub_start, lead_r * 2, lead_r * 2), "#C6CCD2", shades=False)
        m.add_box((sgn * tip, y / 2.0, 0), (lead_r * 2, y, lead_r * 2), "#C6CCD2", shades=False)


def radial_part(m, radius, height, lead_span, body_color, top_color=None,
                stripe_color=None, bands=2):
    """Vertical radial cylinder with two leads down to y=0 spaced by lead_span."""
    cy = height / 2.0 + 1.4
    m.add_cylinder((0, cy, 0), radius, height, 12, body_color, axis="y")
    if top_color:
        m.add_cylinder((0, cy + height / 2.0 + 0.05, 0), radius * 0.92, 0.1, 12, top_color)
    if stripe_color:
        m.add_box((0, cy, radius + 0.03), (radius * 0.55, height * 0.9, 0.08), stripe_color, shades=False)
    for sgn in (-1, 1):
        x = sgn * lead_span / 2.0
        m.add_box((x, (cy - height / 2.0) / 2.0, 0), (0.6, cy - height / 2.0, 0.6), "#C6CCD2", shades=False)


def dip8(m, body_color="#202326", notch=True):
    """Standard DIP-8 outline, 2.54 mm pitch, returns pin coordinate list (1..8)."""
    m.add_box((0, 3.4, 0), (9.9, 3.3, 6.4), body_color)
    if notch:
        m.add_cylinder((-4.95, 3.4, 0), 0.8, 2.0, 8, "#5E656B", axis="x")
    xs = [-3.81 + i * 2.54 for i in range(4)]
    coords = []
    for i, x in enumerate(xs):
        # notch at -X; pins 1..4 on +Z, pins 5..8 on -Z (DIP standard)
        for z, num in ((4.2, 1 + i), (-4.2, 8 - i)):
            m.add_box((x, 0.9, z), (0.6, 1.8, 0.8), "#C6CCD2", shades=False)
            coords.append((num, x, 0.0, z))
    return sorted(coords)
