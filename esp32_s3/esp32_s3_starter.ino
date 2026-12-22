/*
  esp32_s3_starter.ino — BenchTwin component: ESP32-S3 DevKitC-1
  Model: esp32_s3.glb | Pin map: pins.json | Units: mm

  WIRE / ARC NOTES
  GPIO48 = (10.16, 10.4, -17.78) — onboard RGB LED
  3V3 = (-10.16, 10.4, -22.86); GND = (10.16, 10.4, -22.86)
  All GPIO are 3.3 V; level-shift before connecting 5 V logic.
*/

const long BAUD = 115200;

void setup() {
  Serial.begin(BAUD);
  Serial.println(F("esp32_s3 ready"));
  pinMode(48, OUTPUT);
}

void loop() {
  digitalWrite(48, HIGH);
  delay(400);
  digitalWrite(48, LOW);
  delay(400);
}
