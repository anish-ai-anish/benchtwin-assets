# 2N3906 PNP Transistor — BenchTwin component (`pnp_2n3906`)

Model: `pnp_2n3906.glb` · Pin map: `pins.json` · Units: mm (1 GLB unit = 1 mm)

## Spec

PNP small-signal transistor, 200 mA collector, 40 V Vceo, TO-92.

## Wire / arc notes

  E = (-2.54, 0, 0), B = (0, 0, 0), C = (2.54, 0, 0), flat face toward -Z.
  Base needs a series resistor (res_1k / res_10k) to limit base current.

## Wiring

  High-side switch: E -> +V, load -> C, GPIO -> res_1k -> B (LOW turns it on).
  A GPIO at +V turns the PNP off; never drive B above E by >0.7 V.
