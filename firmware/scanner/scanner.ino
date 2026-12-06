#include <Arduino.h>
#include <Wire.h>
// Active scan only in verified external-MCU mode. Starts on command s.
void setup(){ Serial.begin(115200); Wire.begin(4,5); Wire.setClock(10000); Serial.println("Send s to scan external-mode I2C"); }
void loop(){
  if(Serial.available() && Serial.read()=='s'){
    if(!digitalRead(4)||!digitalRead(5)){Serial.println("BUS NOT READY");return;}
    unsigned found=0;
    for(uint8_t a=0x08;a<=0x77;++a){Wire.beginTransmission(a); if(!Wire.endTransmission()){Serial.printf("FOUND: 0x%02X\n",a);++found;} yield();}
    Serial.printf("Devices found: %u\nScan completed\n",found);
  }
  delay(10);
}
