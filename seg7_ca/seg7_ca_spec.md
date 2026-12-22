# 0.56" Common-Anode 7-Segment Display — Spec

## Spec
- Red CA digit, black epoxy body 12.7 x 19 x 8 mm.
- 10 DIP pins, 2.54 mm pitch, two rows at z = +7.62 and z = -7.62.
- Pinout (top view): 1=E 2=D 3=CA 4=C 5=DP / 6=B 7=A 8=CA 9=F 10=G.
- Vf ~2.0 V, If ~20 mA per segment.

## Wire / arc notes
- Row z=+7.62: x=-5.08,-2.54,0,2.54,5.08 (pins 1-5).
- Row z=-7.62: same x positions (pins 6-10).
- Route flex_wire_arc from each pin tip to driver pins/resistors.

## Wiring
- Pins 3 and 8 (CA) -> +5 V.
- Each segment cathode (A-G, DP) -> res_220 -> Arduino digital pin.
- Segment lights when its pin is LOW (sink current), off when HIGH.
- Do NOT drive a segment pin directly to +5 V without a resistor.
