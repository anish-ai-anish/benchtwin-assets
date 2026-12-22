// DHT22 (AM2302) - Starter Sketch
// WIRE / ARC NOTES (mm)
//   VDD (-3.81,0,0) -> 3.3-5V
//   DATA(-1.27,0,0) -> D2, with 4.7k resistor pull-up to VDD
//   NC  ( 1.27,0,0) -> not connected
//   GND ( 3.81,0,0) -> GND
// Sample at most once per second.
#include <DHT.h>
#define DHTPIN 2
#define DHTTYPE DHT22
DHT dht(DHTPIN, DHTTYPE);

void setup() {
  Serial.begin(9600);
  dht.begin();
}

void loop() {
  float h = dht.readHumidity();
  float t = dht.readTemperature();
  if (isnan(h) || isnan(t)) { Serial.println("DHT read failed"); }
  else {
    Serial.print("Humidity: "); Serial.print(h);
    Serial.print("%  Temp: "); Serial.print(t); Serial.println("C");
  }
  delay(2000); // DHT22 max rate ~0.5 Hz
}
