# 220 ohm Resistor (1/4 W, +/-5%) — BenchTwin component (`res_220`)

Model: `res_220.glb` · Pin map: `pins.json` · Units: mm (1 GLB unit = 1 mm)

## Spec

220 ohm, 220 ohm, 250 mW, carbon film, colour bands: #D9433B, #D9433B, #6B3F22, gold (+/-5%).

## Wire / arc notes

  Leads A = (-3.81, 0, 0), B = (3.81, 0, 0); bend either lead onto any 2.54 mm grid point.
  Arc from a GPIO to A, then from B to the LED / load; keep arcs above y = 3.7 mm.

## Wiring

  Arduino 5 V -> res_220 -> LED anode; LED cathode -> GND. Current ~ (5 - 2.0) / 220 = 13.6 mA.
