# LDR 5mm (CdS Photoresistor) — Spec

## Spec
- Non-polarized resistive light sensor, 5 mm disc package.
- Resistance: ~1 kΩ in bright light, up to ~10 MΩ in darkness.
- Max voltage: ~150 V (use at 5 V logic levels here).

## Wire / arc notes
- A = (-1.27, 0, 0) mm, B = (+1.27, 0, 0) mm (lead tips).
- Route flex_wire_arc from each lead tip to breadboard rows.

## Wiring
Voltage divider with res_10k:
```
5V --- LDR(A) ---+--- 10k --- GND
                 |
              A0 (analog read)
```
Light -> LDR low -> A0 near 0 V. Dark -> A0 near 5 V.
Never connect LDR directly across supply without the series resistor.
