"""Items #27-#40: sensors, displays, power modules, motors, relays."""

from kit import (MeshBuilder, add_tube, pin, pins_doc, starter_ino, starter_md, write_item)

P = 2.54
BLACK = "#1B1E22"
SILVER = "#C3C9CE"
DARK = "#101316"
GOLD = "#D4AF37"
WHITE = "#E8ECEF"
LEAD = "#C6CCD2"
BLUE_PCB = "#0E5A8A"
GREEN_TERM = "#2E8B47"


def header(m, x0, z0, count, axis="x", y0=1.6, y1=10.1):
    length = count * P
    if axis == "x":
        cx, cz = x0 + (count - 1) * P / 2.0, z0
        m.add_box((cx, (y0 + y1) / 2.0, cz), (length, y1 - y0, 2.54), BLACK)
    else:
        cx, cz = x0, z0 + (count - 1) * P / 2.0
        m.add_box((cx, (y0 + y1) / 2.0, cz), (2.54, y1 - y0, length), BLACK)
    pts = []
    for i in range(count):
        x = x0 + i * P if axis == "x" else x0
        z = z0 if axis == "x" else z0 + i * P
        m.add_box((x, y1 + 0.12, z), (1.85, 0.24, 1.85), SILVER, shades=False)
        m.add_box((x, y1 + 0.26, z), (0.95, 0.08, 0.95), DARK, shades=False)
        pts.append((round(x, 2), round(z, 2)))
    return pts


def screw_terminal(m, cx, cz, count, axis="z", size=(6.0, 8.0), sy=5.6):
    """Green screw terminal block; returns contact positions on top of the screws."""
    w, h = size
    if axis == "z":
        m.add_box((cx, sy, cz), (w, h, count * 5.08), GREEN_TERM)
    else:
        m.add_box((cx, sy, cz), (count * 5.08, h, w), GREEN_TERM)
    pts = []
    for i in range(count):
        off = (i - (count - 1) / 2.0) * 5.08
        x = cx if axis == "z" else cx + off
        z = cz + off if axis == "z" else cz
        m.add_cylinder((x, sy + h / 2.0 + 0.05, z), 1.6, 0.2, 8, SILVER)
        pts.append((round(x, 2), round(sy + h / 2.0 + 0.15, 2), round(z, 2)))
    return pts


# ---------------- #27 HC-SR04 ----------------

def make_hc_sr04():
    m = MeshBuilder()
    m.add_box((0, 0.8, 0), (45.0, 1.6, 20.0), BLUE_PCB)
    for x in (-13.0, 13.0):
        m.add_cylinder((x, 7.6, -1.5), 8.0, 12.0, 14, SILVER)
        m.add_cylinder((x, 13.7, -1.5), 6.8, 0.2, 14, "#22272B")
        for dz in (-2.0, 2.0):
            m.add_cylinder((x, 13.85, -1.5 + dz), 1.2, 0.1, 8, "#3D4449")
    m.add_box((0, 3.0, 3.0), (12.0, 2.8, 8.0), BLACK)       # control IC / crystals
    pts = header(m, -3.81, 8.89, 4)
    names = [("VCC", "5V supply (strict)"), ("TRIG", "trigger input (>=10 us HIGH)"),
             ("ECHO", "echo output (5V pulse; level-shift for 3.3V MCUs)"), ("GND", "ground")]
    pins = [pin(n, r, x, 10.4, z, col=i) for i, ((n, r), (x, z)) in enumerate(zip(names, pts))]
    return write_item(
        "hc_sr04", m,
        pins_doc("hc_sr04", "HC-SR04 Ultrasonic Rangefinder", pins, plug_y_mm=10.4,
                 notes="4-pin header at z=+8.89 mm on 2.54 mm grid; ECHO is 5 V — divide to 3.3 V for ESP32/Pico."),
        starter_ino(
            "hc_sr04", "HC-SR04 Ultrasonic Sensor",
            "  VCC = (-3.81, 10.4, 8.89), TRIG = (-1.27, 10.4, 8.89)\n"
            "  ECHO = (1.27, 10.4, 8.89), GND = (3.81, 10.4, 8.89)\n"
            "  Add a res_1k / res_2k divider on ECHO for 3.3 V boards.",
            "  pinMode(9, OUTPUT);\n  pinMode(10, INPUT);",
            "  digitalWrite(9, LOW);\n  delayMicroseconds(2);\n"
            "  digitalWrite(9, HIGH);\n  delayMicroseconds(10);\n"
            "  digitalWrite(9, LOW);\n"
            "  long us = pulseIn(10, HIGH, 30000);\n"
            "  Serial.println(us * 0.0343 / 2.0);\n  delay(100);",
        ),
    )


# ---------------- #28 MPU6050 ----------------

def make_mpu6050():
    m = MeshBuilder()
    m.add_box((0, 0.8, 0), (20.0, 1.6, 15.0), "#13416B")
    m.add_box((0, 2.2, 0), (4.0, 1.2, 4.0), BLACK)            # MPU-6050 QFN
    m.add_box((-6.5, 2.3, 3.0), (3.0, 1.4, 3.0), BLACK)       # regulator
    m.add_box((6.5, 2.3, 3.0), (2.0, 1.4, 1.4), "#3AC96B", shades=False)
    m.add_box((6.5, 2.3, 0.0), (2.0, 1.4, 1.4), RED if False else "#E23B32", shades=False)
    pts = header(m, -8.89, -5.08, 8)
    names = ["VCC", "GND", "SCL", "SDA", "XDA", "XCL", "AD0", "INT"]
    roles = ["3.3V (5V tolerant via onboard reg)", "ground", "I2C clock", "I2C data",
             "aux I2C data (magnetometer)", "aux I2C clock", "I2C address select (0=0x68, 1=0x69)",
             "interrupt output"]
    pins = [pin(n, r, x, 10.4, z, col=i) for i, (n, r, (x, z)) in enumerate(zip(names, roles, pts))]
    return write_item(
        "mpu6050", m,
        pins_doc("mpu6050", "GY-521 MPU-6050 6-Axis IMU Breakout", pins, plug_y_mm=10.4,
                 notes="8-pin header at z=-5.08 mm on 2.54 mm grid; I2C address 0x68 (AD0=0). Add 4.7k pull-ups if missing."),
        starter_ino(
            "mpu6050", "MPU-6050 IMU (GY-521)",
            "  VCC = (-8.89, 10.4, -5.08), GND = (-6.35, 10.4, -5.08)\n"
            "  SCL = (-3.81, 10.4, -5.08), SDA = (-1.27, 10.4, -5.08)\n"
            "  AD0 LOW -> I2C 0x68; INT = (8.89, 10.4, -5.08).",
            "  Wire.begin();\n  Wire.beginTransmission(0x68);\n"
            "  Wire.write(0x6B);\n  Wire.write(0x00);\n  Wire.endTransmission();",
            "  Wire.beginTransmission(0x68);\n  Wire.write(0x75);\n  Wire.endTransmission();\n"
            "  Wire.requestFrom(0x68, 1);\n  Serial.print(F(\"WHO_AM_I=0x\"));\n"
            "  Serial.println(Wire.read(), HEX);\n  delay(500);",
        ),
    )


# ---------------- #29 DHT22 ----------------

def make_dht22():
    m = MeshBuilder()
    m.add_box((0, 8.15, 0), (25.0, 7.5, 15.5), WHITE)
    for i in range(5):
        m.add_plate(-9.0 + i * 4.5, 11.92, -2.0, 2.6, 5.0, "#C9CED2")
    for x in (-3.81, -1.27, 1.27, 3.81):
        m.add_box((x, 2.2, 0), (0.6, 4.4, 0.6), LEAD, shades=False)
    names = [("VDD", "3.3-5V supply"), ("DATA", "single-wire digital data, needs 4.7k pull-up"),
             ("NC", "not connected"), ("GND", "ground")]
    pins = [pin(n, r, x, 0.0, 0.0, col=i) for i, (n, r, x) in
            enumerate((n, r, x) for (n, r), x in zip(names, (-3.81, -1.27, 1.27, 3.81)))]
    return write_item(
        "dht22", m,
        pins_doc("dht22", "AM2302 / DHT22 Temperature & Humidity Sensor", pins,
                 notes="4 leads on 2.54 mm grid; DATA requires a 4.7 kOhm pull-up to VDD. 1 Hz max sample rate."),
        starter_ino(
            "dht22", "DHT22 (AM2302) Temp/Humidity",
            "  VDD = (-3.81, 0, 0), DATA = (-1.27, 0, 0), NC = (1.27, 0, 0), GND = (3.81, 0, 0)\n"
            "  Arc res_10k from VDD to DATA (4.7-10k pull-up).",
            "  // Requires the 'DHT sensor library' (Adafruit) for dht.read22().",
            "  // float h = dht.readHumidity(); float t = dht.readTemperature();\n"
            "  // Serial.print(t); Serial.print(F(\" C, \")); Serial.print(h);\n"
            "  delay(2000);",
        ),
    )


# ---------------- #30 LDR ----------------

def make_ldr_5mm():
    m = MeshBuilder()
    m.add_cylinder((0, 4.0, 0), 2.5, 1.2, 12, "#D8C9A6", axis="z")
    m.add_plate(-0.4, 4.0, 0.62, 3.0, 0.08, "#5B3A22")  # CdS track hint
    for x in (-1.27, 1.27):
        m.add_box((x, 1.7, 0), (0.6, 3.4, 0.6), LEAD, shades=False)
    pins = [pin("A", "photoresistor_lead_non_polarized", -1.27, 0.0, 0.0),
            pin("B", "photoresistor_lead_non_polarized", 1.27, 0.0, 0.0)]
    return write_item(
        "ldr_5mm", m,
        pins_doc("ldr_5mm", "5mm CdS Photoresistor (LDR)", pins, grid_snap=True, pitch_mm=P,
                 notes="Non-polarized; resistance drops with light (~1 kOhm bright, ~100 kOhm dark)."),
        starter_md(
            "ldr_5mm", "5mm Light-Dependent Resistor",
            "  A = (-1.27, 0, 0), B = (1.27, 0, 0) on the 2.54 mm grid.\n"
            "  Voltage divider: 5V -> res_10k -> A; B -> GND; tap A -> A0 on arduino_uno.",
            "CdS photocell, 5 mm disc, ~1 kOhm @ 10 lux, ~100 kOhm dark, 2.54 mm pitch.",
            "  Use with a fixed resistor (res_10k) to convert light level into an analogue voltage.",
        ),
        ext="md",
    )


# ---------------- #31 OLED SSD1306 ----------------

def make_oled_ssd1306():
    m = MeshBuilder()
    m.add_box((0, 0.8, 0), (27.0, 1.6, 27.0), BLUE_PCB)
    m.add_box((0, 2.8, -2.5), (22.0, 2.2, 12.0), "#0B1620")
    m.add_plate(0, 3.92, -2.5, 19.5, 9.5, "#1755A8")
    m.add_box((5.0, 2.3, 8.0), (3.0, 1.4, 2.0), BLACK)
    pts = header(m, -3.81, 10.16, 4)
    names = ["GND", "VCC", "SCL", "SDA"]
    roles = ["ground", "3.3-5V supply", "I2C clock", "I2C data (address 0x3C)"]
    pins = [pin(n, r, x, 10.4, z, col=i) for i, (n, r, (x, z)) in enumerate(zip(names, roles, pts))]
    return write_item(
        "oled_ssd1306", m,
        pins_doc("oled_ssd1306", "0.96in SSD1306 I2C OLED Module", pins, plug_y_mm=10.4,
                 notes="4-pin header at z=+10.16 mm, 2.54 mm grid; I2C address 0x3C (some modules 0x3D)."),
        starter_ino(
            "oled_ssd1306", "SSD1306 128x64 I2C OLED",
            "  GND = (-3.81, 10.4, 10.16), VCC = (-1.27, 10.4, 10.16)\n"
            "  SCL = (1.27, 10.4, 10.16), SDA = (3.81, 10.4, 10.16)\n"
            "  Use 3.3 V if shared with ESP32/Pico; add 4.7k I2C pull-ups if needed.",
            "  Wire.begin();\n"
            "  const uint8_t init[] = {0x00,0xAE,0xD5,0x80,0xA8,0x3F,0xD3,0x00,0x40,"
            "0x8D,0x14,0x20,0x00,0xA1,0xC8,0xDA,0x12,0x81,0xCF,0xD9,0xF1,0xDB,0x40,"
            "0xA4,0xA6,0xAF};\n"
            "  Wire.beginTransmission(0x3C);\n  Wire.write(init, sizeof(init));\n"
            "  Wire.endTransmission();",
            "  // Send pages of 128 zero bytes to blank the screen, or use Adafruit_SSD1306 / U8g2.\n"
            "  delay(1000);",
        ),
    )


# ---------------- #32 7-segment common-anode ----------------

def make_seg7_ca():
    m = MeshBuilder()
    m.add_box((0, 4.0, 0), (12.7, 8.0, 19.0), BLACK)
    y = 8.03
    RED_SEG = "#E23B32"
    # digit centred around x=0, z=-1.5 (decimal point toward +Z)
    segs = [
        (0.0, -6.7, 4.6, 1.2),    # A top
        (2.4, -4.2, 1.2, 4.4),    # B upper right
        (2.4, 1.2, 1.2, 4.4),     # C lower right
        (0.0, 4.4, 4.6, 1.2),     # D bottom
        (-2.4, 1.2, 1.2, 4.4),    # E lower left
        (-2.4, -4.2, 1.2, 4.4),   # F upper left
        (0.0, -1.2, 4.6, 1.2),    # G middle
        (4.0, 5.0, 1.2, 1.2),     # DP
    ]
    for x, z, w, d in segs:
        m.add_plate(x, y, z, w, d, RED_SEG)
    names = {1: ("E", "segment E cathode"), 2: ("D", "segment D cathode"),
             3: ("CA", "common anode (VCC)"), 4: ("C", "segment C cathode"),
             5: ("DP", "decimal point cathode"), 6: ("B", "segment B cathode"),
             7: ("A", "segment A cathode"), 8: ("CA", "common anode (VCC)"),
             9: ("F", "segment F cathode"), 10: ("G", "segment G cathode")}
    pins = []
    for row, z in ((1, 7.62), (6, -7.62)):
        for i in range(5):
            x = -5.08 + i * P
            num = row + i
            m.add_box((x, 0.8, z), (0.6, 1.6, 0.6), LEAD, shades=False)
            pins.append(pin(names[num][0], names[num][1], x, 0.0, z, dip_pin=num))
    return write_item(
        "seg7_ca", m,
        pins_doc("seg7_ca", "0.56in Common-Anode 7-Segment Display", pins,
                 notes="10-pin DIP (2x5, 2.54 mm). Pins 3 and 8 are common anode -> +5V; segments light when pulled LOW via 220 ohm."),
        starter_md(
            "seg7_ca", "Common-Anode 7-Segment Digit",
            "  Pins 3 & 8 = CA -> +5V; segment pins (A=7, B=6, C=4, D=2, E=1, F=9, G=10, DP=5)\n"
            "  each sink through res_220 to a GPIO. LOW = ON, HIGH = OFF (common-anode).",
            "Common anode, red 630 nm, 2.1 V per segment, ~20 mA per segment, 10-pin DIP.",
            "  Never drive a cathode GPIO without a series resistor; total digit current ~8 x 20 mA = 160 mA.\n"
            "  For common-cathode parts invert the segment polarity.",
        ),
        ext="md",
    )


# ---------------- #33 buzzer ----------------

def make_buzzer_5v():
    m = MeshBuilder()
    m.add_cylinder((0, 6.2, 0), 6.0, 9.0, 14, BLACK)
    m.add_cylinder((0, 10.75, 0), 2.0, 0.15, 10, "#0A0C0E")
    m.add_plate(0, 10.8, 4.2, 3.0, 0.5, WHITE)  # '+' marking
    for sgn in (-1, 1):
        m.add_box((sgn * 3.81, 0.85, 0), (0.6, 1.7, 0.6), LEAD, shades=False)
    pins = [pin("+", "positive_supply", -3.81, 0.0, 0.0),
            pin("-", "ground", 3.81, 0.0, 0.0)]
    return write_item(
        "buzzer_5v", m,
        pins_doc("buzzer_5v", "5V Active Piezo Buzzer", pins, grid_snap=True, pitch_mm=P,
                 span_mm=7.62,
                 notes="Polarized: '+' at x=-3.81 mm. Active buzzer sounds on DC; passive needs a square wave."),
        starter_ino(
            "buzzer_5v", "5V Active Buzzer",
            "  + = (-3.81, 0, 0) -> GPIO (or via npn_2n2222 for more current)\n"
            "  - = (3.81, 0, 0) -> GND",
            "  pinMode(8, OUTPUT);",
            "  tone(8, 2000, 200);\n  delay(600);\n  noTone(8);\n  delay(600);",
        ),
    )


# ---------------- #34 LiPo 1S ----------------

def make_lipo_1s():
    m = MeshBuilder()
    m.add_box((0, 3.0, 0), (40.0, 6.0, 20.0), "#8FA8B8")
    m.add_plate(0, 6.03, 0, 34.0, 15.0, "#1E4F9E")
    m.add_plate(-10.0, 6.05, 0, 10.0, 4.0, WHITE)
    m.add_box((22.5, 2.5, 0), (6.0, 4.0, 4.5), WHITE)       # JST-PH 2.0 housing
    for z, c in ((-1.0, RED), (1.0, BLACK if False else BLACK)):
        m.add_box((26.5, 2.5, z), (2.0, 0.7, 0.7), GOLD, shades=False)
    pins = [pin("+", "cell_positive_3.7V_nominal_4.2V_full", 27.5, 2.5, -1.0),
            pin("-", "cell_negative", 27.5, 2.5, 1.0)]
    return write_item(
        "lipo_1s", m,
        pins_doc("lipo_1s", "1S 3.7V LiPo Pack (1000 mAh, JST-PH 2.0)", pins,
                 grid_snap=False, pitch_mm=2.0,
                 notes="JST-PH 2.0 connector (2.0 mm pitch, NOT 2.54 mm grid). 3.0 V cutoff, 4.20 V full charge; use a TP4056 charger."),
        starter_md(
            "lipo_1s", "1S 3.7V LiPo Battery Pack",
            "  + = (27.5, 2.5, -1.0), - = (27.5, 2.5, 1.0); JST-PH 2.0 mm pitch (off-grid).\n"
            "  Route '+' to a buck_lm2596 or 3.3 V regulator, '-' to common ground.",
            "1S LiPo, 3.7 V nominal, 4.2 V full, 3.0 V empty, 1000 mAh, JST-PH 2.0 connector.",
            "  NEVER short, puncture, charge unattended, or connect directly to a 5 V supply.\n"
            "  Charge only with a dedicated LiPo/TP4056 charger; add low-voltage cutoff.",
        ),
        ext="md",
    )


# ---------------- #35 9V battery ----------------

def make_batt_9v():
    m = MeshBuilder()
    m.add_box((0, 24.25, 0), (26.5, 48.5, 17.5), "#1B1E22")
    m.add_box((0, 43.0, 0), (26.6, 8.0, 17.6), "#C8873B")   # copper top band
    m.add_plate(0, 47.55, 0, 22.0, 12.0, "#D8A24E")
    m.add_cylinder((-7.0, 48.8, 0), 3.0, 1.2, 10, SILVER)   # + snap
    m.add_cylinder((7.0, 48.8, 0), 3.0, 1.2, 10, "#8C949A")  # - terminal
    pins = [pin("+", "positive_9V_snap", -7.0, 49.4, 0.0),
            pin("-", "negative_9V_terminal", 7.0, 49.4, 0.0)]
    return write_item(
        "batt_9v", m,
        pins_doc("batt_9v", "9V PP3 Alkaline Battery", pins, grid_snap=False, pitch_mm=14.0,
                 notes="Snap terminals 14 mm apart, off-grid; use a 9V battery clip or buck_lm2596 to regulate to 5V."),
        starter_md(
            "batt_9v", "9V PP3 Battery",
            "  + = (-7.0, 49.4, 0), - = (7.0, 49.4, 0); 14 mm terminal spacing (off-grid).\n"
            "  Arc '+' -> buck_lm2596 IN+, '-' -> IN-, then OUT+ -> 5V rail.",
            "9 V alkaline PP3, ~500 mAh, 6 x 1.5 V cells in series.",
            "  A fresh 9 V battery can read ~9.6 V — never feed raw 9 V into a 5 V or 3.3 V logic pin.",
        ),
        ext="md",
    )


# ---------------- #36 LM2596 buck ----------------

def make_buck_lm2596():
    m = MeshBuilder()
    m.add_box((0, 0.8, 0), (43.0, 1.6, 21.0), BLUE_PCB)
    pi = screw_terminal(m, -18.0, 0.0, 2, axis="z")
    po = screw_terminal(m, 18.0, 0.0, 2, axis="z")
    m.add_cylinder((0, 4.3, 0), 4.8, 5.4, 12, "#33383D")
    m.add_box((8.0, 2.6, -5.0), (10.0, 2.0, 4.5), BLACK)     # LM2596 TO-263
    m.add_box((-7.0, 3.0, -5.0), (7.0, 2.8, 7.0), "#1E5FA8")  # trim pot
    m.add_cylinder((8.0, 3.6, 5.0), 3.0, 4.0, 10, "#1A3D73")
    m.add_cylinder((-8.0, 3.6, 5.0), 3.0, 4.0, 10, "#1A3D73")
    m.add_box((-1.0, 2.3, -6.5), (2.0, 1.4, 1.4), "#3AC96B", shades=False)
    pins = [pin("IN+", "input_positive_4.5to35V", *pi[0]),
            pin("IN-", "input_negative", *pi[1]),
            pin("OUT+", "adjusted_positive_output", *po[0]),
            pin("OUT-", "output_negative_common", *po[1])]
    return write_item(
        "buck_lm2596", m,
        pins_doc("buck_lm2596", "LM2596 Step-Down Buck Converter", pins,
                 grid_snap=True, pitch_mm=P, notes="Screw terminals on 5.08 mm spacing (2 x 2.54 mm grid); contacts at top of screws. Adjust trimpot with a load connected."),
        starter_md(
            "buck_lm2596", "LM2596 Adjustable Buck Converter",
            "  IN+ / IN- at x=-18.0, z=-/+2.54; OUT+ / OUT- at x=+18.0, z=-/+2.54; y=9.75.\n"
            "  Wire IN+ to batt_9v '+' or lipo_1s '+', OUT+ to the 5 V breadboard rail.",
            "3 A max (2 A continuous without heatsink), 4.5-35 V in, 1.23-30 V out, ~150 kHz.",
            "  Set output with a multimeter on OUT+/OUT- before connecting a load; input must exceed output by >=2 V.",
        ),
        ext="md",
    )


# ---------------- #37 BLDC 1000KV ----------------

def make_bldc_1000kv():
    m = MeshBuilder()
    m.add_cylinder((0, 3.5, 0), 12.0, 7.0, 16, BLACK)        # stator base
    m.add_cylinder((0, 16.0, 0), 14.0, 18.0, 16, "#3C444A")  # rotating bell
    m.add_cylinder((0, 25.3, 0), 12.0, 0.5, 16, SILVER)
    m.add_cylinder((0, 30.0, 0), 2.0, 9.0, 10, SILVER)       # shaft
    for i in range(6):
        ang = i * 3.14159 / 3.0
        import math
        m.add_plate(14.02 * math.cos(ang), 16.0, 14.02 * math.sin(ang), 0.2, 0.2, "#202529")
    wires = [(-2.54, "#E8C93B"), (0.0, "#2F6FD0"), (2.54, "#8B5A2B")]
    for x, c in wires:
        m.add_box((x, 2.2, 12.0), (1.2, 4.4, 1.2), c, shades=False)
    pins = [pin("A", "phase_A_to_ESC", -2.54, 0.0, 12.0),
            pin("B", "phase_B_to_ESC", 0.0, 0.0, 12.0),
            pin("C", "phase_C_to_ESC", 2.54, 0.0, 12.0)]
    return write_item(
        "bldc_1000kv", m,
        pins_doc("bldc_1000kv", "2212 1000KV Brushless Outrunner Motor", pins,
                 grid_snap=True, pitch_mm=P, kv=1000,
                 notes="3 phase wires on 2.54 mm grid at z=+12 mm; connect ONLY to a 3-phase sensorless ESC."),
        starter_md(
            "bldc_1000kv", "2212 1000KV Brushless Motor",
            "  Phases A/B/C = (-2.54, 0, 12), (0, 0, 12), (2.54, 0, 12).\n"
            "  Wire all three directly to an ESC's 3 thick phase wires; order swaps rotation direction.",
            "1000 KV outrunner, ~10.5 V per 1000 RPM no-load, 2212 stator, 3-phase brushless.",
            "  NEVER connect to a DC supply or l298n directly — requires a 3-phase ESC with BEC.\n"
            "  Add a cap_100u across ESC battery input and secure the propeller only when safe.",
        ),
        ext="md",
    )


# ---------------- #38 SG90 servo ----------------

def make_servo_sg90():
    m = MeshBuilder()
    m.add_box((0, 16.5, 0), (22.2, 27.0, 12.0), "#1E5FA8")
    m.add_box((0, 4.0, 0), (30.0, 4.0, 12.0), "#1E5FA8")     # mounting ears
    m.add_cylinder((0, 31.0, 0), 3.0, 3.0, 10, WHITE)
    m.add_box((0, 33.5, 0), (16.0, 1.6, 3.0), WHITE)          # horn
    wires = [(-2.54, "#6B4226", "GND", "ground (brown)"),
             (0.0, RED, "VCC", "4.8-6V supply (red)"),
             (2.54, "#E8832A", "SIG", "PWM control input (orange)")]
    for x, c, _, _ in wires:
        m.add_box((x, 1.5, 0), (0.9, 3.0, 0.9), c, shades=False)
    pins = [pin(n, r, x, 0.0, 0.0, wire_color=c) for x, c, n, r in wires]
    return write_item(
        "servo_sg90", m,
        pins_doc("servo_sg90", "SG90 Micro Servo (180 deg)", pins,
                 notes="3-wire connector on 2.54 mm grid: brown=GND, red=4.8-6V, orange=PWM signal (3.3 V logic OK)."),
        starter_ino(
            "servo_sg90", "SG90 Micro Servo",
            "  GND = (-2.54, 0, 0), VCC = (0, 0, 0), SIG = (2.54, 0, 0)\n"
            "  Power servo from a separate 5 V supply; share GND with the MCU.\n"
            "  PWM: 50 Hz, 1.0 ms = 0 deg, 1.5 ms = 90 deg, 2.0 ms = 180 deg.",
            "  // #include <Servo.h>  // Servo servo; servo.attach(9);",
            "  // servo.write(90);\n  delay(1000);",
        ),
    )


# ---------------- #39 L298N ----------------

def make_l298n():
    m = MeshBuilder()
    m.add_box((0, 0.8, 0), (43.0, 1.6, 43.0), BLUE_PCB)
    m.add_box((0, 7.6, 0), (24.0, 12.0, 16.0), "#24292E")     # heatsink
    m.add_box((0, 13.7, 0), (24.0, 0.4, 16.0), SILVER)
    m.add_cylinder((-11.0, 4.2, 11.0), 3.0, 5.2, 10, "#1A3D73")
    left = screw_terminal(m, -18.0, 0.0, 2, axis="z")
    right = screw_terminal(m, 18.0, 0.0, 2, axis="z")
    power = screw_terminal(m, 0.0, 18.0, 3, axis="x")
    ctrl = header(m, -6.35, -18.0, 6)
    p = []
    for (name, role), pos in zip([("OUT1", "motor A terminal 1"), ("OUT2", "motor A terminal 2")], left):
        p.append(pin(name, role, *pos))
    for (name, role), pos in zip([("OUT3", "motor B terminal 1"), ("OUT4", "motor B terminal 2")], right):
        p.append(pin(name, role, *pos))
    for (name, role), pos in zip([("12V", "motor supply 7-35V (jumper to 5V)"),
                                  ("GND", "common ground"),
                                  ("5V", "5V logic output / input when jumper removed")], power):
        p.append(pin(name, role, *pos))
    for (name, role), (x, z) in zip([("ENA", "PWM speed enable A"), ("IN1", "motor A direction 1"),
                                     ("IN2", "motor A direction 2"), ("IN3", "motor B direction 1"),
                                     ("IN4", "motor B direction 2"), ("ENB", "PWM speed enable B")], ctrl):
        p.append(pin(name, role, x, 10.4, z))
    return write_item(
        "l298n", m,
        pins_doc("l298n", "L298N Dual H-Bridge Motor Driver", p,
                 notes="Control header on 2.54 mm grid at z=-18; screw terminals on 5.08 mm spacing. Remove the 5V-ENA jumper when powered >12V or feeding 5V externally."),
        starter_ino(
            "l298n", "L298N Dual H-Bridge",
            "  IN1 = (-3.81, 10.4, -18), IN2 = (-1.27, 10.4, -18), ENA = (-6.35, 10.4, -18)\n"
            "  OUT1/OUT2 = (-18, 9.75, -/+2.54) -> DC motor A; 12V/GND at z=+18.",
            "  for (byte p : {6, 7, 8}) pinMode(p, OUTPUT);",
            "  digitalWrite(6, HIGH);  // ENA\n"
            "  digitalWrite(7, HIGH);  // IN1\n"
            "  digitalWrite(8, LOW);   // IN2 -> forward\n"
            "  delay(1000);\n"
            "  digitalWrite(7, LOW); digitalWrite(8, HIGH);\n"
            "  delay(1000);",
        ),
    )


# ---------------- #40 5V relay ----------------

def make_relay_5v():
    m = MeshBuilder()
    m.add_box((0, 0.8, 0), (50.0, 1.6, 26.0), BLUE_PCB)
    m.add_box((-5.0, 9.35, -2.0), (19.0, 15.5, 15.5), "#1E5FA8")
    m.add_plate(-5.0, 17.13, -2.0, 15.0, 11.0, WHITE)
    m.add_box((9.0, 2.6, 7.0), (4.0, 2.0, 4.0), BLACK)        # optocoupler
    m.add_box((3.0, 2.4, -9.0), (3.0, 1.6, 1.6), "#3AC96B", shades=False)
    term = screw_terminal(m, 18.0, 0.0, 3, axis="z")
    hdr = header(m, -20.32, 9.0, 3)
    pins = [pin("VCC", "5V coil supply (often ~70 mA)", hdr[0][0], 10.4, hdr[0][1]),
            pin("GND", "ground", hdr[1][0], 10.4, hdr[1][1]),
            pin("IN", "control input, usually active-LOW", hdr[2][0], 10.4, hdr[2][1])]
    for (name, role), pos in zip([("COM", "relay common contact"),
                                  ("NO", "normally-open contact"),
                                  ("NC", "normally-closed contact")], term):
        pins.append(pin(name, role, *pos))
    return write_item(
        "relay_5v", m,
        pins_doc("relay_5v", "5V Single-Channel Relay Module", pins,
                 notes="Control header VCC/GND/IN at z=+9 mm on 2.54 mm grid; COM/NO/NC screw terminals on 5.08 mm spacing. Most modules are active-LOW."),
        starter_ino(
            "relay_5v", "5V Relay Module",
            "  VCC = (-20.32, 10.4, 9.0), GND = (-17.78, 10.4, 9.0), IN = (-15.24, 10.4, 9.0)\n"
            "  COM / NO / NC at x=18.0, z=-5.08 / 0 / +5.08, y=9.75 (mains wiring: observe clearance).",
            "  pinMode(8, OUTPUT);\n  digitalWrite(8, HIGH);  // relay OFF if active-low",
            "  digitalWrite(8, LOW);   // relay ON if active-low\n  delay(1000);\n"
            "  digitalWrite(8, HIGH);\n  delay(1000);",
        ),
    )


def run():
    for fn in (make_hc_sr04, make_mpu6050, make_dht22, make_ldr_5mm, make_oled_ssd1306,
               make_seg7_ca, make_buzzer_5v, make_lipo_1s, make_batt_9v, make_buck_lm2596,
               make_bldc_1000kv, make_servo_sg90, make_l298n, make_relay_5v):
        print(fn())


if __name__ == "__main__":
    run()
