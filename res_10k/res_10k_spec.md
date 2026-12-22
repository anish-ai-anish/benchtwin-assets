# 10 kohm Resistor (1/4 W, +/-5%) — BenchTwin component (`res_10k`)

Model: `res_10k.glb` · Pin map: `pins.json` · Units: mm (1 GLB unit = 1 mm)

## Spec

10 kohm, 10000 ohm, 250 mW, carbon film, colour bands: #6B3F22, #1B1E22, #E8832A, gold (+/-5%).

## Wire / arc notes

  Leads A = (-3.81, 0, 0), B = (3.81, 0, 0); bend either lead onto any 2.54 mm grid point.
  Arc from a GPIO to A, then from B to the LED / load; keep arcs above y = 3.7 mm.

## Wiring

  Classic pull-up / pull-down: 10k from VCC to input, or GND to button input.
  Pairs with cap_100u for ~1 s RC timing (tau = R*C).
