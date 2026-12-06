# References and alternative directions

[Русский](references.md) | **English**

Links collected during the research; page availability and prices may change. These are not purchase recommendations.

- [MS9288C datasheet](https://atta.szlcsc.com/upload/public/pdf/source/20250210/1EBF4E071AB49A4E85E40288F8675144.pdf) — pinout, MCUSEL mode; no public register map was found in the earlier search.
- [Hands-on MS9288C / Dell R720 investigation](https://www.aoisnow.net/blog/archives/3913) — BIOS issues were reported.
- [carrotIndustries/usbkvm](https://github.com/carrotIndustries/usbkvm) — an interesting open hardware project.
- [LibreHDMI](https://github.com/Nold360/LibreHDMI) — related MS9288A.
- [MacroSilicon firmware research](https://github.com/kraln/macrosilicon_firmware), [amnemonic/MacroSilicon](https://github.com/amnemonic/MacroSilicon) — related controllers; MS9288C support not proven.
- [PiKVM](https://docs.pikvm.org/) — EDID and USB OTG configuration.
- [OSSC firmware](https://github.com/marqs85/ossc), [PCB](https://github.com/marqs85/ossc_pcb), [wiki](https://junkerhq.net/xrgb/index.php/OSSC) — programmable 400p VGA digitizing.
- [TVP7002](https://www.ti.com/lit/ds/symlink/tvp7002.pdf), [Analog Devices: HDMI made easy](https://www.analog.com/en/resources/analog-dialogue/articles/hdmi-made-easy.html) — VGA ADC + digital HDMI TX, an alternative architecture.
- [Server adapter tests](https://technotim.com/posts/vga-hdmi-server/) — check the specific revision and mode.

## Alternatives

OSSC is interesting because it can set sampling for 720×400@70, but size/price and automatic switching need testing. VGA-to-USB UVC — check input modes and ARM/V4L2. ATEN CN8000A/CN9000 — a separate alternative project about upgrading the client; no custom firmware has been installed. For direct VGA-to-CSI, TVP7002 + TC358746 was considered; interface/driver compatibility is not proven. For VGA-to-HDMI — AD9983A + ADV7513; the ZVI RGB2HDMI module (ADV7513) takes digital RGB and needs a separate ADC.

## Reference timings

| Mode | H total | V total | Pixel clock (MHz) |
|---|---:|---:|---:|
| 720×400@70 | 900 | 449 | 28.322 |
| 640×480@60 | 800 | 525 | 25.175 |
| 800×600@60 | 1056 | 628 | 40.000 |
| 1024×768@60 | 1344 | 806 | 65.000 |

Classic 720×400: H active 720, V active 400, H sync negative, V sync positive. On Arch with AST DRM the mode may be missing; `nomodeset vga=normal` only applies in a suitable legacy configuration. Do not treat the current console as proof of VGA text mode. Check the real video signal, for example `v4l2-ctl -d /dev/video0 --query-dv-timings` with the correct capture device.
