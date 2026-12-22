# 2N2222 NPN Transistor — BenchTwin component (`npn_2n2222`)

Model: `npn_2n2222.glb` · Pin map: `pins.json` · Units: mm (1 GLB unit = 1 mm)

## Spec

NPN low-power transistor, 600 mA collector, 40 V Vceo, hFE 100-300, TO-92.

## Wire / arc notes

  E = (-2.54, 0, 0), B = (0, 0, 0), C = (2.54, 0, 0), flat face toward -Z.
  Base needs a series resistor (res_1k / res_10k) to limit base current.

## Wiring

  Low-side switch: E -> GND, load -> C, GPIO -> res_1k -> B.
  Inductive load: put diode_1n4007 across the load (K toward +V).
