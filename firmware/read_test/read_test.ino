#include <Arduino.h>
#include <Wire.h>
#include <initializer_list>
void testRead(uint8_t reg,uint8_t len,bool stop){
  Wire.beginTransmission(0x49); Wire.write(reg); uint8_t err=Wire.endTransmission(stop);
  Serial.printf("REG=%02X LEN=%u STOP=%u TX=%u: ",reg,len,stop,err);
  if(err){Serial.println("ERROR");return;}
  if(stop)delay(5);
  uint8_t n=Wire.requestFrom((uint8_t)0x49,len);
  while(Wire.available())Serial.printf("%02X ",Wire.read()); Serial.printf(" [RX=%u]\n",n);
}
void setup(){Serial.begin(115200);Wire.begin(4,5);Wire.setClock(10000);Serial.println("t: read length test; a: address test");}
void loop(){
  if(Serial.available()){
    char c=Serial.read();
    if(c=='t'){for(uint8_t n:{8,1,2,4,8,16})testRead(0,n,true);testRead(1,8,true);testRead(0,8,true);}
    if(c=='a'){const uint8_t regs[]={0,1,2,3,0x0F,0x10,0x10,0x11,0x20,0x10,0x50,0x51,0x60,0};for(bool stop:{false,true})for(uint8_t r:regs){testRead(r,8,stop);delay(10);}}
  }delay(10);
}
