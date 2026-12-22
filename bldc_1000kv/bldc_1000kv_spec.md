# 2212 1000KV Brushless Outrunner — Spec

## Spec
- Bell diameter 28 mm, height 18 mm; 2212 stator; 1000 KV.
- 3 phase wires (yellow/blue/brown) exiting at bottom, 2.54 mm grid.

## Wire / arc notes
- A = (-2.54, 0, 12.0) mm, B = (0, 0, 12.0) mm, C = (+2.54, 0, 12.0) mm.
- Route flex_wire_arc from wire tips to ESC 3-phase outputs.

## Wiring
- REQUIRES a 3-phase ESC (e.g. 30A) driven by servo-style PWM (1-2 ms).
- NEVER connect phases to DC or to an L298N H-bridge.
- Swap any two phases to reverse rotation.
- Power ESC from suitable LiPo (e.g. 3S for 1000KV props).
