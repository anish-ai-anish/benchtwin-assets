"""Fix inverted triangle winding in streamed GLBs so it matches stored NORMAL.

Swaps index order for triangles whose geometric cross product opposes their
vertex normal; leaves POSITION/NORMAL/COLOR_0 untouched.
"""

import json
import struct
import sys


def repair(path):
    d = bytearray(open(path, "rb").read())
    magic, ver, total = struct.unpack_from("<III", d, 0)
    assert magic == 0x46546C67 and ver == 2 and total == len(d)
    jl, jt = struct.unpack_from("<II", d, 12)
    g = json.loads(d[20:20 + jl])
    bo = 20 + jl
    bl, bt = struct.unpack_from("<II", d, bo)
    assert jt == 0x4E4F534A and bt == 0x004E4942

    def view(i):
        v = g["bufferViews"][i]
        return bo + 8 + v["byteOffset"], v["byteLength"]

    po, plen = view(0)
    no, _ = view(1)
    io, ilen = view(3)
    count = g["accessors"][0]["count"]
    pos = d[po:po + count * 12]
    nrm = d[no:no + count * 12]

    fixed = 0
    for t in range(0, ilen, 6):
        i0, i1, i2 = struct.unpack_from("<HHH", d, io + t)
        p = [struct.unpack_from("<fff", pos, i * 12) for i in (i0, i1, i2)]
        n = struct.unpack_from("<fff", nrm, i0 * 12)
        e1 = [p[1][k] - p[0][k] for k in range(3)]
        e2 = [p[2][k] - p[0][k] for k in range(3)]
        cr = (e1[1] * e2[2] - e1[2] * e2[1],
              e1[2] * e2[0] - e1[0] * e2[2],
              e1[0] * e2[1] - e1[1] * e2[0])
        if sum(cr[k] * n[k] for k in range(3)) < 0:
            struct.pack_into("<HHH", d, io + t, i0, i2, i1)
            fixed += 1
    if fixed:
        open(path, "wb").write(d)
    return fixed


if __name__ == "__main__":
    for p in sys.argv[1:]:
        print(p, "flipped", repair(p))
