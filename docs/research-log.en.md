# Research log

[Русский](research-log.md) | **English**

Summary of work from 2–6 December 2026; exact times of individual tests were not recorded. Original output excerpts are in `data/raw`. The sequence shows how the experiment developed, not a lab protocol with full conditions for every measurement.

1. **Enclosure**: v01 180×155×43 mm; v02 — C779 moved under the lid; v03 165×105×54 mm, clear rear wall with two magnetic mounting pads. CAD is kept unchanged.
2. **Problem**: Supermicro VGA POST 720×400@70 does not work through several adapters; with a direct HDMI connection PiKVM handles this mode. The Arch console uses the `astdrmfb` framebuffer, 1024×768, VGA-1, ASPEED rev 30; this does not confirm that 720×400 is currently present.
3. **Hardware access**: MS9288C, P6, measurements and continuity checks (see hardware.en.md). The passive counter recorded 127/287 and 26/67 edges at power-up; the decoder got no valid packets during startup/HDMI/VGA. The cause is not proven.
4. **External MCU**: MCUSEL soldered to ground; the normal picture disappeared; the scanner found 0x49. At first RX=0 because the converter was not powered. After power was applied, RX=16 and signature `8A 28 F5`.
5. **NodeMCU**: flashing with the converter powered caused a bootloop with Fatal exception (28); with the converter unpowered, flashing worked. Backfeed is a hypothesis, not a proven cause.
6. **Addressing**: sequential reads returned different blocks; the assumed continuous dump had a cumulative offset, so its addresses should not be trusted. Explicit address setting and overlapping reads are confirmed. STOP and Repeated START gave the same result; lengths 1/2/4/8/16 are correct.
7. **Failure**: a full sweep was accompanied by loss of the signature. Checking after each block located the failure after F0–FF. Restarting the converter restored the signature. The cause (bank, wrap-around, side effect or something else) is unknown.
8. **v4**: limited to 00–EF. Five comparisons gave Changed: 0 / 240; with VGA disconnected — TX ERROR at 00: 2. Not enough data to claim a working sync detector; power and interface state were not checked after the failure.
9. **Restore**: the MCUSEL jumper came off, I²C 0x49 NACK, SDA/SCL=1/1; the normal picture came back. Active research was paused at this point.

## Unconfirmed hypotheses

- `8A 28 F5` is the chip ID (so far only a stable signature).
- U2/U7 are an EDID/HDCP EEPROM or an external MCU.
- `0x86–0xA4` are sync measurement registers: changes seen in an invalid dump do not establish their purpose.
- 0xFF is a bank switch; no causal link to a specific register is established.
- The onboard MCU is never reachable through P6: only NACK at 0x49 in the observed normal mode is proven.
- Working VGA 1024×768 does not mean support for classic POST 720×400@70.
