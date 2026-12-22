# 100 uF Electrolytic Capacitor — BenchTwin component (`cap_100u`)

Model: `cap_100u.glb` · Pin map: `pins.json` · Units: mm (1 GLB unit = 1 mm)

## Spec

100 uF, 25 V, radial, 2.54 mm lead pitch, 6.4 x 5.2 mm can, 105 C.

## Wire / arc notes

  + = (-1.27, 0, 0), - = (1.27, 0, 0) on 2.54 mm grid; white stripe on +Z marks the -
  lead. Route '+' arc to VCC and '-' arc to GND, never swapped.

## Wiring

  Decoupling: place across VCC/GND near a regulator or motor driver.
  With res_10k: RC time constant = 10k * 100u = 1.0 s.
