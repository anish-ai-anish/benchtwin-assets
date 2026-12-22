/*
  stm32_blue_starter.ino — BenchTwin component: STM32F103C8T6 Blue Pill
  Model: stm32_blue.glb | Pin map: pins.json | Units: mm

  WIRE / ARC NOTES
  Onboard LED is on PC13 (active low)
  SWD: PA13 = (-9.27, 10.4, 8.89), PA14 = (-6.73, 10.4, 8.89)
  3V3 = (-24.13, 10.4, -8.89); GND = (-21.59, 10.4, -8.89)
*/

const long BAUD = 9600;

void setup() {
  Serial.begin(BAUD);
  Serial.println(F("stm32_blue ready"));
  pinMode(PC13, OUTPUT);
}

void loop() {
  digitalWrite(PC13, LOW);
  delay(500);
  digitalWrite(PC13, HIGH);
  delay(500);
}
