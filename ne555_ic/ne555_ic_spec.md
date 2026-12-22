# NE555 Precision Timer — BenchTwin component (`ne555_ic`)

Model: `ne555_ic.glb` · Pin map: `pins.json` · Units: mm (1 GLB unit = 1 mm)

## Spec

4.5-16 V supply, ~200 mA output drive, astable / monostable / Schmitt trigger.

## Wire / arc notes

  DIP-8 on 2.54 mm grid; notch at -X. VCC = (-3.81, 0, -4.2), GND = (3.81, 0, 4.2).
  Astable arcs: VCC -> RA -> pin7 -> RB -> pins 2+6 -> cap_100u -> GND.

## Wiring

  Astable f ≈ 1.44 / ((RA + 2*RB) * C). Bypass pin 5 with 10 nF to GND.
  Tie pin 4 (RESET) to VCC to prevent spurious resets.
