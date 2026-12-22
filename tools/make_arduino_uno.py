"""Generate item #1: arduino_uno (Arduino Uno R3) GLB + pins.json.

Run: python3 tools/make_arduino_uno.py
Units: mm. GLB geometry and pins.json share the exact pin coordinates.
"""

import json
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from glb_builder import MeshBuilder

OUT = os.path.join(os.path.dirname(__file__), "..", "arduino_uno")
os.makedirs(OUT, exist_ok=True)

BOARD_W, BOARD_D, PCB_T = 68.6, 53.4, 1.6
TOP_Z, BOT_Z = -22.86, 22.86
HEADER_TOP_Y, PLUG_Y = 10.1, 10.4
PITCH = 2.54

TOP_PINS = [
    ("D0", "digital / UART RX", "digital_top", "RX0"),
    ("D1", "digital / UART TX", "digital_top", "TX0"),
    ("D2", "digital / ext int0", "digital_top", ""),
    ("D3", "digital PWM / ext int1", "digital_top", "~"),
    ("D4", "digital", "digital_top", ""),
    ("D5", "digital PWM", "digital_top", "~"),
    ("D6", "digital PWM", "digital_top", "~"),
    ("D7", "digital", "digital_top", ""),
    ("D8", "digital", "digital_top", ""),
    ("D9", "digital PWM", "digital_top", "~"),
    ("D10", "digital PWM / SPI SS", "digital_top", "~"),
    ("D11", "digital PWM / SPI MOSI", "digital_top", "~"),
    ("D12", "digital / SPI MISO", "digital_top", ""),
    ("D13", "digital / SPI SCK / onboard LED", "digital_top", ""),
    ("GND", "ground", "digital_top", ""),
    ("AREF", "analog reference input", "digital_top", ""),
]

POWER_PINS = [
    ("NC", "not connected (rev3 pad)", "power_bottom", "IOREF on R3"),
    ("IOREF", "logic level reference (5V)", "power_bottom", ""),
    ("RESET", "active-low MCU reset", "power_bottom", ""),
    ("3V3", "3.3V regulated output (150 mA max)", "power_bottom", ""),
    ("5V", "5V regulated output / USB feed", "power_bottom", ""),
    ("GND", "ground", "power_bottom", ""),
    ("GND", "ground", "power_bottom", ""),
    ("VIN", "7-12V unregulated input", "power_bottom", ""),
]

ANALOG_PINS = [
    ("A0", "analog input / ADC0", "analog_bottom", ""),
    ("A1", "analog input / ADC1", "analog_bottom", ""),
    ("A2", "analog input / ADC2", "analog_bottom", ""),
    ("A3", "analog input / ADC3", "analog_bottom", ""),
    ("A4", "analog input / ADC4 / I2C SDA", "analog_bottom", "SDA"),
    ("A5", "analog input / ADC5 / I2C SCL", "analog_bottom", "SCL"),
]


def build():
    m = MeshBuilder()
    TEAL = "#00879D"
    BLACK = "#1B1E22"
    SILVER = "#C3C9CE"
    DARK = "#101316"
    GOLD = "#D8B25B"
    WHITE = "#E8ECEF"
    RED = "#D9433B"
    GREEN = "#3AC96B"
    AMBER = "#E8A93B"

    # --- PCB + mounting holes ---
    m.add_box((0, PCB_T / 2, 0), (BOARD_W, PCB_T, BOARD_D), TEAL)
    for x in (-30.0, 30.0):
        for z in (-22.5, 22.5):
            m.add_cylinder((x, PCB_T + 0.03, z), 2.7, 0.06, 8, SILVER)
            m.add_cylinder((x, PCB_T + 0.08, z), 1.55, 0.08, 8, DARK)

    # --- USB Type-B connector (left edge) ---
    m.add_box((-38.6, 6.2, -1.0), (10.8, 10.4, 15.4), SILVER)
    m.add_box((-44.1, 6.2, -1.0), (0.35, 7.8, 11.8), DARK)
    m.add_box((-43.85, 6.2, -1.0), (0.3, 2.0, 8.0), "#6E777E")
    m.add_box((-33.4, 3.0, -1.0), (2.0, 3.0, 13.0), "#9EA6AC")

    # --- DC barrel jack (bottom-left) ---
    m.add_box((-27.6, 7.4, 19.9), (13.4, 11.0, 15.6), BLACK)
    m.add_cylinder((-27.6, 7.4, 27.75), 3.3, 0.25, 10, DARK, axis="z")
    m.add_cylinder((-27.6, 7.4, 27.9), 1.1, 0.2, 8, GOLD, axis="z")

    # --- Female header strips + per-pin contacts ---
    top_x0 = -20.32
    pwr_x0 = -25.40
    ana_x0 = 7.62
    m.add_box((top_x0 + 7.5 * PITCH, (PCB_T + HEADER_TOP_Y) / 2, TOP_Z),
              (16 * PITCH, HEADER_TOP_Y - PCB_T, 2.54), BLACK)
    m.add_box((pwr_x0 + 3.5 * PITCH, (PCB_T + HEADER_TOP_Y) / 2, BOT_Z),
              (8 * PITCH, HEADER_TOP_Y - PCB_T, 2.54), BLACK)
    m.add_box((ana_x0 + 2.5 * PITCH, (PCB_T + HEADER_TOP_Y) / 2, BOT_Z),
              (6 * PITCH, HEADER_TOP_Y - PCB_T, 2.54), BLACK)

    def socket(x, z):
        m.add_box((x, HEADER_TOP_Y + 0.12, z), (1.85, 0.24, 1.85), SILVER, shades=False)
        m.add_box((x, HEADER_TOP_Y + 0.26, z), (0.95, 0.08, 0.95), DARK, shades=False)

    pins = []
    for i, (name, role, row, alias) in enumerate(TOP_PINS):
        x = round(top_x0 + i * PITCH, 2)
        socket(x, TOP_Z)
        pins.append({"name": name, "role": role, "row": row, "col": i,
                     "x": x, "y": PLUG_Y, "z": TOP_Z, "alias": alias})
    for i, (name, role, row, alias) in enumerate(POWER_PINS):
        x = round(pwr_x0 + i * PITCH, 2)
        socket(x, BOT_Z)
        pins.append({"name": name, "role": role, "row": row, "col": i,
                     "x": x, "y": PLUG_Y, "z": BOT_Z, "alias": alias})
    for i, (name, role, row, alias) in enumerate(ANALOG_PINS):
        x = round(ana_x0 + i * PITCH, 2)
        socket(x, BOT_Z)
        pins.append({"name": name, "role": role, "row": row, "col": i,
                     "x": x, "y": PLUG_Y, "z": BOT_Z, "alias": alias})

    # --- ICSP 2x3 header pads (2.54 pitch) ---
    for cx, cz in ((-24.0, -15.0), (19.0, 15.0)):
        for r in range(2):
            for c in range(3):
                px = cx + (c - 1) * PITCH
                pz = cz + (r - 0.5) * PITCH
                m.add_box((px, PCB_T + 0.12, pz), (1.5, 0.24, 1.5), GOLD, shades=False)

    # --- ATmega328P DIP-28 + 28 legs ---
    m.add_box((0.5, PCB_T + 2.1, 0.5), (34.0, 4.0, 7.6), BLACK)
    m.add_cylinder((-15.0, PCB_T + 4.15, 0.5), 0.9, 0.12, 8, "#6E757B")
    for i in range(14):
        lx = -15.75 + i * PITCH
        for lz in (-4.05, 5.05):
            m.add_box((lx, PCB_T + 1.0, lz), (0.65, 2.0, 0.9), SILVER, shades=False)

    # --- ATmega16U2 USB bridge ---
    m.add_box((-23.0, PCB_T + 0.5, -8.5), (5.0, 1.0, 5.0), BLACK)

    # --- Voltage regulator, crystals, capacitors, LEDs, reset ---
    m.add_box((-17.0, PCB_T + 1.5, 16.0), (6.5, 3.0, 4.2), BLACK)
    m.add_box((-17.0, PCB_T + 3.1, 16.0), (6.5, 0.25, 4.2), SILVER)
    m.add_box((8.0, PCB_T + 2.0, 14.5), (10.8, 4.0, 4.4), SILVER)
    m.add_box((2.8, PCB_T + 1.2, 14.5), (2.6, 2.4, 3.2), "#C9A56B")
    m.add_box((13.2, PCB_T + 1.2, 14.5), (2.6, 2.4, 3.2), "#C9A56B")
    for cx, cz in ((-9.0, 17.5), (-3.5, 17.5)):
        m.add_cylinder((cx, PCB_T + 2.6, cz), 3.1, 5.2, 10, "#1B3F78")
        m.add_cylinder((cx, PCB_T + 5.25, cz), 2.8, 0.12, 10, SILVER)
    m.add_box((0.0, PCB_T + 1.8, -15.0), (6.0, 3.6, 6.0), WHITE)
    m.add_cylinder((0.0, PCB_T + 3.9, -15.0), 2.0, 0.9, 8, SILVER)
    for lx, lz, lc in ((-26.0, 5.5, GREEN), (8.5, -13.0, AMBER),
                       (-27.5, -12.0, "#F2CE4B"), (-27.5, -9.5, "#F2CE4B")):
        m.add_box((lx, PCB_T + 0.9, lz), (2.2, 1.8, 1.4), lc, shades=False)
    # silkscreen row accent bars
    m.add_box((top_x0 + 7.5 * PITCH, PCB_T + 0.04, TOP_Z + 2.0), (40.0, 0.06, 0.35), WHITE, shades=False)
    m.add_box((ana_x0 + 2.5 * PITCH, PCB_T + 0.04, BOT_Z - 2.0), (14.6, 0.06, 0.35), WHITE, shades=False)

    stats = m.build_glb(os.path.join(OUT, "arduino_uno.glb"), "arduino_uno")

    pins_doc = {
        "id": "arduino_uno",
        "board": "Arduino Uno R3",
        "units": "mm",
        "coordinate_system": {
            "x": "left (USB) to right",
            "y": "up, PCB underside = 0",
            "z": "top (digital header) to bottom (power/analog headers)",
        },
        "grid_snap": True,
        "pitch_mm": PITCH,
        "plug_y_mm": PLUG_Y,
        "glb_bounds_mm": {"x": [-44.275, 34.3], "y": [0.0, 12.9], "z": [-26.7, 28.0]},
        "headers": [
            {"name": "digital_top", "count": 16, "x0_mm": top_x0, "z_mm": TOP_Z, "pitch_mm": PITCH},
            {"name": "power_bottom", "count": 8, "x0_mm": pwr_x0, "z_mm": BOT_Z, "pitch_mm": PITCH},
            {"name": "analog_bottom", "count": 6, "x0_mm": ana_x0, "z_mm": BOT_Z, "pitch_mm": PITCH},
        ],
        "pins": pins,
        "notes": "Coordinates are socket centres at the top of the female headers; attach flex_wire_arc endpoints here. ICSP 2x3 pads are visual only; use the named header pins for wiring.",
    }
    with open(os.path.join(OUT, "pins.json"), "w") as f:
        json.dump(pins_doc, f, indent=2)
        f.write("\n")
    print("arduino_uno:", stats, "pins:", len(pins))


if __name__ == "__main__":
    build()
