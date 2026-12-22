// 5V Active Buzzer - Starter Sketch
// WIRE / ARC NOTES (mm)
//   + (-3.81,0,0) -> D8 (via transistor if current > 20 mA)
//   - ( 3.81,0,0) -> GND
void setup() {
  pinMode(8, OUTPUT);
}

void loop() {
  tone(8, 2000, 200);   // 2 kHz beep, 200 ms
  delay(500);
}
