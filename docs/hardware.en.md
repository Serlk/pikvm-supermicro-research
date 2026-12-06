# Hardware

[Русский](hardware.md) | **English**

## Test bench

Raspberry Pi 4 + PoE HAT + C779 HDMI-to-CSI; a VGA-to-HDMI converter with the MS9288C; NodeMCU V3 (ESP8266, LOLIN/Wemos); a multimeter and a CH341A (the latter was not used). No oscilloscope. Whether protective series resistors were present during the successful scan was not recorded.

![Board](../hardware/photos/board-front.webp)
![P6](../hardware/photos/board-p6.webp)

P6 is labeled SDA SCL GND NC. U6 is marked 1117 33; the output is the middle pin / metal tab (3.28 V measured on this unit). Do not connect the 3.3 V rails of the two boards together. Power them separately with a common GND; when flashing or powering down one board, disconnect the signals to avoid backfeed. Do not connect a CH341A directly without checking levels.

| P6 | NodeMCU V3 | MS9288C |
|---|---|---|
| SDA | D2 / GPIO4 | 29 |
| SCL | D1 / GPIO5 | 28 |
| GND | GND | ground |
| NC | leave unconnected | unknown |

The datasheet gives MCUSEL (pin 4): open selects the internal MCU, GND selects an external MCU. The SCL direction is ambiguous in the documentation; use current limiting (for example 330 Ω–1 kΩ in series, checking logic-low levels) and avoid driver contention. Confirm package orientation by the pin 1 mark and the original drawing before soldering; a power pin is next to it. Switch only with power removed. Do not solder on a powered board. In the last confirmed state the jumper is removed and the normal picture works.

## Measurements

| Parameter | Value |
|---|---|
| MCUSEL → GND, before modification | 2.9 MΩ |
| SDA → U6 3.3 V | 9.93 kΩ |
| SCL → U6 3.3 V | 9.88 kΩ |
| SDA → GND | 11.84 kΩ |
| SCL → GND | 11.8 kΩ |
| 3.3 V → GND | 1.92 kΩ |
| U6 VOUT | 3.28 V |
| SDA / SCL idle | 3.27 / 3.27 V |

The resistances are consistent with pull-ups of about 10 kΩ, but this is inferred from measurements, not a traced schematic. U2 and U7 are unpopulated; their purpose is unknown. D12 lit up when HDMI was connected; its purpose is not confirmed.

## Pin reference

From the datasheet used earlier: 4 MCUSEL, 28 SCL, 29 SDA, 9 DDCSDA, 10 DDCSCL. Check against the original datasheet before new wiring. [Datasheet](https://atta.szlcsc.com/upload/public/pdf/source/20250210/1EBF4E071AB49A4E85E40288F8675144.pdf). Not included in the repository.
