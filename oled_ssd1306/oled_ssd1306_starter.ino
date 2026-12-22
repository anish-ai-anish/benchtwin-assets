// SSD1306 0.96" I2C OLED - Starter Sketch (minimal init, no library)
// WIRE / ARC NOTES (mm)
//   GND (-3.81,10.4,10.16) -> GND
//   VCC (-1.27,10.4,10.16) -> 5V
//   SCL ( 1.27,10.4,10.16) -> A5
//   SDA ( 3.81,10.4,10.16) -> A4
#include <Wire.h>
#define OLED 0x3C

void sendCmd(uint8_t c) { Wire.beginTransmission(OLED); Wire.write(0x00); Wire.write(c); Wire.endTransmission(); }

void setup() {
  Wire.begin();
  delay(100);
  sendCmd(0xAE);       // display off
  sendCmd(0xD5); sendCmd(0x80);
  sendCmd(0xA8); sendCmd(0x3F);
  sendCmd(0xD3); sendCmd(0x00);
  sendCmd(0x40);
  sendCmd(0x8D); sendCmd(0x14); // charge pump on
  sendCmd(0x20); sendCmd(0x00); // horizontal addressing
  sendCmd(0xA1);       // segment remap
  sendCmd(0xC8);       // COM scan dec
  sendCmd(0xDA); sendCmd(0x12);
  sendCmd(0x81); sendCmd(0xCF);
  sendCmd(0xD9); sendCmd(0xF1);
  sendCmd(0xDB); sendCmd(0x40);
  sendCmd(0xA4); sendCmd(0xA6);
  sendCmd(0xAF);       // display on
  // clear screen
  for (uint8_t p = 0; p < 8; p++) {
    sendCmd(0xB0 | p); sendCmd(0x00); sendCmd(0x10);
    Wire.beginTransmission(OLED); Wire.write(0x40);
    for (uint8_t i = 0; i < 128; i++) Wire.write(0x00);
    Wire.endTransmission();
  }
}

void loop() {}
