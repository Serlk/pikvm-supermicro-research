#include <Arduino.h>
void setup(){Serial.begin(115200);delay(500);Serial.println("BOOT OK");Serial.println(ESP.getResetReason());}
void loop(){Serial.printf("ALIVE: %lu\n",(unsigned long)millis());delay(1000);}
