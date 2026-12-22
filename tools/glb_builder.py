"""Minimal stdlib-only glTF 2.0 (GLB) writer for low-poly vertex-colored parts.

Units: millimetres (1 GLB unit = 1 mm) so pins.json coordinates match GLB 1:1.
No textures, no external buffers, one mesh / one primitive -> fast GC-friendly load
on low-end WebGL devices.
"""

import json
import math
import struct

MAGIC = 0x46546C67
CHUNK_JSON = 0x4E4F534A
CHUNK_BIN = 0x004E4942


def _srgb_to_linear(c):
    c = c / 255.0
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4


def _color_bytes(hex_rgb, shade=1.0):
    h = hex_rgb.lstrip("#")
    r, g, b = (int(h[i:i + 2], 16) for i in (0, 2, 4))
    vals = [min(1.0, _srgb_to_linear(v) * shade) for v in (r, g, b)]
    return tuple(int(round(v * 255)) for v in vals)


class MeshBuilder:
    """Accumulates flat-shaded triangles with per-vertex COLOR_0 (ubyte4 normalized)."""

    def __init__(self):
        self.positions = []
        self.normals = []
        self.colors = []
        self.indices = []

    def _tri(self, p0, p1, p2, n, col):
        base = len(self.positions)
        for p in (p0, p1, p2):
            self.positions.append(p)
            self.normals.append(n)
            self.colors.append(col)
        self.indices.extend((base, base + 1, base + 2))

    def _quad(self, p0, p1, p2, p3, n, col, shade=1.0):
        c = _color_bytes(col, shade)
        self._tri(p0, p1, p2, n, c)
        self._tri(p0, p2, p3, n, c)

    def add_plate(self, x, y, z, w, d, color, shades=False):
        """Flat upward-facing quad (2 tris, 4 verts) for silkscreen, holes, LED segments."""
        hx, hz = w / 2.0, d / 2.0
        verts = [(x - hx, y, z - hz), (x - hx, y, z + hz),
                 (x + hx, y, z + hz), (x + hx, y, z - hz)]
        self._quad(verts[0], verts[1], verts[2], verts[3], (0, 1, 0), color, 1.0)

    def add_box(self, center, size, color, yaw=0.0, shades=True):
        """Axis-aligned box, optionally rotated around Y (radians)."""
        cx, cy, cz = center
        hx, hy, hz = size[0] / 2.0, size[1] / 2.0, size[2] / 2.0
        cos_y, sin_y = math.cos(yaw), math.sin(yaw)

        def xform(p):
            x, y, z = p
            return (cx + x * cos_y + z * sin_y, cy + y, cz - x * sin_y + z * cos_y)

        def rot_n(n):
            x, y, z = n
            return (x * cos_y + z * sin_y, y, -x * sin_y + z * cos_y)

        s = (1.0, 0.84, 0.74, 0.60, 0.88, 0.56) if shades else (1.0,) * 6
        # +Y, -Y, +Z, -Z, +X, -X
        faces = [
            ([(-hx, hy, -hz), (-hx, hy, hz), (hx, hy, hz), (hx, hy, -hz)], (0, 1, 0)),
            ([(-hx, -hy, hz), (-hx, -hy, -hz), (hx, -hy, -hz), (hx, -hy, hz)], (0, -1, 0)),
            ([(-hx, -hy, hz), (hx, -hy, hz), (hx, hy, hz), (-hx, hy, hz)], (0, 0, 1)),
            ([(-hx, hy, -hz), (hx, hy, -hz), (hx, -hy, -hz), (-hx, -hy, -hz)], (0, 0, -1)),
            ([(hx, -hy, hz), (hx, -hy, -hz), (hx, hy, -hz), (hx, hy, hz)], (1, 0, 0)),
            ([(-hx, -hy, -hz), (-hx, -hy, hz), (-hx, hy, hz), (-hx, hy, -hz)], (-1, 0, 0)),
        ]
        for (verts, n), shade in zip(faces, s):
            tv = [xform(v) for v in verts]
            self._quad(tv[0], tv[1], tv[2], tv[3], rot_n(n), color, shade)

    def add_cylinder(self, center, radius, height, segments, color, axis="y", shades=True):
        """Flat-shaded low-poly cylinder along axis x/y/z, outward winding."""
        c = center
        h = height / 2.0
        c_top = _color_bytes(color, 1.0)
        # Right-handed bases: u x v = ax
        bases = {
            "y": ((0.0, 0.0, 1.0), (1.0, 0.0, 0.0), (0.0, 1.0, 0.0)),
            "x": ((0.0, 1.0, 0.0), (0.0, 0.0, 1.0), (1.0, 0.0, 0.0)),
            "z": ((1.0, 0.0, 0.0), (0.0, 1.0, 0.0), (0.0, 0.0, 1.0)),
        }
        u, v, ax = bases[axis]

        def pt(rad_cos, rad_sin, axial):
            return (c[0] + u[0] * rad_cos + v[0] * rad_sin + ax[0] * axial,
                    c[1] + u[1] * rad_cos + v[1] * rad_sin + ax[1] * axial,
                    c[2] + u[2] * rad_cos + v[2] * rad_sin + ax[2] * axial)

        top_n, bot_n = ax, tuple(-a for a in ax)
        top_c, bot_c = pt(0, 0, h), pt(0, 0, -h)
        for i in range(segments):
            a0 = 2 * math.pi * i / segments
            a1 = 2 * math.pi * (i + 1) / segments
            uc0, vc0 = radius * math.cos(a0), radius * math.sin(a0)
            uc1, vc1 = radius * math.cos(a1), radius * math.sin(a1)
            p0t, p1t = pt(uc0, vc0, h), pt(uc1, vc1, h)
            p0b, p1b = pt(uc0, vc0, -h), pt(uc1, vc1, -h)
            self._tri(top_c, p0t, p1t, top_n, c_top)
            self._tri(bot_c, p1b, p0b, bot_n, c_top)
            amid = (a0 + a1) / 2.0
            ca, sa = math.cos(amid), math.sin(amid)
            side_n = (u[0] * ca + v[0] * sa, u[1] * ca + v[1] * sa, u[2] * ca + v[2] * sa)
            self._quad(p0b, p1b, p1t, p0t, side_n, color, 0.78 if shades else 1.0)

    def build_glb(self, path, name="part"):
        """Write a single-primitive GLB with POSITION/NORMAL/COLOR_0 and uint16 indices."""
        assert len(self.positions) < 65536, "uint16 index limit exceeded; split primitives"
        pos = bytearray()
        nrm = bytearray()
        col = bytearray()
        mins = [float("inf")] * 3
        maxs = [float("-inf")] * 3
        for p, n, c in zip(self.positions, self.normals, self.colors):
            for i in range(3):
                pos.extend(struct.pack("<f", p[i]))
                nrm.extend(struct.pack("<f", n[i]))
                mins[i] = min(mins[i], p[i])
                maxs[i] = max(maxs[i], p[i])
            col.extend(bytes((c[0], c[1], c[2], 255)))
        idx = bytearray()
        for i in self.indices:
            idx.extend(struct.pack("<H", i))

        def pad4(b, fill=b"\x00"):
            rem = len(b) % 4
            return b + fill * (4 - rem) if rem else b

        pos_b, nrm_b, col_b, idx_b = bytes(pos), bytes(nrm), bytes(col), bytes(idx)
        bin_blob = pad4(pos_b + nrm_b + col_b + idx_b)
        off_nrm = len(pos_b)
        off_col = off_nrm + len(nrm_b)
        off_idx = off_col + len(col_b)

        gltf = {
            "asset": {"version": "2.0", "generator": "benchtwin-glb-builder"},
            "scene": 0,
            "scenes": [{"nodes": [0]}],
            "nodes": [{"mesh": 0, "name": name}],
            "meshes": [{
                "name": name,
                "primitives": [{
                    "attributes": {"POSITION": 0, "NORMAL": 1, "COLOR_0": 2},
                    "indices": 3,
                    "material": 0,
                    "mode": 4,
                }],
            }],
            "materials": [{
                "name": "vertex_color",
                "pbrMetallicRoughness": {
                    "baseColorFactor": [1, 1, 1, 1],
                    "metallicFactor": 0.08,
                    "roughnessFactor": 0.72,
                },
                "doubleSided": False,
            }],
            "buffers": [{"byteLength": len(bin_blob)}],
            "bufferViews": [
                {"buffer": 0, "byteOffset": 0, "byteLength": len(pos_b), "target": 34962},
                {"buffer": 0, "byteOffset": off_nrm, "byteLength": len(nrm_b), "target": 34962},
                {"buffer": 0, "byteOffset": off_col, "byteLength": len(col_b), "target": 34962},
                {"buffer": 0, "byteOffset": off_idx, "byteLength": len(idx_b), "target": 34963},
            ],
            "accessors": [
                {"bufferView": 0, "componentType": 5126, "count": len(self.positions),
                 "type": "VEC3", "min": mins, "max": maxs},
                {"bufferView": 1, "componentType": 5126, "count": len(self.normals), "type": "VEC3"},
                {"bufferView": 2, "componentType": 5121, "normalized": True,
                 "count": len(self.colors), "type": "VEC4"},
                {"bufferView": 3, "componentType": 5123, "count": len(self.indices),
                 "type": "SCALAR"},
            ],
        }
        json_blob = pad4(json.dumps(gltf, separators=(",", ":")).encode("utf-8"), b" ")
        total = 12 + 8 + len(json_blob) + 8 + len(bin_blob)
        with open(path, "wb") as f:
            f.write(struct.pack("<III", MAGIC, 2, total))
            f.write(struct.pack("<II", len(json_blob), CHUNK_JSON))
            f.write(json_blob)
            f.write(struct.pack("<II", len(bin_blob), CHUNK_BIN))
            f.write(bin_blob)
        return {"vertices": len(self.positions), "triangles": len(self.indices) // 3,
                "bytes": total}
