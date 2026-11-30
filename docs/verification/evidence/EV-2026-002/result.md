# US-006 Flash and Initial Startup

The owner requested flashing the connected ESP32 and confirmed physical motor-power isolation. This is a human-reported setup fact, not a measurement. The exact CP2102N USB serial identity was matched before writing the qualified images in `images.json`.

Flash exited zero; bootloader, partition table and app writes each passed hash verification. The ESP32 reset automatically; no manual BOOT press was required. Chip identification reported ESP32-D0WD-V3 revision v3.1. This identifies the chip, not the exact carrier board model or wiring.

The eight-second serial sample contains a boot, app startup, controller UART startup, Bluetooth discovery, Wi-Fi station IP assignment and bridge readiness. Opening the serial port may affect reset lines despite no explicit reset command, so this is one observed startup, not a qualified cold-boot repetition. Network addresses/configuration lines are redacted in the retained derivative; the original working capture is under ignored `temp/us006/`.

The flasher warned that its detected crystal estimate was 41.01 MHz versus normalized 40 MHz. Writes and verification succeeded. Clock accuracy was not measured; this warning remains a limitation to investigate if runtime instability occurs. Bluetooth startup briefly logged HCI-not-ready before discovery became enabled; pairing/reconnection remains untested.

This bundle passes only flash and initial startup. It does not complete T007's repeated boots/resets and Wi-Fi loss/recovery, T008's two-client/Pico logs, or T009's controller pairing/reconnect/heartbeat. No legacy cleanup occurred. Keep motor power isolated for the remaining qualification.
