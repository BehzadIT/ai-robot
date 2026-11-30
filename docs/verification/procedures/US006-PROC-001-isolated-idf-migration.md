# US006-PROC-001: Isolated ESP-IDF 6.1.1 Qualification

Version: 2. Story: [US-006](../../backlog/items/US-006-migrate-esp32-platform-to-esp-idf-6-1-1/README.md).

## Scope status — 2026-11-30

This is the original wider isolated qualification procedure. The owner rescaled
US-006 to completed SDK migration and gateway lifecycle correction. Repeated
boot/Wi-Fi, Pico UART/controller and cleanup stages below are retained for
separately planned follow-up work; they are not claimed complete or required
for the rescaled story's Done transition. See the story's deferred-work record.
The owner waived a separate image-approval interaction for the authorized
ESP32 flashes. Exact identity, applicable physical setup and task authority
remain necessary; this procedure does not broaden future physical authority.

## Goal

Qualify the migrated ESP32 firmware on the existing ESP32/Pico/controller
bench without motor or traction power. This procedure is pending execution.

## Why this is needed

A host build cannot prove Wi-Fi, Bluetooth, UART, concurrent clients, or
repeated-state transport. All checks must pass before legacy SDK cleanup.

## Tools and protective equipment

Host with ESP-IDF 6.1.1, identified USB serial cables, ESP32, Pico with existing
firmware, existing debug/controller UART harness, neutral Bluetooth controller,
controllable Wi-Fi access point, and two independent `websocat` clients.
Use eye protection near the assembled chassis. No fabrication or exposed
high-current work is part of this procedure.

## Safe setup

Owner confirms how traction/motor-driver power is physically disconnected and
that USB/logic power cannot backfeed that path. An unknown power path blocks
this procedure. A software stop or lifted tracks is insufficient isolation.
Do not manipulate unidentified battery/BMS connections. Preserve the existing
UART wiring: Pico GP0 TX to ESP32 GPIO16 RX, GP1 RX to GPIO17 TX; ESP32 GPIO25
TX to Pico GP5 RX, GPIO26 RX to Pico GP4 TX, with the documented common ground.
Do not rewire under this procedure. Any required wiring change needs a separate
review and approval. Only the named logic boards receive USB/logic power.

## Procedure

1. Retain host build/tests/doctor outputs and image SHA-256, current ESP32 and
   Pico Git identities and dirty diffs. Record operator, timestamps, controller
   identity, existing wiring, and isolation confirmation. Resolve the USB serial
   identity passively (USB serial number, VID/PID and stable by-id path where
   available); owner confirms which physical ESP32 it belongs to. Do not infer
   board identity from `/dev/ttyUSB0` alone. Record `Q-US002-004` only to the
   extent supported by actual identity evidence.
2. Obtain explicit Gate 1 approval for that exact ESP32 port, image hash and
   isolated setup. No flash before this approval. Reconfirm identity after
   reconnects; changed identity or setup invalidates continuation.
3. From the ESP32 repo, activate the selected 6.1.1 environment and use
   `idf.py -B ../temp/us006/build-qualified -p <confirmed-port> flash`.
   Capture flash output and monitor serial separately. Use the exact qualified
   image; rebuilding after approval requires revalidating its hash.
4. Capture three USB/cold boots and three software resets. For each, record
   boot identity, expected serial logs and successful Wi-Fi connection. Record
   the actual gateway address privately; never retain credentials in evidence.
5. With serial capture running, interrupt and restore the test access point
   three times. Record loss and recovery for every cycle and verify `/healthz`
   and a new `/ws` connection after recovery. Each boot/recovery must complete
   within 60 seconds; otherwise retain failure/inconclusive evidence and stop.
   Use a dedicated test AP or owner-controlled test network so disruption does
   not affect unrelated users.
6. Start two independent `websocat ws://<gateway>/ws` processes with separate
   timestamped captures. Observe readiness and at least ten identifiable live
   Pico log lines in both clients. Use existing Pico log production without
   changing Pico firmware. Correlate source lines to both outputs. Disconnect
   client A and prove B receives subsequent lines; reconnect A, disconnect B,
   and prove A continues. Check frame format against the current telemetry
   contract. Missing Pico source logging is inconclusive, not a pass.
7. With controller neutral, pair once, then perform three controller
   disconnect/reconnect cycles, capturing ESP32 and Pico diagnostics together.
   Each cycle must reconnect within 60 seconds. Exercise a non-motion button
   state with traction power disabled and correlate it to a Pico snapshot.
8. Keep controls steady and neutral for 30 seconds. Record Pico receiver frame
   count/freshness before and after and watch for stale/malformed transitions
   throughout. Counts must advance and freshness must remain valid. Correlate
   with unchanged `HEARTBEAT_PERIOD_MS = 100` and frame layout in source.
   This demonstrates repeated-state transport, not measured per-edge jitter.
   If the current Pico firmware cannot expose these observations, record the
   check as inconclusive and stop; do not substitute host mocks or modify Pico.
9. End serial/client captures and record pass/fail/inconclusive for each check.
   Any failed or inconclusive check preserves all 5.5 installation artifacts.
   Only complete device success unlocks the fresh legacy audit and cleanup
   dry run. Deletion requires a separate exact manifest and explicit approval.

## Expected result and tolerance

All repetitions succeed, both clients preserve the telemetry contract, Pico
logs arrive at both, controller pairing/reconnection works, and steady-state
frames advance for 30 seconds without stale input. The source heartbeat stays
100 ms; no timing-instrument precision is claimed. The 60-second observation
windows bound this procedure and do not establish a new runtime SLA.

## Failure indications

Unexpected resets, Wi-Fi recovery failure, missing/corrupt frames, client
interference, failed Bluetooth reconnect, stalled counters, stale controller
input, or missing diagnostics. Capture the failure before any repair attempt.

## Stop conditions

Stop for ambiguous/changed device identity, changed wiring, missing isolation,
motion-capable power, non-neutral controller, unexpected motion, heat/odor,
brownout loops, or any failed/inconclusive check. Disconnect only the known
logic supply if safe. No motion, powered traction, or battery work is permitted.

## How the result changes the decision

Passing every check permits the fresh legacy content audit. It does not
approve deletion. Failure/inconclusive results leave US-006 open and retain 5.5.

## Evidence to retain

Stage raw captures under ignored `temp/us006/` and promote a new append-only
`docs/verification/evidence/EV-YYYY-NNN` bundle using the repository schema when
physical observations exist. Include US-006, component-esp32-dev-board-01,
operator/time, board/port identity, approval text, isolation observation, both
Git identities, actual SDK version, image hashes and per-check outcomes.
Suggested filenames: `flash.log`, `esp32-serial.log`, `pico-serial.log`,
`boots.csv`, `wifi-recovery.csv`, `ws-a.log`, `ws-b.log`,
`controller-reconnect.csv`, `pico-heartbeat-before.json`,
`pico-heartbeat-after.json`, `observations.md`. Retain timestamps and hashes;
never overwrite earlier evidence. Exclude Wi-Fi credentials, tokens and other
secrets from captures and promoted diffs.
