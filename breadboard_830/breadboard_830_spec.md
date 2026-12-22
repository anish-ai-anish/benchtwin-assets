# 830-Point Breadboard — BenchTwin component (`breadboard_830`)

Model: `breadboard_830.glb` · Pin map: `pins.json` · Units: mm (1 GLB unit = 1 mm)

## Spec

610 terminal strip tie points + 244 power rail holes; 2.54 mm pitch, 9 mm ABS body, ~5 A max per rail.

## Wire / arc notes

  Tie points sit on a 2.54 mm grid at y = 9.1 mm (board top = 9.0 mm).
  Row z: a=-12.70 ... e=-2.54, f=+2.54 ... j=+12.70; rails z=+/-20.32, +/-22.86.
  Column c (1..61) x = -76.20 + (c-1) * 2.54 mm.
  Arc endpoints snap to any tie-point coordinate; wire body arcs above y=9.1 mm.

## Wiring

  Insert components across the centre channel to keep rows a-e and f-j isolated.
  Connect power rails with jumper_dupont arcs from +t/-t to +b/-b.
