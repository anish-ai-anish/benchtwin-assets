# LM2596 Adjustable Buck Module — Spec

## Spec
- Blue PCB 43 x 21 mm, green screw terminals both ends.
- Input 4.5-35 V DC; output 1.25-30 V; max 3 A (add heatsink >1.5 A).
- Blue trimpot sets output voltage.

## Wire / arc notes
- IN+  = (-18.0, 9.75, -2.54) mm    IN-  = (-18.0, 9.75, +2.54) mm
- OUT+ = (+18.0, 9.75, -2.54) mm   OUT- = (+18.0, 9.75, +2.54) mm
- Terminal spacing 5.08 mm (2x2.54 grid).

## Wiring
- Input: battery/supply to IN+ / IN- (observe polarity!).
- Output: connect a multimeter first, adjust trimpot to target voltage
  UNDER LOAD, then connect your circuit.
- Common ground between input and output sides.
- Do not exceed 3 A; add heatsink for sustained loads.
