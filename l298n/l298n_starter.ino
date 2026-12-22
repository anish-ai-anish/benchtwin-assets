// L298N Dual H-Bridge - Starter Sketch
// WIRE / ARC NOTES (mm)
//   ENA (-6.35,10.4,-18) -> D10 (PWM)   [jumper removed]
//   IN1 (-3.81,10.4,-18) -> D8
//   IN2 (-1.27,10.4,-18) -> D9
//   IN3 ( 1.27,10.4,-18) -> D7
//   IN4 ( 3.81,10.4,-18) -> D6
//   ENB ( 6.35,10.4,-18) -> D5 (PWM)
//   OUT1/OUT2 (-18, 9.75, -2.54/+2.54) -> Motor A
//   OUT3/OUT4 (+18, 9.75, -2.54/+2.54) -> Motor B
//   12V (-5.08,9.75,18) -> motor supply +   GND (0,9.75,18) -> common GND
const int ENA=10, IN1=8, IN2=9, ENB=5, IN3=7, IN4=6;

void setup() {
  pinMode(ENA,OUTPUT); pinMode(IN1,OUTPUT); pinMode(IN2,OUTPUT);
  pinMode(ENB,OUTPUT); pinMode(IN3,OUTPUT); pinMode(IN4,OUTPUT);
}

void loop() {
  // Motor A forward, full speed
  digitalWrite(IN1,HIGH); digitalWrite(IN2,LOW); analogWrite(ENA,255);
  // Motor B reverse, half speed
  digitalWrite(IN3,LOW); digitalWrite(IN4,HIGH); analogWrite(ENB,128);
  delay(2000);
  // Coast stop
  analogWrite(ENA,0); analogWrite(ENB,0);
  delay(1000);
}
