// 5V Relay Module - Starter Sketch
// WIRE / ARC NOTES (mm)
//   VCC (-20.32,10.4,9) -> 5V
//   GND (-17.78,10.4,9) -> GND
//   IN  (-15.24,10.4,9) -> D8  (ACTIVE-LOW: LOW = relay ON)
//   COM (18,9.75,-5.08) / NO (18,9.75,0) / NC (18,9.75,5.08) -> load
// MAINS WARNING: if switching mains voltage, insulate all contacts and
// never touch the terminal block while powered.
const int RELAY = 8;

void setup() {
  pinMode(RELAY, OUTPUT);
  digitalWrite(RELAY, HIGH);   // relay OFF (active-low)
}

void loop() {
  digitalWrite(RELAY, LOW);    // relay ON
  delay(1000);
  digitalWrite(RELAY, HIGH);   // relay OFF
  delay(1000);
}
