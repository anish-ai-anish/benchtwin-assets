# 10 kOhm Rotary Potentiometer — BenchTwin component (`pot_10k`)

Model: `pot_10k.glb` · Pin map: `pins.json` · Units: mm (1 GLB unit = 1 mm)

## Spec

10 kOhm linear rotary potentiometer, 3 terminals, panel-mount shaft.

## Wire / arc notes

  1 = (-2.54, 0, 0), 2 = (0, 0, 0) wiper, 3 = (2.54, 0, 0).
  Arc 1 -> GND, 3 -> VCC, 2 -> analogue input (A0 on arduino_uno).

## Wiring

  Voltage divider: Vwiper = VCC * R_lower / 10k. Add cap_ceramic on wiper for noise filtering.
