# 1 kohm Resistor (1/4 W, +/-5%) — BenchTwin component (`res_1k`)

Model: `res_1k.glb` · Pin map: `pins.json` · Units: mm (1 GLB unit = 1 mm)

## Spec

1 kohm, 1000 ohm, 250 mW, carbon film, colour bands: #6B3F22, #1B1E22, #D9433B, gold (+/-5%).

## Wire / arc notes

  Leads A = (-3.81, 0, 0), B = (3.81, 0, 0); bend either lead onto any 2.54 mm grid point.
  Arc from a GPIO to A, then from B to the LED / load; keep arcs above y = 3.7 mm.

## Wiring

  Use as LED current limit (~3 mA at 5 V) or NPN base resistor (~4.3 mA base current from 5 V).
