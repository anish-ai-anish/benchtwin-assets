"""Validate a generated GLB: header, chunk sizes, accessor counts, winding vs normals, size."""

import json
import struct
import sys


def check(path, max_bytes=250 * 1024):
    d = open(path, "rb").read()
    magic, ver, total = struct.unpack_from("<III", d, 0)
    assert magic == 0x46546C67 and ver == 2 and total == len(d), "bad GLB header/length"
    jl, jt = struct.unpack_from("<II", d, 12)
    assert jt == 0x4E4F534A
    g = json.loads(d[20:20 + jl])
    bo = 20 + jl
    bl, bt = struct.unpack_from("<II", d, bo)
    assert bt == 0x004E4942 and bo + 8 + bl == len(d), "bad BIN chunk"
    assert len(d) <= max_bytes, f"over size limit: {len(d)} > {max_bytes}"

    acc = g["accessors"]
    bv = g["bufferViews"]
    count = acc[0]["count"]
    assert acc[1]["count"] == count and acc[2]["count"] == count
    assert acc[3]["count"] == count % 3 * 0 + (count // 3) * 3  # triangles only

    def blob(i):
        v = bv[i]
        start = bo + 8 + v["byteOffset"]
        return d[start:start + v["byteLength"]]

    pos = blob(0)
    nrm = blob(1)
    idx = blob(3)
    bad = 0
    for t in range(0, len(idx), 6):
        i0, i1, i2 = struct.unpack_from("<HHH", idx, t)
        p = [struct.unpack_from("<fff", pos, i * 12) for i in (i0, i1, i2)]
        n = struct.unpack_from("<fff", nrm, i0 * 12)
        e1 = [p[1][k] - p[0][k] for k in range(3)]
        e2 = [p[2][k] - p[0][k] for k in range(3)]
        cr = (e1[1] * e2[2] - e1[2] * e2[1],
              e1[2] * e2[0] - e1[0] * e2[2],
              e1[0] * e2[1] - e1[1] * e2[0])
        if sum(cr[k] * n[k] for k in range(3)) <= 0:
            bad += 1
    assert bad == 0, f"{bad} inward-wound triangles"
    print(f"OK {path}: {len(d)} bytes, {count} verts, {len(idx)//6} tris, bounds {acc[0]['min']}..{acc[0]['max']}")


if __name__ == "__main__":
    for p in sys.argv[1:]:
        check(p)
