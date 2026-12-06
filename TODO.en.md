# TODO / backlog

[Русский](TODO.md) | **English**

No hard deadlines. The priorities below keep the context for picking the work up again.

## P0 — verify and preserve results

- [x] Save board photos, CAD and experiment logs.
- [x] Confirm I²C ACK at 0x49 in external MCUSEL mode.
- [x] Confirm addressed reads and a stable 00–EF range.
- [x] Locate the failure after the F0–FF block.
- [x] Confirm the switch is reversible: the normal picture came back.
- [ ] Compile the sketches and test them on a real NodeMCU; record the ESP8266 Core version and board settings.
- [ ] Take a new full addressed dump of 00–EF (the earlier complete valid dump was not preserved; only excerpts exist).
- [ ] Check U6 VIN/VOUT, the other power rails and P6 before/after removing VGA; rule out phantom powering through signal lines.
- [ ] Check line levels and modes before active access; do not scan in normal mode until it is confirmed there is no conflict.

## P1 — cheap and reversible experiments

- [ ] Read the current C779 EDID (`kvmd-edidconf`, check the actual file path for your PiKVM version) and keep a backup.
- [ ] Try an EDID with 720×400@70 as the preferred DTD and as an established timing; restore the original afterwards. Check real POST and C779 timings. EDID does not add hardware support.
- [ ] Probe the unpopulated U2/U7: pins 4/5/6/8 against GND/SDA/SCL/3V3; check separate HDMI/VGA DDC and other nets; do not fit an EEPROM blindly.
- [ ] Check passive P6 activity while the onboard MCU starts; use a proper logic analyzer if possible. The ESP8266 may miss pulses.
- [ ] Find or request from MacroSilicon a register map, SDK, an external MCU init example, and details on bank select and the configuration EEPROM format.

## P2 — if documentation or personal interest appears

- [ ] Fit a reversible MCUSEL jumper; change its state only with the board powered off.
- [ ] Check whether factory settings can be accessed without disabling the onboard MCU and without a bus conflict. Previous attempt: NACK in normal mode.
- [ ] Identify PLL/ADC/HPD/sync/HDMI registers; do not write unknown values blindly.
- [ ] Explore F0–FF only with documentation or a controlled method; a bank switch or address wrap is possible but unconfirmed.
- [ ] Take controlled dumps with VGA 640×480@60, 800×600@60, 1024×768@60 and 720×400@70. Compare repeated dumps under unchanged conditions.
- [ ] Implement external initialization of a standard mode, then 720×400@70, then automatic detection of mode changes.
- [ ] Test cold start, no VGA, HDMI HPD, server reboot, POST, BIOS and handover to Linux; make sure nothing hangs.
- [ ] Compare OSSC, a proven converter on a different chip and a custom driver by price, time and latency. Stop the research if that makes more sense.

## Enclosure

- [ ] Measure the PoE HAT and C779 height, hole spacing, and the size of the future VGA module and cables.
- [ ] Check USB OTG with proper VBUS isolation following the PiKVM schematic; never feed power back into the server.
- [ ] Test the FreeCAD macro and save an FCStd; test-print the port and mounting areas.
- [ ] Check thermals, SD access, the CSI ribbon, lid fastening, magnetic pads, cable strain and a safety tether.

## Success criteria

Stable capture of Supermicro POST/BIOS 720×400@70 and graphics modes, automatic switching without manual steps, no phantom powering, confirmed reproducibility. Until then the status stays experimental.
