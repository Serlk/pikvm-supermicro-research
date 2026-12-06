#include <Arduino.h>
#include <ESP8266WiFi.h>
volatile uint32_t sclEdges=0, sdaEdges=0;
void IRAM_ATTR onSCL(){++sclEdges;}
void IRAM_ATTR onSDA(){++sdaEdges;}
void setup(){
  Serial.begin(115200); WiFi.mode(WIFI_OFF); WiFi.forceSleepBegin(); delay(10);
  pinMode(4,INPUT); pinMode(5,INPUT);
  attachInterrupt(digitalPinToInterrupt(5),onSCL,RISING);
  attachInterrupt(digitalPinToInterrupt(4),onSDA,CHANGE);
  Serial.println("MS9288C passive I2C monitor");
}
void loop(){
  delay(1000); noInterrupts(); uint32_t scl=sclEdges,sda=sdaEdges; sclEdges=sdaEdges=0; interrupts();
  Serial.printf("SCL: %lu | SDA: %lu | Levels: %d %d\n",(unsigned long)scl,(unsigned long)sda,digitalRead(4),digitalRead(5));
}
