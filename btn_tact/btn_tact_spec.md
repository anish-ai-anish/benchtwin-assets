# 6x6 mm Tactile Switch — BenchTwin component (`btn_tact`)

Model: `btn_tact.glb` · Pin map: `pins.json` · Units: mm (1 GLB unit = 1 mm)

## Spec

Momentary normally-open SPST, 6 x 6 x 4.3 mm body, ~50 mA contact rating.

## Wire / arc notes

  Legs at x = +/-3.25, z = +/-2.25 mm (6.5 x 4.5 mm, NOT on a 2.54 mm grid).
  Use INPUT_PULLUP: wire one side to GPIO, the opposite side to GND.

## Wiring

  GPIO INPUT_PULLUP -> pin 1; pin 3 -> GND. Detect LOW = pressed, debounce 20-50 ms.
