#include <Arduino.h>
#include <ESP8266WiFi.h>
#include <esp8266_peri.h>
// Experimental, may miss edges. No active drive or pull-ups.
constexpr uint16_t SIZE=4096;
volatile uint8_t buffer[SIZE]; volatile uint16_t head=0,tail=0; volatile bool overflow=false;
uint8_t previous=0,data=0,bits=0; bool active=false,first=true;
void IRAM_ATTR capture(){uint8_t state=(GPI>>4)&3;uint16_t next=(head+1)&(SIZE-1);if(next!=tail){buffer[head]=state;head=next;}else overflow=true;}
void decode(uint8_t state){
  bool sda=state&1,scl=state&2,osda=previous&1,oscl=previous&2;previous=state;
  if(oscl&&scl&&osda&&!sda){active=true;first=true;bits=data=0;Serial.print("\nSTART ");return;}
  if(oscl&&scl&&!osda&&sda){if(active)Serial.println("STOP");active=false;return;}
  if(active&&!oscl&&scl){if(bits<8){data=(data<<1)|sda;++bits;}else{if(first){Serial.printf("ADDR=0x%02X %s ",data>>1,data&1?"READ":"WRITE");first=false;}else Serial.printf("0x%02X ",data);Serial.print(sda?"NACK ":"ACK ");bits=data=0;}}
}
void setup(){Serial.begin(115200);WiFi.mode(WIFI_OFF);WiFi.forceSleepBegin();delay(10);pinMode(4,INPUT);pinMode(5,INPUT);previous=(GPI>>4)&3;attachInterrupt(digitalPinToInterrupt(4),capture,CHANGE);attachInterrupt(digitalPinToInterrupt(5),capture,CHANGE);Serial.println("Passive capture ready");}
void loop(){if(overflow){noInterrupts();tail=head;overflow=false;previous=(GPI>>4)&3;interrupts();active=false;Serial.println("BUFFER OVERFLOW");}while(tail!=head){uint8_t s=buffer[tail];tail=(tail+1)&(SIZE-1);decode(s);}yield();}
