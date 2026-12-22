# Flexible Wire Arc — BenchTwin component (`flex_wire_arc`)

Model: `flex_wire_arc.glb` · Pin map: `pins.json` · Units: mm (1 GLB unit = 1 mm)

## Spec

Spline-driven tube, radius 0.6 mm, 6 radial segments, 32 path samples, vertex-colored.

## Wire / arc notes

  start = [-25, 14, -8], arc/mid = [0, 8, 0], end = [25, 14, 8], sag = 6.0 mm.
  On drag: update start/end and mid (mid.y = min(start.y,end.y) - sag), then sample the
  two 3ds Max-style Bezier segments using the in/out handles in spline_arc.json.
  On release: rebuild the tube (6 radial segments, 0.6 mm radius), then explicitly
  dispose() the previous Geometry / ArrayBuffers so GC can reclaim them.

## Wiring

  Wire endpoints attach to any pins.json socket coordinate; keep sag >= 2 mm to avoid
  intersecting tall headers. Reuse one Float32Array scratch buffer per rebuild.
