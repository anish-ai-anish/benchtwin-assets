# 9V PP3 Alkaline Battery — Spec

## Spec
- Rectangular 26.5 x 17.5 x 48.5 mm body, copper top band.
- Two snap terminals on top, 14 mm apart.
- Nominal 9 V; fresh cell measures ~9.4-9.6 V.

## Wire / arc notes
- + = (-7.0, 49.4, 0.0) mm, - = (+7.0, 49.4, 0.0) mm (snap tops).

## Wiring
- Do NOT feed 9 V directly into MCU logic (5 V/3.3 V max).
- Use a buck regulator (e.g. LM2596) or linear regulator with headroom.
- Snap polarity: smaller male snap = +, larger female snap = -.
- Capacity ~500-600 mAh; avoid high-current loads.
