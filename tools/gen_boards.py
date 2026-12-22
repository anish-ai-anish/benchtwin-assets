"""Items #2-#6: MCU boards (nano, esp32_s3, rp_pico, stm32_blue, attiny85)."""

from kit import MeshBuilder, pin, pins_doc, starter_ino, starter_md, write_item, add_plate

P = 2.54
BLACK = "#1B1E22"
SILVER = "#C3C9CE"
DARK = "#101316"
GOLD = "#D8B25B"
WHITE = "#E8ECEF"


def header_strip(m, x0, z0, count, axis="x", y0=1.6, y1=10.1):
    """Black female header strip plus per-pin silver socket contacts; returns socket positions."""
    length = count * P
    half = length / 2.0
    if axis == "x":
        cx, cz = x0 + (count - 1) * P / 2.0, z0
        m.add_box((cx, (y0 + y1) / 2.0, cz), (length, y1 - y0, 2.54), BLACK)
    else:
        cx, cz = x0, z0 + (count - 1) * P / 2.0
        m.add_box((cx, (y0 + y1) / 2.0, cz), (2.54, y1 - y0, length), BLACK)
    pos = []
    for i in range(count):
        x = x0 + i * P if axis == "x" else x0
        z = z0 if axis == "x" else z0 + i * P
        m.add_box((x, y1 + 0.12, z), (1.85, 0.24, 1.85), SILVER, shades=False)
        m.add_box((x, y1 + 0.26, z), (0.95, 0.08, 0.95), DARK, shades=False)
        pos.append((round(x, 2), round(z, 2)))
    return pos


def make_arduino_nano():
    m = MeshBuilder()
    m.add_box((0, 0.8, 0), (43.0, 1.6, 18.0), "#0B6E8C")  # Nano blue-teal PCB
    m.add_box((-24.0, 5.0, 0), (5.0, 6.6, 7.6), SILVER)   # USB Mini-B
    m.add_box((-26.6, 5.0, 0), (0.3, 4.4, 5.4), DARK)
    row_a = [
        ("D1", "digital / UART TX", "TXD"), ("D0", "digital / UART RX", "RXD"),
        ("RESET", "active-low reset", ""), ("GND", "ground", ""),
        ("D2", "digital / ext int0", ""), ("D3", "digital PWM / ext int1", "~"),
        ("D4", "digital", ""), ("D5", "digital PWM", "~"),
        ("D6", "digital PWM", "~"), ("D7", "digital", ""),
        ("D8", "digital", ""), ("D9", "digital PWM", "~"),
        ("D10", "digital PWM / SPI SS", "~"), ("D11", "digital PWM / SPI MOSI", "~"),
        ("D12", "digital / SPI MISO", ""),
    ]
    row_b = [
        ("D13", "digital / SPI SCK / LED", ""), ("3V3", "3.3V output", ""),
        ("AREF", "analog reference", ""), ("A0", "analog input ADC0", ""),
        ("A1", "analog input ADC1", ""), ("A2", "analog input ADC2", ""),
        ("A3", "analog input ADC3", ""), ("A4", "analog / I2C SDA", "SDA"),
        ("A5", "analog / I2C SCL", "SCL"), ("A6", "analog input ADC6", ""),
        ("A7", "analog input ADC7", ""), ("5V", "5V output", ""),
        ("GND", "ground", ""), ("VIN", "7-12V input", ""),
        ("NC", "not connected", ""),
    ]
    pa = header_strip(m, -16.51, 7.62, 15)
    pb = header_strip(m, -16.51, -7.62, 15)
    pins = []
    for i, (name, role, alias) in enumerate(row_a):
        pins.append(pin(name, role, pa[i][0], 10.4, pa[i][1], row="lower", col=i, alias=alias))
    for i, (name, role, alias) in enumerate(row_b):
        pins.append(pin(name, role, pb[i][0], 10.4, pb[i][1], row="upper", col=i, alias=alias))
    m.add_box((1.0, 2.1, 0), (7.0, 1.0, 7.0), BLACK)       # ATmega328P TQFP
    m.add_box((-12.5, 2.1, -2.5), (5.0, 1.0, 5.0), BLACK)   # USB-UART bridge
    m.add_box((9.0, 2.7, 4.2), (4.8, 2.2, 3.2), SILVER)     # 16 MHz crystal
    for lx, lz, c in ((7.0, -4.5, "#3AC96B"), (7.0, -2.5, "#E8A93B")):
        m.add_box((lx, 2.3, lz), (1.8, 1.4, 1.2), c, shades=False)
    m.add_box((-6.0, 3.2, -4.5), (4.0, 3.2, 4.0), WHITE)    # reset button
    return write_item(
        "arduino_nano", m,
        pins_doc("arduino_nano", "Arduino Nano v3", pins, plug_y_mm=10.4,
                 notes="Two 15-pin rows on 2.54 mm grid; attach wire endpoints at y=10.4 mm."),
        starter_ino(
            "arduino_nano", "Arduino Nano v3",
            "  D13 = (19.05, 10.4, -7.62); 5V = (3.81, 10.4, -7.62); GND = (6.35, 10.4, -7.62)\n"
            "  Power via USB Mini-B or VIN (7-12V); 5V pin is output when USB powered.",
            "  pinMode(13, OUTPUT);",
            "  digitalWrite(13, HIGH);\n  delay(500);\n  digitalWrite(13, LOW);\n  delay(500);",
        ),
    )


def make_esp32_s3():
    m = MeshBuilder()
    m.add_box((0, 0.8, 0), (25.4, 1.6, 54.0), "#0A4D6B")
    m.add_box((0, 5.0, -30.0), (9.2, 6.6, 6.8), SILVER)   # USB-C
    m.add_box((0, 5.0, -33.5), (0.4, 3.4, 6.0), DARK)
    left = ["3V3", "EN", "GPIO4", "GPIO5", "GPIO6", "GPIO7", "GPIO15", "GPIO16",
            "GPIO17", "GPIO18", "GPIO8", "GPIO3", "GPIO46", "GPIO9", "GPIO10",
            "GPIO11", "GPIO12", "GPIO13", "GPIO14", "GND"]
    right = ["GND", "GPIO19", "GPIO20", "GPIO21", "GPIO45", "GPIO47", "GPIO48",
             "GPIO38", "GPIO39", "GPIO40", "GPIO41", "GPIO42", "GPIO43", "GPIO44",
             "GPIO2", "GPIO1", "GPIO0", "GPIO26", "GPIO27", "5V"]
    roles = {"3V3": "3.3V regulated output", "5V": "5V USB input", "GND": "ground",
             "EN": "active-high chip enable", "GPIO0": "BOOT strap (LOW = download)",
             "GPIO43": "UART0 TX", "GPIO44": "UART0 RX", "GPIO48": "onboard RGB LED / GPIO"}
    pl = header_strip(m, -10.16, -22.86, 20, axis="z")
    pr = header_strip(m, 10.16, -22.86, 20, axis="z")
    pins = []
    for i, name in enumerate(left):
        pins.append(pin(name, roles.get(name, "GPIO / digital IO"), pl[i][0], 10.4, pl[i][1],
                        row="left", col=i))
    for i, name in enumerate(right):
        pins.append(pin(name, roles.get(name, "GPIO / digital IO"), pr[i][0], 10.4, pr[i][1],
                        row="right", col=i))
    m.add_box((0, 3.0, 0), (18.0, 2.8, 25.5), "#9EA6AC")   # ESP32-S3 shield can
    m.add_plate(0, 4.45, 0, 14.0, 20.0, "#B9C0C6")
    m.add_box((-6.8, 3.2, -15.0), (3.2, 3.2, 3.2), WHITE)  # BOOT
    m.add_box((6.8, 3.2, -15.0), (3.2, 3.2, 3.2), WHITE)   # RESET
    m.add_box((4.0, 2.4, 16.0), (2.0, 1.6, 1.4), "#3AC96B", shades=False)
    return write_item(
        "esp32_s3", m,
        pins_doc("esp32_s3", "ESP32-S3-DevKitC-1", pins, plug_y_mm=10.4,
                 notes="2x20 pins along Z on 2.54 mm grid; 3.3V logic (NOT 5V tolerant). Hold GPIO0 LOW while pressing RESET for download mode."),
        starter_ino(
            "esp32_s3", "ESP32-S3 DevKitC-1",
            "  GPIO48 = (10.16, 10.4, -17.78) — onboard RGB LED\n"
            "  3V3 = (-10.16, 10.4, -22.86); GND = (10.16, 10.4, -22.86)\n"
            "  All GPIO are 3.3 V; level-shift before connecting 5 V logic.",
            "  pinMode(48, OUTPUT);",
            "  digitalWrite(48, HIGH);\n  delay(400);\n  digitalWrite(48, LOW);\n  delay(400);",
            115200,
        ),
    )


def make_rp_pico():
    m = MeshBuilder()
    m.add_box((0, 0.8, 0), (51.0, 1.6, 21.0), "#12324A")
    m.add_box((-27.5, 4.5, 0), (5.5, 7.0, 8.0), SILVER)    # USB Micro-B
    m.add_box((-30.4, 4.5, 0), (0.3, 4.4, 5.8), DARK)
    top = ["GP0", "GP1", "GND", "GP2", "GP3", "GP4", "GP5", "GND", "GP6", "GP7",
           "GP8", "GP9", "GND", "GP10", "GP11", "GP12", "GP13", "GND", "GP14", "GP15"]
    bot = ["GP16", "GP17", "GND", "GP18", "GP19", "GP20", "GP21", "GND", "GP22", "RUN",
           "ADC_VREF", "3V3", "AGND", "GP23", "GP24", "GP25", "GP26", "GP27", "GP28", "GND"]
    roles = {"RUN": "active-low reset / enable", "3V3": "3.3V output (max 300 mA)",
             "ADC_VREF": "ADC reference input", "AGND": "analog ground"}
    pt = header_strip(m, -24.13, -8.89, 20)
    pb = header_strip(m, -24.13, 8.89, 20)
    pins = []
    for i, name in enumerate(top):
        pins.append(pin(name, roles.get(name, "GPIO / digital IO"), pt[i][0], 10.4, pt[i][1],
                        row="top", col=i + 1))
    for i, name in enumerate(bot):
        pins.append(pin(name, roles.get(name, "GPIO / digital IO"), pb[i][0], 10.4, pb[i][1],
                        row="bottom", col=i + 21))
    m.add_box((0, 2.1, 0), (7.0, 1.0, 7.0), BLACK)         # RP2040 QFN-56
    m.add_box((8.0, 2.0, -3.0), (4.0, 0.8, 3.0), BLACK)     # QSPI flash
    m.add_box((-9.0, 2.8, 3.5), (4.5, 2.4, 3.2), SILVER)    # crystal
    m.add_box((12.0, 3.0, 4.5), (3.5, 2.8, 3.5), "#B8A05A")  # SMPS inductor
    m.add_box((-12.0, 2.8, 4.2), (3.0, 2.4, 3.0), WHITE)    # BOOTSEL
    m.add_plate(0, 1.65, 0, 44.0, 0.4, WHITE)
    starter = starter_md(
        "rp_pico", "Raspberry Pi Pico",
        "  GP25 = (17.78, 10.4, 8.89) — onboard LED\n"
        "  3V3 = (-2.54, 10.4, 8.89); GND = (-19.05, 10.4, 8.89)\n"
        "  Hold BOOTSEL while plugging USB to mount the UF2 drive. 3.3 V logic only.",
        "Dual-core RP2040 @ 133 MHz, 264 KB SRAM, 2 MB flash, 26 GPIO, 2x UART/SPI/I2C, 3x ADC.",
        "  GP25 -> onboard LED (active high); 3V3 -> VCC; GND -> common.\n"
        "  SWD 3-pin debug header at bottom edge z = +10.5 mm.",
        code="""from machine import Pin
import time
led = Pin(25, Pin.OUT)
while True:
    led.toggle()
    time.sleep(0.5)""",
    )
    return write_item("rp_pico", m, pins_doc(
        "rp_pico", "Raspberry Pi Pico", pins, plug_y_mm=10.4,
        notes="2x20 pins on 2.54 mm grid; GP25 drives onboard LED. 3.3 V logic only."), starter, ext="md")


def make_stm32_blue():
    m = MeshBuilder()
    m.add_box((0, 0.8, 0), (53.0, 1.6, 20.5), "#174A78")
    m.add_box((-29.0, 4.8, 0), (5.0, 6.4, 7.4), SILVER)   # USB Mini-B
    m.add_box((-31.6, 4.8, 0), (0.3, 4.2, 5.2), DARK)
    left = ["3V3", "GND", "PA0", "PA1", "PA2", "PA3", "PA4", "PA5", "PA6", "PA7",
            "PB0", "PB1", "PB2", "PB10", "PB11", "PB12", "PB13", "PB14", "PB15", "PA8"]
    right = ["PA9", "PA10", "PA11", "PA12", "PA13", "PA14", "PA15", "PB3", "PB4", "PB5",
             "PB6", "PB7", "PB8", "PB9", "5V", "GND", "3V3", "NRST", "BOOT0", "VBAT"]
    roles = {"PA13": "SWDIO", "PA14": "SWCLK", "NRST": "active-low reset",
             "BOOT0": "boot mode select (0 = flash, 1 = system bootloader)",
             "PA9": "USART1 TX", "PA10": "USART1 RX"}
    pl = header_strip(m, -24.13, -8.89, 20)
    pr = header_strip(m, -24.13, 8.89, 20)
    pins = []
    for i, name in enumerate(left):
        pins.append(pin(name, roles.get(name, "GPIO / 3.3V"), pl[i][0], 10.4, pl[i][1],
                        row="left", col=i + 1))
    for i, name in enumerate(right):
        pins.append(pin(name, roles.get(name, "GPIO / 3.3V"), pr[i][0], 10.4, pr[i][1],
                        row="right", col=i + 21))
    m.add_box((0, 2.1, 0), (7.0, 1.0, 7.0), BLACK)         # STM32F103C8T6 LQFP-48
    m.add_box((9.5, 2.6, -4.0), (5.0, 2.0, 3.0), SILVER)    # 8 MHz crystal
    m.add_box((-9.0, 2.3, 3.5), (3.0, 1.4, 3.0), SILVER)    # 32.768 kHz crystal
    m.add_box((12.0, 2.8, 4.5), (3.0, 2.4, 3.0), WHITE)     # RESET
    m.add_box((-11.0, 2.3, 4.5), (2.0, 1.4, 3.0), "#E8A93B", shades=False)  # PC13 LED
    for x in (-16.0, -13.0):
        m.add_plate(x, 1.65, 4.5, 1.2, 2.0, GOLD)
    return write_item(
        "stm32_blue", m,
        pins_doc("stm32_blue", "STM32F103C8T6 Blue Pill", pins, plug_y_mm=10.4,
                 notes="2x20 headers on 2.54 mm grid; 3.3 V logic, 5 V tolerant on some pins. Bootloader: BOOT0=1, BOOT1=0, then RESET."),
        starter_ino(
            "stm32_blue", "STM32F103C8T6 Blue Pill",
            "  Onboard LED is on PC13 (active low)\n"
            "  SWD: PA13 = (-9.27, 10.4, 8.89), PA14 = (-6.73, 10.4, 8.89)\n"
            "  3V3 = (-24.13, 10.4, -8.89); GND = (-21.59, 10.4, -8.89)",
            "  pinMode(PC13, OUTPUT);",
            "  digitalWrite(PC13, LOW);\n  delay(500);\n  digitalWrite(PC13, HIGH);\n  delay(500);",
        ),
    )


def make_attiny85():
    from kit import dip8
    m = MeshBuilder()
    coords = dip8(m)
    names = {1: ("RST", "reset / PB5 / ADC5"), 2: ("PB3", "GPIO / PWM / ADC3 / USB D-"),
             3: ("PB4", "GPIO / PWM / ADC4 / USB D+"), 4: ("GND", "ground"),
             5: ("PB0", "GPIO / PWM / MOSI / AIN0"), 6: ("PB1", "GPIO / PWM / MISO / AIN1"),
             7: ("PB2", "GPIO / ADC1 / SCK / OC1B"), 8: ("VCC", "2.7-5.5V supply")}
    pins = [pin(names[n][0], names[n][1], x, y, z, dip_pin=n) for n, x, y, z in coords]
    return write_item(
        "attiny85", m,
        pins_doc("attiny85", "ATtiny85 (DIP-8)", pins,
                 notes="DIP-8, 2.54 mm pitch; notch at -X end, pin 1 at (-3.81, 0, +4.2). Needs an ISP programmer (USBasp) to flash."),
        starter_ino(
            "attiny85", "ATtiny85 DIP-8",
            "  PB0 = (3.81, 0.0, -4.2) -> 220 ohm -> LED anode; LED cathode -> GND = (3.81, 0.0, 4.2)\n"
            "  VCC = (-3.81, 0.0, -4.2); 0.1 uF decoupling cap across VCC/GND.",
            "  pinMode(0, OUTPUT);",
            "  digitalWrite(0, HIGH);\n  delay(500);\n  digitalWrite(0, LOW);\n  delay(500);",
        ),
    )


def run():
    for fn in (make_arduino_nano, make_esp32_s3, make_rp_pico, make_stm32_blue, make_attiny85):
        print(fn())


if __name__ == "__main__":
    run()
