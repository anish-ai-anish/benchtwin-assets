// GY-521 MPU-6050 - Starter Sketch
// WIRE / ARC NOTES (mm)
//   VCC (-8.89,10.4,-5.08) -> 5V   GND (-6.35,10.4,-5.08) -> GND
//   SCL (-3.81,10.4,-5.08) -> A5   SDA (-1.27,10.4,-5.08) -> A4
//   AD0 ( 6.35,10.4,-5.08) -> GND (addr 0x68)
#include <Wire.h>
const uint8_t ADDR = 0x68;

void setup() {
  Serial.begin(9600);
  Wire.begin();
  Wire.beginTransmission(ADDR);
  Wire.write(0x75); Wire.endTransmission();
  Wire.requestFrom(ADDR, 1);
  Serial.print("WHO_AM_I: 0x"); Serial.println(Wire.read(), HEX); // expect 0x68
  Wire.beginTransmission(ADDR);      // wake: PWR_MGMT_1 = 0
  Wire.write(0x6B); Wire.write(0x00); Wire.endTransmission();
}

void loop() {
  Wire.beginTransmission(ADDR);
  Wire.write(0x3B); Wire.endTransmission();
  Wire.requestFrom(ADDR, 6);
  int16_t ax = Wire.read()<<8 | Wire.read();
  int16_t ay = Wire.read()<<8 | Wire.read();
  int16_t az = Wire.read()<<8 | Wire.read();
  Serial.print("ax="); Serial.print(ax);
  Serial.print(" ay="); Serial.print(ay);
  Serial.print(" az="); Serial.println(az);
  delay(200);
}
