# PiKVM VGA research — MS9288C

[Русский](README.md) | **English**

An experimental DIY PiKVM built on a Raspberry Pi 4 with PoE and a C779 HDMI-to-CSI bridge, plus research into the MacroSilicon MS9288C VGA-to-HDMI converter for server text modes.

**Status: research paused, not finished.** Returning the board to normal operation is confirmed; 720×400 @ 70 Hz support through the MS9288C is NOT implemented. The goal is to keep the results reproducible, not to promise a working product.

## Results as of 2026-12-06

- Board VGA-HDMI_OFY, PCB marking 2018-11-22, U12 is the MS9288C.
- P6 SDA/SCL have continuity to pins 29/28; no connection to HDMI DDC or VGA DDC was found.
- With MCUSEL (pin 4) tied to GND: I²C ACK at 7-bit address `0x49`, registers can be read, and the normal picture disappears.
- With the jumper removed: the picture comes back; `0x49` answers NACK.
- The first three bytes `8A 28 F5` are an observed signature, not a proven chip ID.
- Addressed reads with STOP and with Repeated START are confirmed; a 5 ms delay between setting the address and RX works.
- The range `00–EF` was read; several comparisons under unchanged conditions showed zero changes. Reading the `F0–FF` block reproducibly broke the signature read in a diagnostic run. The cause is unknown.
- After VGA was disconnected the device answered NACK: possibly a power/ground dependency or interface state; not investigated.

## Layout

| Path | Contents |
|---|---|
| `firmware/` | Arduino sketches for NodeMCU V3 ESP8266: passive monitor, scanner, read test, diagnostic and limited dumpers |
| `data/raw/` | Excerpts of actual logs; incomplete logs are not padded with made-up bytes |
| `tools/` | Python tool that compares dumps address by address |
| `hardware/case/v01..v03/` | Enclosure versions: STL, STEP, FreeCAD macro; v03 also CadQuery |
| `hardware/photos/` | Photos of the board, the test bench and the console |
| `docs/` | Wiring, research log, hypotheses, alternatives, references |
| `TODO.md` | Unfinished experiments and success criteria |

## Quick start

1. Read the [board description and precautions](docs/hardware.en.md).
2. In the Arduino IDE install the ESP8266 Arduino Core; select NodeMCU 1.0 (ESP-12E Module) or the configuration that matches your board. Serial monitor at 115200, CPU 80 MHz is the conservative setting.
3. Physically disconnect P6 from the NodeMCU before flashing. In normal mode MCUSEL is open; active scanning is not recommended then because of a possible output conflict.
4. If you continue with external mode, check wiring and power, then use `firmware/research_v4/research_v4.ino`. Commands: `p`, `s`, `r`, `d`, `b`, `c`, `h`. Do not access `F0–FF`.
5. Save the whole serial output together with a description of the setup, not just the diff. The baseline is kept in RAM.

For the enclosure, start with [v03](hardware/case/v03/README.txt). The FreeCAD macro builds an editable model; there is no ready FCStd. Real fit, PoE height, magnets and running the macro in FreeCAD have not been tested.

## Not included

Vendor firmware, third-party datasheets and code (links only), and a ready custom MS9288C firmware. Register access is not the same as recovering the initialization algorithm. The sketches are given in a compact, documented form rather than as every intermediate version; the current revisions have not yet been build-tested on an ESP8266.

## License

© 2026 serlk.

- Code — sketches in `firmware/`, `tools/`, the FreeCAD macros and the CadQuery script in `hardware/case/` — is licensed under the [GNU GPL v3.0 or later](LICENSE) (GPL-3.0-or-later).
- Documentation, data in `data/`, photos and enclosure models (STL, STEP) are licensed under [CC BY 4.0](LICENSE-DOCS).

Linked third-party material (datasheets, other projects) is not covered by these licenses.
