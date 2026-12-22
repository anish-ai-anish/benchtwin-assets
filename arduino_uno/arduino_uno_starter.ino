/*
  arduino_uno_starter.ino — BenchTwin item #1 (Arduino Uno R3)
  Model: arduino_uno.glb | Pin map: pins.json | Units: mm, 2.54 mm grid

  WIRE / ARC NOTES (for the 3-file WebGL bench)
  - All socket centres sit at y = 10.4 mm (top of the female headers).
  - Digital header: z = -22.86 mm, x = -20.32 + i * 2.54  (i = 0..15)
      i0=D0(RX0) ... i13=D13, i14=GND, i15=AREF
  - Power header:   z = +22.86 mm, x = -25.40 + i * 2.54  (i = 0..7)
      NC, IOREF, RESET, 3V3, 5V, GND, GND, VIN
  - Analog header:  z = +22.86 mm, x = +7.62 + i * 2.54   (i = 0..5)
      A0..A5 (A4=SDA, A5=SCL)
  - Example flex_wire_arc for the onboard LED demo below:
      no wire needed (D13 LED is on board).
    Example external LED circuit:
      arc A: D13 (12.70, 10.4, -22.86) -> res_220 -> led_red anode
      arc B: led_red cathode -> GND (-10.16, 10.4, 22.86)
    Suggested sag: 4-8 mm; spline handle tangents aligned with +Y at each socket.

  Power: 7-12 V on VIN or 5 V via USB. Never exceed 20 mA per GPIO / 200 mA total.
*/

const byte LED_PIN = 13;      // onboard L LED
const byte ANALOG_PIN = A0;   // sensor input
const long BAUD = 9600;

void setup() {
  pinMode(LED_PIN, OUTPUT);
  Serial.begin(BAUD);
  Serial.println(F("BenchTwin arduino_uno ready"));
}

void loop() {
  digitalWrite(LED_PIN, HIGH);
  int reading = analogRead(ANALOG_PIN);
  Serial.print(F("A0="));
  Serial.println(reading);
  delay(500);

  digitalWrite(LED_PIN, LOW);
  delay(500);
}
