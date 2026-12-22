/*
  arduino_nano_starter.ino — BenchTwin component: Arduino Nano v3
  Model: arduino_nano.glb | Pin map: pins.json | Units: mm

  WIRE / ARC NOTES
  D13 = (19.05, 10.4, -7.62); 5V = (3.81, 10.4, -7.62); GND = (6.35, 10.4, -7.62)
  Power via USB Mini-B or VIN (7-12V); 5V pin is output when USB powered.
*/

const long BAUD = 9600;

void setup() {
  Serial.begin(BAUD);
  Serial.println(F("arduino_nano ready"));
  pinMode(13, OUTPUT);
}

void loop() {
  digitalWrite(13, HIGH);
  delay(500);
  digitalWrite(13, LOW);
  delay(500);
}
