# IRF540 N-Channel Power MOSFET — BenchTwin component (`mosfet_irf540`)

Model: `mosfet_irf540.glb` · Pin map: `pins.json` · Units: mm (1 GLB unit = 1 mm)

## Spec

100 V, 33 A (with heatsink), Rds(on) ~0.044 ohm, standard-level gate (not logic-level).

## Wire / arc notes

  G = (-2.54, 0, 0), D = (0, 0, 0), S = (2.54, 0, 0); tab is electrically D.
  Place res_10k from G to GND and ~100 ohm series from GPIO to G.

## Wiring

  Low-side switch: S -> GND, load -> D; drive G with 10 V for full enhancement.
  Add diode_1n4007 across inductive loads.
