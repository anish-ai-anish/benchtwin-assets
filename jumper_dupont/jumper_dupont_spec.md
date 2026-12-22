# DuPont Male-to-Male Jumper Wire — BenchTwin component (`jumper_dupont`)

Model: `jumper_dupont.glb` · Pin map: `pins.json` · Units: mm (1 GLB unit = 1 mm)

## Spec

150 mm 22 AWG stranded wire, black 2.54 mm DuPont housings, gold-plated male pins.

## Wire / arc notes

  end_a = (-75, 2, 0), end_b = (75, 2, 0). On drag, bend via flex_wire_arc spline_arc.json
  and snap pin tips to the target header coordinates.

## Wiring

  Push end_a / end_b into female headers; never reverse 5 V into a 3.3 V-only board.
