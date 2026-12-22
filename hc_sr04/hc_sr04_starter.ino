// HC-SR04 Ultrasonic Rangefinder - Starter Sketch
// WIRE / ARC NOTES (mm, GLB coords)
//   VCC  (-3.81, 10.4, 8.89) -> 5V
//   TRIG (-1.27, 10.4, 8.89) -> D9
//   ECHO ( 1.27, 10.4, 8.89) -> D8  (5V out; divider for 3.3V MCU)
//   GND  ( 3.81, 10.4, 8.89) -> GND
// Route flex_wire_arc from header tops down to breadboard rows.

const int TRIG = 9, ECHO = 8;

void setup() {
  Serial.begin(9600);
  pinMode(TRIG, OUTPUT);
  pinMode(ECHO, INPUT);
}

void loop() {
  digitalWrite(TRIG, LOW);  delayMicroseconds(2);
  digitalWrite(TRIG, HIGH); delayMicroseconds(10);
  digitalWrite(TRIG, LOW);
  long us = pulseIn(ECHO, HIGH, 30000);
  float cm = us * 0.0343 / 2.0;
  Serial.print("Distance: "); Serial.print(cm); Serial.println(" cm");
  delay(100);
}
