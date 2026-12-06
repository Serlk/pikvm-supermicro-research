#include <Arduino.h>
#include <Wire.h>
constexpr uint8_t CHIP = 0x49, SDA_PIN = 4, SCL_PIN = 5;
constexpr unsigned N = 240, BLOCK = 16; // never read F0-FF
uint8_t baseline[N], current[N];
bool hasBaseline = false;

// Register pointer only; unknown registers can have read side effects.
bool readBlock(uint8_t reg, uint8_t *buf, uint8_t len) {
  Wire.beginTransmission(CHIP);
  Wire.write(reg);
  uint8_t err = Wire.endTransmission(true);
  if (err) { Serial.printf("TX ERROR at %02X: %u\n", reg, err); return false; }
  delay(5);
  uint8_t n = Wire.requestFrom(CHIP, len);
  if (n != len) { Serial.printf("RX ERROR at %02X: %u/%u\n", reg, n, len); return false; }
  for (uint8_t i=0; i<len; ++i) {
    int v = Wire.read();
    if (v < 0) return false;
    buf[i] = static_cast<uint8_t>(v);
  }
  return true;
}
bool checkSignature() {
  uint8_t sig[8];
  if (!readBlock(0, sig, 8)) return false;
  bool ok = sig[0]==0x8A && sig[1]==0x28 && sig[2]==0xF5;
  if (!ok) Serial.printf("BAD SIGNATURE: %02X %02X %02X\n", sig[0],sig[1],sig[2]);
  return ok;
}
bool capture(uint8_t *buf) {
  if (!checkSignature()) { Serial.println("INITIAL SIGNATURE FAILED"); return false; }
  for (unsigned reg=0; reg<N; reg+=BLOCK) {
    if (!readBlock(reg, buf+reg, BLOCK)) return false;
    delay(100);
    if (!checkSignature()) { Serial.printf("FAILURE AFTER %02X-%02X\n",reg,reg+BLOCK-1); return false; }
    delay(100); yield();
  }
  return true;
}
void printDump(const uint8_t *buf) {
  for (unsigned i=0; i<N; ++i) {
    if (i%16==0) Serial.printf("%02X: ",i);
    Serial.printf("%02X ",buf[i]);
    if (i%16==15) Serial.println();
  }
}
void dumpRegisters() {
  if (!capture(current)) { Serial.println("DUMP INVALID"); return; }
  Serial.println("=== VALID DUMP ==="); printDump(current); Serial.println("=== END ===");
}
void saveBaseline() {
  hasBaseline = capture(baseline);
  if (hasBaseline) { Serial.println("BASELINE SAVED: 240 registers"); printDump(baseline); }
  else Serial.println("BASELINE INVALID");
}
void compareRegisters() {
  if (!hasBaseline) { Serial.println("Save baseline first: b"); return; }
  if (!capture(current)) { Serial.println("COMPARE INVALID"); return; }
  unsigned changed=0;
  Serial.println("=== REGISTER DIFF ===");
  for (unsigned i=0; i<N; ++i) if (baseline[i]!=current[i]) {
    Serial.printf("0x%02X: %02X -> %02X XOR=%02X\n",i,baseline[i],current[i],baseline[i]^current[i]); ++changed;
  }
  Serial.printf("Changed: %u / %u\n",changed,N); Serial.println("=== END ===");
}
void probe() {
  Wire.beginTransmission(CHIP); uint8_t err=Wire.endTransmission();
  Serial.printf("I2C 0x49: %s (status %u)\n",err?"ERROR":"ACK",err);
  Serial.printf("SDA=%d SCL=%d\n",digitalRead(SDA_PIN),digitalRead(SCL_PIN));
}
void readHeader() {
  uint8_t data[16]; if (!readBlock(0,data,16)) return;
  Serial.print("HEADER: "); for (auto v:data) Serial.printf("%02X ",v); Serial.println();
}
void help() { Serial.println("MS9288C Research Tool v4\np probe | s signature | r header | d dump 00-EF | b baseline | c compare | h help"); }
void setup() { Serial.begin(115200); delay(500); Wire.begin(SDA_PIN,SCL_PIN); Wire.setClock(10000); delay(500); help(); }
void loop() {
  if (Serial.available()) switch (Serial.read()) {
    case 'p': probe(); break;
    case 's': Serial.println(checkSignature()?"SIGNATURE OK":"SIGNATURE ERROR"); break;
    case 'r': readHeader(); break;
    case 'd': dumpRegisters(); break;
    case 'b': saveBaseline(); break;
    case 'c': compareRegisters(); break;
    case 'h': help(); break;
  }
  delay(10);
}
