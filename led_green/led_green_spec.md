# 5mm Green LED — BenchTwin component (`led_green`)

Model: `led_green.glb` · Pin map: `pins.json` · Units: mm (1 GLB unit = 1 mm)

## Spec

5 mm through-hole LED, #35C75A, Vf ≈ 2.2 V at 20 mA, 2.54 mm lead pitch.

## Wire / arc notes

  A = (-1.27, 0, 0), K = (1.27, 0, 0); flat flange edge marks K.
  Arc from GPIO -> res_220 -> A, and K -> GND. Vf ~ 2.2 V at 20 mA.

## Wiring

  Never connect directly to a supply without a resistor: (VCC - Vf) / I limits current.
