# Ссылки и альтернативные направления

**Русский** | [English](references.en.md)

Ссылки собраны в ходе исследования; доступность страниц и цены могут меняться. Это не рекомендации для покупки.

- [MS9288C datasheet](https://atta.szlcsc.com/upload/public/pdf/source/20250210/1EBF4E071AB49A4E85E40288F8675144.pdf) — пины, режим MCUSEL; публичная карта регистров не найдена в прежнем поиске.
- [Практическое исследование MS9288C / Dell R720](https://www.aoisnow.net/blog/archives/3913) — сообщалось о проблемах BIOS.
- [carrotIndustries/usbkvm](https://github.com/carrotIndustries/usbkvm) — интересный открытый аппаратный проект.
- [LibreHDMI](https://github.com/Nold360/LibreHDMI) — родственная MS9288A.
- [MacroSilicon firmware research](https://github.com/kraln/macrosilicon_firmware), [amnemonic/MacroSilicon](https://github.com/amnemonic/MacroSilicon) — родственные контроллеры, не доказанная поддержка MS9288C.
- [PiKVM](https://docs.pikvm.org/) — конфигурация EDID и USB OTG.
- [OSSC firmware](https://github.com/marqs85/ossc), [PCB](https://github.com/marqs85/ossc_pcb), [wiki](https://junkerhq.net/xrgb/index.php/OSSC) — программируемая оцифровка VGA 400p.
- [TVP7002](https://www.ti.com/lit/ds/symlink/tvp7002.pdf), [Analog Devices HDMI made easy](https://www.analog.com/en/resources/analog-dialogue/articles/hdmi-made-easy.html) — VGA ADC + цифровой HDMI TX, альтернативная архитектура.
- [Тесты серверных адаптеров](https://technotim.com/posts/vga-hdmi-server/) — проверять конкретную ревизию и режим.

## Альтернативы

OSSC — интересен возможностью задавать sampling 720×400@70, но размер/цена и автоматическое переключение требуют теста. VGA–USB UVC — проверить режимы входа и ARM/V4L2. ATEN CN8000A/CN9000 — альтернативный отдельный проект по модернизации клиента; готовая кастомная прошивка не установлена. Для прямого VGA–CSI рассматривались TVP7002 + TC358746, совместимость интерфейсов/драйвера не доказана. Для VGA–HDMI — AD9983A + ADV7513; модуль ZVI RGB2HDMI на ADV7513 принимает цифровой RGB и требует отдельного АЦП.

## Контрольные тайминги

| Режим | H total | V total | Pixel clock (MHz) |
|---|---:|---:|---:|
| 720×400@70 | 900 | 449 | 28.322 |
| 640×480@60 | 800 | 525 | 25.175 |
| 800×600@60 | 1056 | 628 | 40.000 |
| 1024×768@60 | 1344 | 806 | 65.000 |

Для классического 720×400: H active 720, V active 400, H sync negative, V sync positive. В Arch с AST DRM режим может отсутствовать; `nomodeset vga=normal` применим только в подходящей legacy-конфигурации. Не считать текущую консоль доказательством VGA text mode. Проверять реальный видеосигнал, например `v4l2-ctl -d /dev/video0 --query-dv-timings` с правильным устройством захвата.
