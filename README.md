# BenchTwin Component Assets

On-demand 3-file WebGL workbench asset pack for low-end Android (Helio G80 / Mali-G52 MC2).
Each component folder is self-contained and streamed individually — no bundled meshes.

## Folder format

```
<id>/
  <id>.glb            low-poly vertex-colored glTF 2.0 binary, < 250 KB, no textures
  pins.json           pin names, roles, 3D coords, grid_snap / pitch_mm
  <id>_starter.ino    starter sketch + wire/arc notes (.py / .md where appropriate)
```

`flex_wire_arc` additionally ships `spline_arc.json` (start, arc/mid, end, sag, 3ds Max-style
control handles) so the bench can rebuild the tube on drag and release old GC buffers.

## Conventions

- **Units: millimetres** in both GLB and `pins.json` (1 GLB unit = 1 mm), so pin coordinates
  attach to mesh geometry with no scale conversion. glTF files are vertex-colored (`COLOR_0`,
  linear ubyte4), single mesh / single primitive, flat normals, `uint16` indices.
- **Axes:** X = left→right, Y = up (component underside = 0), Z = top→bottom in top-down view.
- **Grid:** `grid_snap: true`, `pitch_mm: 2.54` where 2.54 mm headers are present.
- **Size budget:** < 250 KB per GLB, no textures > 512 px (currently zero textures).

## Queue (40 / 40 complete)

| # | id | # | id | # | id | # | id |
|---|---|---|---|---|---|---|---|
| 1 | arduino_uno ✅ | 11 | res_220 ✅ | 21 | mosfet_irf540 ✅ | 31 | oled_ssd1306 ✅ |
| 2 | arduino_nano ✅ | 12 | res_1k ✅ | 22 | ne555_ic ✅ | 32 | seg7_ca ✅ |
| 3 | esp32_s3 ✅ | 13 | res_10k ✅ | 23 | led_red ✅ | 33 | buzzer_5v ✅ |
| 4 | rp_pico ✅ | 14 | cap_100u ✅ | 24 | led_green ✅ | 34 | lipo_1s ✅ |
| 5 | stm32_blue ✅ | 15 | cap_ceramic ✅ | 25 | btn_tact ✅ | 35 | batt_9v ✅ |
| 6 | attiny85 ✅ | 16 | inductor_100u ✅ | 26 | pot_10k ✅ | 36 | buck_lm2596 ✅ |
| 7 | breadboard_830 ✅ | 17 | diode_1n4007 ✅ | 27 | hc_sr04 ✅ | 37 | bldc_1000kv ✅ |
| 8 | breadboard_400 ✅ | 18 | zener_5v1 ✅ | 28 | mpu6050 ✅ | 38 | servo_sg90 ✅ |
| 9 | flex_wire_arc ✅ | 19 | npn_2n2222 ✅ | 29 | dht22 ✅ | 39 | l298n ✅ |
| 10 | jumper_dupont ✅ | 20 | pnp_2n3906 ✅ | 30 | ldr_5mm ✅ | 40 | relay_5v ✅ |

## Root files

- `manifest.json` — 40 entries with `glb`, `pins`, `starter` (and `spline_arc` for #9) paths for on-demand streaming.
- `index.html`, `style.css`, `app.js` — the 3-file lightweight BenchTwin workbench.

## Tools

`tools/glb_builder.py` — stdlib-only GLB writer (boxes, cylinders, vertex colors).
`tools/check_glb.py` — validates GLB structure, size, and triangle winding.
`tools/repair_glb_winding.py` — aligns triangle winding with stored normals.
`tools/make_arduino_uno.py`, `tools/gen_boards.py`, `tools/gen_passives.py`, `tools/gen_modules.py` — deterministic recipes for items 1-26 (and 27-40).
