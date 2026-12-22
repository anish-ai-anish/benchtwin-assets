/*
  attiny85_starter.ino — BenchTwin component: ATtiny85 DIP-8
  Model: attiny85.glb | Pin map: pins.json | Units: mm

  WIRE / ARC NOTES
  PB0 = (3.81, 0.0, -4.2) -> 220 ohm -> LED anode; LED cathode -> GND = (3.81, 0.0, 4.2)
  VCC = (-3.81, 0.0, -4.2); 0.1 uF decoupling cap across VCC/GND.
*/

const long BAUD = 9600;

void setup() {
  Serial.begin(BAUD);
  Serial.println(F("attiny85 ready"));
  pinMode(0, OUTPUT);
}

void loop() {
  digitalWrite(0, HIGH);
  delay(500);
  digitalWrite(0, LOW);
  delay(500);
}
