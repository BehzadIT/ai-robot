# US-008 device qualification — incomplete

Observed 2026-12-01. ESP32-only test, owner confirmed motor supply isolated,
unchanged wiring and connected device. Existing implementation instruction was
reused as deployment authorization; no motion or Pico flashing performed.
Stable USB identity: CP2102N fa1b9b06ce1aef1186e10c764909ffd0.
Running baseline console identified robot_esp32_platform on ESP-IDF 6.1.1,
IP 192.168.178.44. Parent baseline 2666fe26bda8c8fd1920e1148a11a638d298f545;
ESP32 baseline 608c55773841dd1572d002c7349c2ad36de96f72 plus uncommitted US-008 changes.

Host suite: 15 tests pass; corrected ordinary and 10Hz fixture builds succeed.
Independent delivery review found failed-close scheduling and probe defects;
one correction pass added immediate shutdown and corrected probe timing/saturation
checks. Host tests pass after correction. Retrospective baseline failure was
checked; no pre-change red chronology is claimed.

Three normal probe attempts failed. Empty assertion strings in the initial
probe reports prevent attributing each early failure precisely. A later direct
Python health diagnostic observed log_callback_max_us=10184 and log_slots_peak=1,
which exceeds the fixed 10000us callback budget. Its health request completed
in 30ms; an earlier curl health request completed in 72ms. No full normal,
reconnect, capacity or backpressure acceptance pass is claimed. Qualification
stopped on the failed bound. Ordinary injection-disabled image restoration is
recorded separately after deployment. No threshold was relaxed.

Fixture config: HZ=10, LINES=300, START_DELAY_MS=2000; FreeRTOS tick100Hz.
Image hashes identify corrected binaries in images.json. Test traffic is gateway
labeled, not Pico evidence. Raw failed reports are retained alongside this result.
This bundle is a failed/incomplete device observation, not a Done claim.
