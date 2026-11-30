# ESP32 WebSocket migration correction verification

## Result

The owner-requested ESP32-only correction was flashed to the same stable
CP2102N USB serial identity. Esptool exited zero; bootloader, partition table
and app write hashes verified. App hash is recorded in images.json. The
connected Pico C++ skeleton was not reflashed or changed. No application drive
or controller frames were sent.

The full receive-only lifecycle probe passed 28 count/health observations:
both clients received readiness text and JSON, counts tracked either client
closing and replacement, ten reconnect cycles succeeded, four simultaneous
clients were admitted and the fifth received HTTP 503 before upgrade, and the
registered count returned to zero. Gateway uptime stayed monotonic during the
successful probe. The corresponding serial capture shows successful readiness
sends and registrations. A second check using two ordinary websocat processes
also passed: both received readiness, both stayed registered for ten seconds,
and terminating A left B running and registered. Health counts were
0, 2, 2, 2, 2, 2, 1 during that check. Both test clients were then terminated.

## Implementation and review

IDF 6 pre/post-handshake callbacks replace the old GET/timer initialization.
The custom close callback now also closes the underlying socket, correcting a
pre-existing leak discovered during this fix. Telemetry formatters, controller
transport/heartbeat and Pico/Android production code are unchanged. Fourteen
host regression tests pass, including a C harness exercising the production
callbacks with SDK stubs. The fresh IDF 6.1.1 build passed. Independent read-only
source review found no binding blockers; see the linked correction record.

## Retained failed attempt and limitations

The first post-flash probe reached health and received one client's readiness,
but timed out before completing the second connection. It is retained as
probe-first-attempt.json; the cause of that isolated timeout is not established.
A subsequent startup capture and a full probe with concurrent serial reception
passed, followed by an independent ordinary-websocat check. Opening the ESP32
USB serial port produced an observed boot, so no reset count or long-duration
stability claim is inferred across these captures. Monotonic uptime applies
within each successful network check only.

The raw-TCP probe closes sockets without a WebSocket close frame, so the serial
capture includes expected header-read/EOF warnings during disconnect testing.
There was also one HTTP-server control-queue-full warning at simultaneous
four-client teardown; the probe still observed return to zero clients. This is
not a warning-free or indefinite stress qualification.

Setup followed the owner's retained powered-track configuration with the Pico
identified as the no-hardware-output C++ skeleton; motor-power isolation was not
reconfirmed and no isolated bench claim is made. Flash/reset affected only the
ESP32. No live Pico UART data, controller-to-Pico integration, motor behavior,
Wi-Fi outage recovery or overall US-006 completion is qualified. Legacy SDK
artifacts remain intact. Missing Pico integration is assigned to separate
future stories by the owner.
