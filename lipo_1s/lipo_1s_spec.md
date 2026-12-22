# 1S 3.7V LiPo Pouch — Spec

## Spec
- Pouch cell ~40 x 20 x 6 mm, nominal 3.7 V (4.2 V full, 3.0 V cutoff).
- White JST-PH connector, 2.0 mm pitch (NOT 2.54 mm breadboard grid).

## Wire / arc notes
- + = (21.0, 2.0, -1.0) mm, - = (21.0, 2.0, +1.0) mm (contact tips).
- Route flex_wire_arc from JST contacts to your circuit; do not force into breadboard.

## Wiring
- Discharge: feed a buck/boost or regulator; never below 3.0 V per cell.
- Charge: TP4056 module (1A) or dedicated LiPo charger ONLY.
- Add a low-voltage cutoff or monitor cell voltage with a voltage divider.
- SAFETY: never short, puncture, bend, over-discharge, or charge unattended.
  Store at ~3.8 V in a fire-safe bag.
