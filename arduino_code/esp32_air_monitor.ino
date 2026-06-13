#include <WiFi.h>
#include <DHT.h>

#define DHTPIN 4
#define DHTTYPE DHT22

#define MQ135_PIN 34
#define BUZZER_PIN 25
#define LED_PIN 26

DHT dht(DHTPIN, DHTTYPE);

void setup()
{
  Serial.begin(115200);

  pinMode(MQ135_PIN, INPUT);
  pinMode(BUZZER_PIN, OUTPUT);
  pinMode(LED_PIN, OUTPUT);

  dht.begin();
}

void loop()
{
  float temperature = dht.readTemperature();
  float humidity = dht.readHumidity();

  int gas = analogRead(MQ135_PIN);

  String status;

  if (gas < 100)
    status = "Good";
  else if (gas < 200)
    status = "Moderate";
  else if (gas < 300)
    status = "Poor";
  else
    status = "Hazardous";

  if (gas > 250)
  {
    digitalWrite(LED_PIN, HIGH);
    tone(BUZZER_PIN, 1000);
  }
  else
  {
    digitalWrite(LED_PIN, LOW);
    noTone(BUZZER_PIN);
  }

  Serial.println("-------------");
  Serial.print("Temperature: ");
  Serial.println(temperature);

  Serial.print("Humidity: ");
  Serial.println(humidity);

  Serial.print("Gas: ");
  Serial.println(gas);

  Serial.print("Status: ");
  Serial.println(status);

  delay(5000);
}