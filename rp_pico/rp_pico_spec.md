# Raspberry Pi Pico — BenchTwin component (`rp_pico`)

Model: `rp_pico.glb` · Pin map: `pins.json` · Units: mm (1 GLB unit = 1 mm)

## Spec

Dual-core RP2040 @ 133 MHz, 264 KB SRAM, 2 MB flash, 26 GPIO, 2x UART/SPI/I2C, 3x ADC.

## Wire / arc notes

  GP25 = (17.78, 10.4, 8.89) — onboard LED
  3V3 = (-2.54, 10.4, 8.89); GND = (-19.05, 10.4, 8.89)
  Hold BOOTSEL while plugging USB to mount the UF2 drive. 3.3 V logic only.

## Wiring

  GP25 -> onboard LED (active high); 3V3 -> VCC; GND -> common.
  SWD 3-pin debug header at bottom edge z = +10.5 mm.

## Example sketch

```cpp
from machine import Pin
import time
led = Pin(25, Pin.OUT)
while True:
    led.toggle()
    time.sleep(0.5)
```
