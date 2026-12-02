# Procedure and identity

Confirm stable CP2102N USB identity fa1b9b06ce1aef1186e10c764909ffd0,
no port holders, unchanged wiring and isolated motor supply. Reuse the owner's
implementation authorization only for ESP32 flashing, reset and console capture.
Stop on identity/setup mismatch, unexpected motion, abnormal heating/current,
reset, failed acceptance or inconclusive bounds. Do not touch the Pico port.

Activate ESP-IDF 6.1.1; build ordinary configuration and finite normal/flood
sdkconfig copies. Retain image hashes before replacing a disposable build.
Flash the exact stable ESP32 serial-by-id target; verify writes. Establish
network readiness after reset before timing the scenarios. Normal fixture
10 Hz/300 lines; reset for reconnect and capacity scenarios. Flood fixture
1000 Hz/60000 lines, start after two clients and 2000 ms; esp_timer independent
of the unchanged 100 Hz scheduler. Run gateway_log_probe.py --host
192.168.178.44 --scenario normal|reconnect|capacity|backpressure --output <new.json>.
Poll health, retain console completion count/duration and failure reports.
Restore the ordinary image (fixture disabled), verify health and route removal.

Repository baseline ESP32 608c55773841dd1572d002c7349c2ad36de96f72 plus
US-008 working-tree implementation identified by source-identities.json; parent
baseline 2666fe26bda8c8fd1920e1148a11a638d298f545. Parent integrated snapshot
records final child revision separately. App/image hashes, fixture config hashes
and explicit settings are retained in the JSON artifacts. Console byte stream
may include non-UTF8 noise; original bytes are preserved.
