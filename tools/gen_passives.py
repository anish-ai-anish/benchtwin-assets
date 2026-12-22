"""Items #7-#26: breadboards, wires, passives, discrete semiconductors."""

import math

from kit import (MeshBuilder, add_tube, axial_body, dip8, pin, pins_doc,
                 radial_part, starter_md, write_item)

P = 2.54
BLACK = "#1B1E22"
SILVER = "#C3C9CE"
DARK = "#101316"
GOLD = "#D4AF37"
WHITE = "#E8ECEF"
LEAD = "#C6CCD2"
RED = "#D9433B"
GREEN = "#35C75A"
ORANGE = "#E8832A"
BROWN = "#6B3F22"


# ---------------- #7, #8 breadboards ----------------

def _breadboard(id, title, cols, width):
    m = MeshBuilder()
    half_w = width / 2.0
    m.add_box((0, 4.5, 0), (width, 9.0, 55.0), WHITE)
    m.add_plate(0, 9.02, 0, width - 4.0, 1.6, "#CFD4D8")  # centre channel
    x0 = -(cols - 1) * P / 2.0
    rows = [("a", -12.70), ("b", -10.16), ("c", -7.62), ("d", -5.08), ("e", -2.54),
            ("f", 2.54), ("g", 5.08), ("h", 7.62), ("i", 10.16), ("j", 12.70)]
    rails = [("+t", -20.32), ("-t", -22.86), ("-b", 20.32), ("+b", 22.86)]
    m.add_plate(0, 9.02, -18.9, width - 6.0, 0.35, RED)
    m.add_plate(0, 9.02, -24.3, width - 6.0, 0.35, "#2F6FD0")
    m.add_plate(0, 9.02, 18.9, width - 6.0, 0.35, "#2F6FD0")
    m.add_plate(0, 9.02, 24.3, width - 6.0, 0.35, RED)
    pins = []
    for c in range(cols):
        x = round(x0 + c * P, 2)
        for label, z in rows:
            m.add_plate(x, 9.04, z, 0.95, 0.95, DARK)
            pins.append(pin(f"{label}{c + 1}", f"terminal_strip_{label}",
                            x, 9.1, z, strip=f"{label}{c + 1}_column_{c + 1}"))
        for label, z in rails:
            m.add_plate(x, 9.04, z, 0.95, 0.95, DARK)
            role = "power_rail_positive" if label.startswith("+") else "power_rail_negative"
            pins.append(pin(f"{label}{c + 1}", role, x, 9.1, z, strip=label))
    return write_item(
        id, m,
        pins_doc(id, title, pins, grid_snap=True, pitch_mm=P, plug_y_mm=9.1,
                 notes=f"{cols} columns x 10 terminal tie points plus 4 power rails; "
                       "columns a-e and f-j are separated by the centre channel. "
                       "Each lettered column of 5 holes shares one electrical node."),
        starter_md(
            id, title,
            f"  Tie points sit on a 2.54 mm grid at y = 9.1 mm (board top = 9.0 mm).\n"
            f"  Row z: a=-12.70 ... e=-2.54, f=+2.54 ... j=+12.70; rails z=+/-20.32, +/-22.86.\n"
            f"  Column c (1..{cols}) x = {x0:.2f} + (c-1) * 2.54 mm.\n"
            "  Arc endpoints snap to any tie-point coordinate; wire body arcs above y=9.1 mm.",
            f"{cols * 10} terminal strip tie points + {cols * 4} power rail holes; "
            "2.54 mm pitch, 9 mm ABS body, ~5 A max per rail.",
            "  Insert components across the centre channel to keep rows a-e and f-j isolated.\n"
            "  Connect power rails with jumper_dupont arcs from +t/-t to +b/-b.",
        ),
        ext="md",
    )


def make_breadboard_830():
    return _breadboard("breadboard_830", "830-Point Breadboard", 61, 165.0)


def make_breadboard_400():
    return _breadboard("breadboard_400", "400-Point Half-Size Breadboard", 30, 84.2)


# ---------------- #9 flex_wire_arc ----------------

def _cubic(p0, c1, c2, p1, t):
    u = 1.0 - t
    return tuple(u ** 3 * p0[k] + 3 * u * u * t * c1[k] + 3 * u * t * t * c2[k] + t ** 3 * p1[k]
                 for k in range(3))


def make_flex_wire_arc():
    m = MeshBuilder()
    start = (-25.0, 14.0, -8.0)
    mid = (0.0, 8.0, 0.0)
    end = (25.0, 14.0, 8.0)
    sag = 6.0
    handles = [
        {"point": "start", "position": start, "handle_in": [-8.33, 4.0, -2.67],
         "handle_out": [8.33, -4.0, 2.67], "type": "Bezier", "lock": "aligned"},
        {"point": "mid", "position": mid, "handle_in": [-8.33, -2.0, -2.67],
         "handle_out": [8.33, -2.0, 2.67], "type": "Bezier", "lock": "smooth"},
        {"point": "end", "position": end, "handle_in": [-8.33, -4.0, -2.67],
         "handle_out": [8.33, 4.0, 2.67], "type": "Bezier", "lock": "aligned"},
    ]
    c1a = [start[k] + handles[0]["handle_out"][k] for k in range(3)]
    c1b = [mid[k] + handles[1]["handle_in"][k] for k in range(3)]
    c2a = [mid[k] + handles[1]["handle_out"][k] for k in range(3)]
    c2b = [end[k] + handles[2]["handle_in"][k] for k in range(3)]
    samples = []
    steps = 16
    for seg, (p0, a, b, p1) in enumerate(((start, c1a, c1b, mid), (mid, c2a, c2b, end))):
        for i in range(steps + 1):
            if seg and i == 0:
                continue
            samples.append([round(v, 3) for v in _cubic(p0, a, b, p1, i / steps)])
    add_tube(m, [tuple(p) for p in samples], 0.6, 6, RED)
    # tin-plated wire ends
    for p in (start, end):
        m.add_cylinder((p[0], p[1], p[2]), 0.72, 1.4, 6, SILVER, axis="x")

    spline = {
        "start": list(start),
        "arc": list(mid),
        "mid": list(mid),
        "end": list(end),
        "sag": sag,
        "units": "mm",
        "3ds_max_style": {
            "spline_type": "Editable Spline / Bezier",
            "interpolation": "Bezier",
            "steps": steps,
            "sag": sag,
            "adaptive_steps": True,
            "handles": handles,
            "control_points": [
                {"point": "start", "position": start, "in": handles[0]["handle_in"],
                 "out": handles[0]["handle_out"]},
                {"point": "arc", "position": mid, "in": handles[1]["handle_in"],
                 "out": handles[1]["handle_out"]},
                {"point": "end", "position": end, "in": handles[2]["handle_in"],
                 "out": handles[2]["handle_out"]},
            ],
        },
        "tube": {"radius_mm": 0.6, "radial_segments": 6, "path_segments": len(samples) - 1},
        "sample_points": samples,
        "gc": {
            "release_buffers_on_drag": True,
            "rebuild_tube_on_release": True,
            "dispose_previous_position_normal_index_buffers": True,
            "reuse_single_geometry_instance": True,
        },
    }
    pdoc = pins_doc(
        "flex_wire_arc", "Flexible Jumper Wire Arc (dynamic)",
        [pin("start", "arc_endpoint_start", *start), pin("end", "arc_endpoint_end", *end)],
        grid_snap=True, pitch_mm=P,
        notes="Dynamic part: endpoints snap to any 2.54 mm grid pin. Rebuild tube from spline_arc.json; "
              "dispose old GPU buffers before allocating new ones to avoid GC churn on Mali-G52.",
        dynamic=True, spline_arc="spline_arc.json", sag_mm=sag,
    )
    spec = starter_md(
        "flex_wire_arc", "Flexible Wire Arc",
        "  start = [-25, 14, -8], arc/mid = [0, 8, 0], end = [25, 14, 8], sag = 6.0 mm.\n"
        "  On drag: update start/end and mid (mid.y = min(start.y,end.y) - sag), then sample the\n"
        "  two 3ds Max-style Bezier segments using the in/out handles in spline_arc.json.\n"
        "  On release: rebuild the tube (6 radial segments, 0.6 mm radius), then explicitly\n"
        "  dispose() the previous Geometry / ArrayBuffers so GC can reclaim them.",
        "Spline-driven tube, radius 0.6 mm, 6 radial segments, 32 path samples, vertex-colored.",
        "  Wire endpoints attach to any pins.json socket coordinate; keep sag >= 2 mm to avoid\n"
        "  intersecting tall headers. Reuse one Float32Array scratch buffer per rebuild.",
    )
    return write_item("flex_wire_arc", m, pdoc, spec, ext="md",
                      extra_files={"spline_arc.json": spline})


# ---------------- #10 jumper_dupont ----------------

def make_jumper_dupont():
    m = MeshBuilder()
    length = 150.0
    r = length / 2.0
    add_tube(m, [(-r + 4, 2.0, 0), (0, 2.0, 0), (r - 4, 2.0, 0)], 0.55, 6, RED)
    for sgn in (-1, 1):
        m.add_box((sgn * (r - 3.0), 2.0, 0), (7.0, 2.54, 2.54), BLACK)
        m.add_box((sgn * (r - 0.6), 2.0, 0), (1.2, 0.75, 0.75), GOLD, shades=False)
    return write_item(
        "jumper_dupont", m,
        pins_doc("jumper_dupont", "DuPont Male-Male Jumper Wire (150 mm)",
                 [pin("end_a", "male_pin_a", -r, 2.0, 0), pin("end_b", "male_pin_b", r, 2.0, 0)],
                 grid_snap=True, pitch_mm=P, length_mm=length,
                 notes="Male 0.64 mm square pins; snap either end to a 2.54 mm header socket at plug_y_mm."),
        starter_md(
            "jumper_dupont", "DuPont Male-to-Male Jumper Wire",
            "  end_a = (-75, 2, 0), end_b = (75, 2, 0). On drag, bend via flex_wire_arc spline_arc.json\n"
            "  and snap pin tips to the target header coordinates.",
            "150 mm 22 AWG stranded wire, black 2.54 mm DuPont housings, gold-plated male pins.",
            "  Push end_a / end_b into female headers; never reverse 5 V into a 3.3 V-only board.",
        ),
        ext="md",
    )


# ---------------- #11-#13 resistors ----------------

def _resistor(id, value, bands, ohms, example):
    m = MeshBuilder()
    axial_body(m, 6.3, 1.25, 7.62, "#D8BD8A",
               [(-2.1, bands[0]), (-1.0, bands[1]), (0.1, bands[2]), (2.3, GOLD)])
    pins = [pin("A", "resistor_lead_non_polarized", -3.81, 0.0, 0.0),
            pin("B", "resistor_lead_non_polarized", 3.81, 0.0, 0.0)]
    return write_item(
        id, m,
        pins_doc(id, f"{value} 1/4W Axial Resistor", pins, grid_snap=True, pitch_mm=P,
                 span_mm=7.62, resistance_ohms=ohms,
                 notes="Non-polarized; lead span 7.62 mm = 3 x 2.54 mm grid holes."),
        starter_md(
            id, f"{value} Resistor (1/4 W, +/-5%)",
            "  Leads A = (-3.81, 0, 0), B = (3.81, 0, 0); bend either lead onto any 2.54 mm grid point.\n"
            f"  Arc from a GPIO to A, then from B to the LED / load; keep arcs above y = 3.7 mm.",
            f"{value}, {ohms} ohm, 250 mW, carbon film, colour bands: "
            f"{bands[0]}, {bands[1]}, {bands[2]}, gold (+/-5%).",
            example,
        ),
        ext="md",
    )


def make_res_220():
    return _resistor("res_220", "220 ohm", [RED, RED, BROWN], 220,
                     "  Arduino 5 V -> res_220 -> LED anode; LED cathode -> GND. "
                     "Current ~ (5 - 2.0) / 220 = 13.6 mA.")


def make_res_1k():
    return _resistor("res_1k", "1 kohm", [BROWN, BLACK, RED], 1000,
                     "  Use as LED current limit (~3 mA at 5 V) or NPN base resistor "
                     "(~4.3 mA base current from 5 V).")


def make_res_10k():
    return _resistor("res_10k", "10 kohm", [BROWN, BLACK, ORANGE], 10000,
                     "  Classic pull-up / pull-down: 10k from VCC to input, or GND to button input.\n"
                     "  Pairs with cap_100u for ~1 s RC timing (tau = R*C).")


# ---------------- #14-#16 capacitors & inductor ----------------

def make_cap_100u():
    m = MeshBuilder()
    radial_part(m, 3.2, 5.2, P, "#1A3D73", top_color="#C3C9CE", stripe_color=WHITE)
    m.add_plate(-0.8, 6.75, 0.0, 1.1, 0.35, DARK)  # vent score
    pins = [pin("+", "anode_positive", -1.27, 0.0, 0.0),
            pin("-", "cathode_negative", 1.27, 0.0, 0.0)]
    return write_item(
        "cap_100u", m,
        pins_doc("cap_100u", "100 uF 25V Electrolytic Capacitor", pins,
                 grid_snap=True, pitch_mm=P, capacitance_uf=100, voltage_v=25,
                 notes="POLARIZED: white stripe marks cathode (-) lead at x=+1.27 mm. Reverse voltage can burst the part."),
        starter_md(
            "cap_100u", "100 uF Electrolytic Capacitor",
            "  + = (-1.27, 0, 0), - = (1.27, 0, 0) on 2.54 mm grid; white stripe on +Z marks the -\n"
            "  lead. Route '+' arc to VCC and '-' arc to GND, never swapped.",
            "100 uF, 25 V, radial, 2.54 mm lead pitch, 6.4 x 5.2 mm can, 105 C.",
            "  Decoupling: place across VCC/GND near a regulator or motor driver.\n"
            "  With res_10k: RC time constant = 10k * 100u = 1.0 s.",
        ),
        ext="md",
    )


def make_cap_ceramic():
    m = MeshBuilder()
    m.add_cylinder((0, 4.0, 0), 2.5, 1.2, 10, ORANGE, axis="z")
    for sgn in (-1, 1):
        m.add_box((sgn * 2.54, 1.7, 0), (0.6, 3.4, 0.6), LEAD, shades=False)
    pins = [pin("A", "ceramic_lead_non_polarized", -2.54, 0.0, 0.0),
            pin("B", "ceramic_lead_non_polarized", 2.54, 0.0, 0.0)]
    return write_item(
        "cap_ceramic", m,
        pins_doc("cap_ceramic", "100 nF Ceramic Disc Capacitor", pins,
                 grid_snap=True, pitch_mm=P, span_mm=5.08, capacitance_nf=100,
                 notes="Non-polarized; 5.08 mm lead span = 2 x 2.54 mm grid holes."),
        starter_md(
            "cap_ceramic", "100 nF Ceramic Disc Capacitor",
            "  A = (-2.54, 0, 0), B = (2.54, 0, 0), non-polarized.\n"
            "  Place close to each IC's VCC/GND pins for high-frequency decoupling.",
            "100 nF (0.1 uF), 50 V, X7R ceramic disc, 5.08 mm lead span.",
            "  One 100 nF cap per IC across VCC and GND; pairs with cap_100u for bulk + bypass.",
        ),
        ext="md",
    )


def make_inductor_100u():
    m = MeshBuilder()
    for y, r, h, c in ((2.4, 4.0, 0.7, "#B56B35"), (3.2, 4.3, 0.7, "#C47B3E"),
                       (4.0, 4.3, 0.7, "#B56B35"), (4.8, 4.3, 0.7, "#C47B3E"),
                       (5.6, 4.0, 0.7, "#B56B35")):
        m.add_cylinder((0, y, 0), r, h, 12, c)
    m.add_cylinder((0, 6.3, 0), 3.7, 1.2, 12, "#33383D")
    for sgn in (-1, 1):
        m.add_box((sgn * 2.54, 1.2, 0), (0.6, 2.4, 0.6), LEAD, shades=False)
    pins = [pin("A", "inductor_lead_non_polarized", -2.54, 0.0, 0.0),
            pin("B", "inductor_lead_non_polarized", 2.54, 0.0, 0.0)]
    return write_item(
        "inductor_100u", m,
        pins_doc("inductor_100u", "100 uH Drum-Core Power Inductor", pins,
                 grid_snap=True, pitch_mm=P, inductance_uh=100,
                 notes="Non-polarized; 5.08 mm lead span on the 2.54 mm grid."),
        starter_md(
            "inductor_100u", "100 uH Inductor",
            "  A = (-2.54, 0, 0), B = (2.54, 0, 0); keep switching loops short around the coil.",
            "100 uH ferrite drum-core inductor, copper windings, ~1 A saturation.",
            "  Used in buck/boost converters with cap_100u and a fast flyback diode (diode_1n4007).",
        ),
        ext="md",
    )


# ---------------- #17-#18 diodes ----------------

def make_diode_1n4007():
    m = MeshBuilder()
    axial_body(m, 5.2, 1.35, 7.62, "#191C20", [(1.9, SILVER)])
    pins = [pin("A", "anode", -3.81, 0.0, 0.0), pin("K", "cathode_banded", 3.81, 0.0, 0.0)]
    return write_item(
        "diode_1n4007", m,
        pins_doc("diode_1n4007", "1N4007 General-Purpose Rectifier Diode", pins,
                 grid_snap=True, pitch_mm=P, span_mm=7.62,
                 notes="Silver band marks cathode (K). Forward drop ~0.7 A; 1 A, 1000 V PIV."),
        starter_md(
            "diode_1n4007", "1N4007 Rectifier Diode",
            "  A = (-3.81, 0, 0), K = (3.81, 0, 0). Silver band = K.\n"
            "  For relay/motor flyback: coil -> K, A -> GND (reverse-biased in normal operation).",
            "1 A average forward current, 1000 V reverse voltage, DO-41 axial package.",
            "  Flyback protection across inductive loads; half-wave rectification up to 1 A.",
        ),
        ext="md",
    )


def make_zener_5v1():
    m = MeshBuilder()
    axial_body(m, 4.0, 1.0, 7.62, "#B8C4C8", [(1.4, BLACK)])
    pins = [pin("A", "anode", -3.81, 0.0, 0.0), pin("K", "cathode_banded", 3.81, 0.0, 0.0)]
    return write_item(
        "zener_5v1", m,
        pins_doc("zener_5v1", "5.1V Zener Diode (0.5W)", pins,
                 grid_snap=True, pitch_mm=P, span_mm=7.62, zener_voltage_v=5.1,
                 notes="Black band marks cathode (K). Reverse-biased clamp at ~5.1 V; needs a series resistor."),
        starter_md(
            "zener_5v1", "5.1 V Zener Diode",
            "  A = (-3.81, 0, 0), K = (3.81, 0, 0). Black band = K.\n"
            "  Clamp: source -> res_1k -> K; A -> GND; tap K for the ~5.1 V reference.",
            "5.1 V nominal zener, 500 mW, DO-35 glass package.",
            "  Never connect directly across a supply without a current-limiting resistor.",
        ),
        ext="md",
    )


# ---------------- #19-#20 TO-92 transistors ----------------

def _to92(id, title, kind, leads, spec_text, wiring):
    m = MeshBuilder()
    m.add_box((0, 4.5, 0), (4.6, 4.6, 3.2), BLACK)
    m.add_plate(0, 6.81, 0, 3.6, 2.2, "#33383D")  # flat face marking
    for i, (name, _) in enumerate(leads):
        x = -2.54 + i * P
        m.add_box((x, 1.15, 0), (0.6, 2.3, 0.6), LEAD, shades=False)
    pins = [pin(name, role, -2.54 + i * P, 0.0, 0.0, to92_leg=i + 1)
            for i, (name, role) in enumerate(leads)]
    return write_item(
        id, m,
        pins_doc(id, title, pins, grid_snap=True, pitch_mm=P,
                 notes="TO-92, flat face toward -Z, leads down: E, B, C left to right on 2.54 mm grid."),
        starter_md(id, title,
                   "  E = (-2.54, 0, 0), B = (0, 0, 0), C = (2.54, 0, 0), flat face toward -Z.\n"
                   "  Base needs a series resistor (res_1k / res_10k) to limit base current.",
                   spec_text, wiring),
        ext="md",
    )


def make_npn_2n2222():
    return _to92("npn_2n2222", "2N2222 NPN Transistor", "npn",
                 [("E", "emitter"), ("B", "base"), ("C", "collector")],
                 "NPN low-power transistor, 600 mA collector, 40 V Vceo, hFE 100-300, TO-92.",
                 "  Low-side switch: E -> GND, load -> C, GPIO -> res_1k -> B.\n"
                 "  Inductive load: put diode_1n4007 across the load (K toward +V).")


def make_pnp_2n3906():
    return _to92("pnp_2n3906", "2N3906 PNP Transistor", "pnp",
                 [("E", "emitter"), ("B", "base"), ("C", "collector")],
                 "PNP small-signal transistor, 200 mA collector, 40 V Vceo, TO-92.",
                 "  High-side switch: E -> +V, load -> C, GPIO -> res_1k -> B (LOW turns it on).\n"
                 "  A GPIO at +V turns the PNP off; never drive B above E by >0.7 V.")


# ---------------- #21 MOSFET ----------------

def make_mosfet_irf540():
    m = MeshBuilder()
    m.add_box((0, 9.0, 0), (10.0, 13.0, 4.6), BLACK)
    m.add_box((0, 9.0, 2.9), (10.0, 13.0, 1.2), SILVER)  # metal tab
    m.add_cylinder((0, 12.5, 3.55), 1.6, 0.2, 10, DARK, axis="z")
    for i, name in enumerate(("G", "D", "S")):
        x = -2.54 + i * P
        m.add_box((x, 1.3, 0), (0.8, 2.6, 0.6), LEAD, shades=False)
    pins = [pin("G", "gate", -2.54, 0.0, 0.0),
            pin("D", "drain", 0.0, 0.0, 0.0),
            pin("S", "source", 2.54, 0.0, 0.0)]
    return write_item(
        "mosfet_irf540", m,
        pins_doc("mosfet_irf540", "IRF540 N-Channel MOSFET (TO-220)", pins,
                 grid_snap=True, pitch_mm=P,
                 notes="Front face (-Z), leads down: G, D, S. Gate needs a 10k pull-down (res_10k) to stay off."),
        starter_md(
            "mosfet_irf540", "IRF540 N-Channel Power MOSFET",
            "  G = (-2.54, 0, 0), D = (0, 0, 0), S = (2.54, 0, 0); tab is electrically D.\n"
            "  Place res_10k from G to GND and ~100 ohm series from GPIO to G.",
            "100 V, 33 A (with heatsink), Rds(on) ~0.044 ohm, standard-level gate (not logic-level).",
            "  Low-side switch: S -> GND, load -> D; drive G with 10 V for full enhancement.\n"
            "  Add diode_1n4007 across inductive loads.",
        ),
        ext="md",
    )


# ---------------- #22 NE555 DIP-8 ----------------

def make_ne555_ic():
    m = MeshBuilder()
    coords = dip8(m)
    names = {1: ("GND", "ground"), 2: ("TRIG", "trigger (< 1/3 VCC starts output)"),
             3: ("OUT", "push-pull output, ~200 mA"), 4: ("RESET", "active-low reset, tie to VCC"),
             5: ("CTRL", "control voltage, bypass with 10 nF"),
             6: ("THRES", "threshold (> 2/3 VCC ends output)"),
             7: ("DISCH", "discharge transistor collector"), 8: ("VCC", "4.5-16V supply")}
    pins = [pin(names[n][0], names[n][1], x, y, z, dip_pin=n) for n, x, y, z in coords]
    return write_item(
        "ne555_ic", m,
        pins_doc("ne555_ic", "NE555 Timer IC (DIP-8)", pins,
                 notes="DIP-8, 2.54 mm pitch, notch at -X end; pin 1 at (-3.81, 0, +4.2)."),
        starter_md(
            "ne555_ic", "NE555 Precision Timer",
            "  DIP-8 on 2.54 mm grid; notch at -X. VCC = (-3.81, 0, -4.2), GND = (3.81, 0, 4.2).\n"
            "  Astable arcs: VCC -> RA -> pin7 -> RB -> pins 2+6 -> cap_100u -> GND.",
            "4.5-16 V supply, ~200 mA output drive, astable / monostable / Schmitt trigger.",
            "  Astable f ≈ 1.44 / ((RA + 2*RB) * C). Bypass pin 5 with 10 nF to GND.\n"
            "  Tie pin 4 (RESET) to VCC to prevent spurious resets.",
        ),
        ext="md",
    )


# ---------------- #23-#24 5mm LEDs ----------------

def _led(id, title, color, vf, current_ma):
    m = MeshBuilder()
    m.add_cylinder((0, 2.4, 0), 2.9, 1.0, 12, color)          # flange
    m.add_cylinder((0, 5.3, 0), 2.5, 4.8, 12, color)          # body
    m.add_cylinder((0, 8.3, 0), 1.7, 1.2, 10, color)          # dome
    m.add_plate(0, 1.95, 0, 3.8, 0.4, "#2A2E33")             # cathode flat marking
    for sgn in (-1, 1):
        m.add_box((sgn * 1.27, 0.95, 0), (0.6, 1.9, 0.6), LEAD, shades=False)
    pins = [pin("A", "anode_positive_longer_lead", -1.27, 0.0, 0.0),
            pin("K", "cathode_negative_flat_side", 1.27, 0.0, 0.0)]
    return write_item(
        id, m,
        pins_doc(id, title, pins, grid_snap=True, pitch_mm=P, forward_voltage_v=vf,
                 forward_current_ma=current_ma,
                 notes="A = (-1.27, 0, 0) longer lead; K = (1.27, 0, 0) flat side on flange. Always use a series resistor."),
        starter_md(
            id, title,
            "  A = (-1.27, 0, 0), K = (1.27, 0, 0); flat flange edge marks K.\n"
            f"  Arc from GPIO -> res_220 -> A, and K -> GND. Vf ~ {vf} V at {current_ma} mA.",
            f"5 mm through-hole LED, {color}, Vf ≈ {vf} V at {current_ma} mA, 2.54 mm lead pitch.",
            "  Never connect directly to a supply without a resistor: (VCC - Vf) / I limits current.",
        ),
        ext="md",
    )


def make_led_red():
    return _led("led_red", "5mm Red LED", "#E23B32", 2.0, 20)


def make_led_green():
    return _led("led_green", "5mm Green LED", "#35C75A", 2.2, 20)


# ---------------- #25 tactile button ----------------

def make_btn_tact():
    m = MeshBuilder()
    m.add_box((0, 2.2, 0), (6.0, 2.8, 6.0), BLACK)
    m.add_box((0, 4.6, 0), (3.4, 2.0, 3.4), WHITE)
    m.add_cylinder((0, 5.7, 0), 1.2, 0.3, 8, "#C8CDD2")
    for x in (-3.25, 3.25):
        for z in (-2.25, 2.25):
            m.add_box((x, 0.5, z), (0.6, 1.0, 0.6), LEAD, shades=False)
    pins = [pin("1", "switch_contact_A", -3.25, 0.0, 2.25),
            pin("2", "switch_contact_A", 3.25, 0.0, 2.25),
            pin("3", "switch_contact_B", -3.25, 0.0, -2.25),
            pin("4", "switch_contact_B", 3.25, 0.0, -2.25)]
    return write_item(
        "btn_tact", m,
        pins_doc("btn_tact", "6x6mm Tactile Pushbutton", pins, grid_snap=False, pitch_mm=None,
                 notes="Non-2.54 footprint: 6.5 mm (X) x 4.5 mm (Z) leg spacing. Pins 1-2 and 3-4 are internally paired; press bridges A and B."),
        starter_md(
            "btn_tact", "6x6 mm Tactile Switch",
            "  Legs at x = +/-3.25, z = +/-2.25 mm (6.5 x 4.5 mm, NOT on a 2.54 mm grid).\n"
            "  Use INPUT_PULLUP: wire one side to GPIO, the opposite side to GND.",
            "Momentary normally-open SPST, 6 x 6 x 4.3 mm body, ~50 mA contact rating.",
            "  GPIO INPUT_PULLUP -> pin 1; pin 3 -> GND. Detect LOW = pressed, debounce 20-50 ms.",
        ),
        ext="md",
    )


# ---------------- #26 potentiometer ----------------

def make_pot_10k():
    m = MeshBuilder()
    m.add_box((0, 5.0, 0), (10.0, 8.0, 9.0), "#1E4F9E")
    m.add_cylinder((0, 6.0, 6.5), 2.0, 5.0, 10, SILVER, axis="z")
    m.add_box((0, 6.0, 9.1), (2.6, 0.8, 0.6), WHITE, shades=False)  # pointer
    for i in range(3):
        x = -2.54 + i * P
        m.add_box((x, 0.8, 0), (0.6, 1.6, 0.6), LEAD, shades=False)
    pins = [pin("1", "CCW_end_GND", -2.54, 0.0, 0.0),
            pin("2", "WIPER_output", 0.0, 0.0, 0.0),
            pin("3", "CW_end_VCC", 2.54, 0.0, 0.0)]
    return write_item(
        "pot_10k", m,
        pins_doc("pot_10k", "10 kOhm Rotary Potentiometer", pins, grid_snap=True, pitch_mm=P,
                 notes="3 pins on 2.54 mm grid: 1 = CCW, 2 = wiper, 3 = CW (shaft toward +Z)."),
        starter_md(
            "pot_10k", "10 kOhm Rotary Potentiometer",
            "  1 = (-2.54, 0, 0), 2 = (0, 0, 0) wiper, 3 = (2.54, 0, 0).\n"
            "  Arc 1 -> GND, 3 -> VCC, 2 -> analogue input (A0 on arduino_uno).",
            "10 kOhm linear rotary potentiometer, 3 terminals, panel-mount shaft.",
            "  Voltage divider: Vwiper = VCC * R_lower / 10k. Add cap_ceramic on wiper for noise filtering.",
        ),
        ext="md",
    )


def run():
    for fn in (make_breadboard_830, make_breadboard_400, make_flex_wire_arc,
               make_jumper_dupont, make_res_220, make_res_1k, make_res_10k,
               make_cap_100u, make_cap_ceramic, make_inductor_100u,
               make_diode_1n4007, make_zener_5v1, make_npn_2n2222, make_pnp_2n3906,
               make_mosfet_irf540, make_ne555_ic, make_led_red, make_led_green,
               make_btn_tact, make_pot_10k):
        print(fn())


if __name__ == "__main__":
    run()
