// SG90 Micro Servo - Starter Sketch
// WIRE / ARC NOTES (mm)
//   GND (-2.54,0,0) brown  -> GND
//   VCC ( 0.0,0,0) red    -> 5V (separate supply recommended)
//   SIG ( 2.54,0,0) orange-> D9
#include <Servo.h>
Servo myservo;

void setup() {
  myservo.attach(9);   // 50 Hz, 1-2 ms pulse
}

void loop() {
  for (int pos = 0; pos <= 180; pos += 5) {
    myservo.write(pos); delay(15);
  }
  for (int pos = 180; pos >= 0; pos -= 5) {
    myservo.write(pos); delay(15);
  }
}
