# Root-cause investigation

## Pico identity and absent telemetry

Both boards were passively enumerated by stable USB serial identity. No flash, reset request, REPL command or controller/drive command was sent in this investigation. At 115200 baud the Pico yielded zero bytes with DTR deasserted; asserting the USB terminal-connected DTR signal produced ten seconds of advancing control and service heartbeats naming `robot_pico_control_no_wifi`. Uptime advanced from approximately 512 to 522 seconds, with control on core 1 and service on core 0.

This confirms the running application identifies itself as the C++ clean-start skeleton, not MicroPython. It does not prove a byte-for-byte match to a particular UF2. The corresponding repository source deliberately has no UART, networking, motor outputs or encoders. Its CMake disables UART stdio and enables USB stdio. Consequently this deployed application does not provide the legacy UART log/controller integration assumed by US-006's integration procedure. Missing UART traffic does not establish a wiring fault. No Pico upgrade is justified as a prerequisite to this diagnosis.

## ESP32 WebSocket incompatibility

Inspection of the installed SDK source establishes a migration regression: ESP-IDF 5.5's HTTP server invokes the URI handler after completing the WebSocket handshake. In ESP-IDF 6.1.1, the handshake branch optionally invokes `ws_post_handshake_cb`, then explicitly returns before invoking the ordinary URI handler.

The project schedules readiness frames and adds client descriptors only inside `ws_handler`'s `HTTP_GET` branch (`components/network/bridge_network.c`). Its URI registration provides no post-handshake callback, and `CONFIG_HTTPD_WS_POST_HANDSHAKE_CB_SUPPORT` is disabled. Thus a successful upgrade no longer executes readiness/client registration. This directly explains earlier HTTP 101 responses with no readiness frames and a zero registered-client count.

The targeted ESP32 remedy is to use the SDK's pre/post-handshake callback lifecycle for admission and registration, preserving existing WebSocket payloads and transport ownership. It requires a small runtime C/configuration change, beyond the original plan's no-runtime-C-change boundary; that discovery must be reconciled into the implementation plan before editing. A successful build alone did not catch this runtime API incompatibility.

## Scope and uncertainty

Owner requested autonomous investigation. Previous owner-selected motor-powered/raised-track setup was not qualified as motor-isolated. Only USB log reception on the Pico and source/host inspection were used here. GPIO behavior, as-built wiring and clock accuracy were not measured.

The root cause of intermittent TCP resets/recent ESP32 restart is not established by this finding. The missing readiness path is confirmed by SDK/project control flow; it does not prove every prior disconnect shares that cause. Correct the handshake lifecycle and repeat bounded passive network observations before deciding whether a separate stability defect remains.

Pico UART integration is absent in the running skeleton and is a separate implementation task. Do not silently restore MicroPython or flash the richer migrated C++ target merely to satisfy the old procedure. US-006 remains open, legacy SDK cleanup stays gated, and no existing physical evidence was rewritten.
