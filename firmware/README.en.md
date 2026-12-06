# ESP8266 sketches

[Русский](README.md) | **English**

Open each `.ino` separately; the folder name matches the sketch name. These are compact revisions, not every intermediate variant. `research_v4` uses the algorithm verified on the bench and also prints the baseline on the `b` command so it can be saved. The rest are auxiliary diagnostic sketches. The current revisions have not yet been compiled or tested on hardware.

NodeMCU V3 / ESP8266, D2 (GPIO4) SDA, D1 (GPIO5) SCL, GND. 115200 baud. ESP8266 Core: https://arduino.esp8266.com/stable/package_esp8266com_index.json

Active access only in confirmed external mode. Do not scan while MCUSEL is open without checking the bus mode. Do not read F0–FF in the working dumper. Do not connect signals to an unpowered device. Disconnect P6 while flashing. There are no commands that write register values. Setting the read address and reading unknown registers can still have side effects.

A separate v3 with a full scan (including F0–FF) is not included; its actual output is kept in `data/raw`.
