# Logging And Telemetry

## Purpose
Describe logging and telemetry as a cross-system behavior.

Detailed Pico logging implementation notes live in
`../../robot-pico-platform/docs/logging-and-telemetry.md`. ESP32 bridge details
live in `../../robot-esp32-platform/docs/telemetry-bridge.md`.

## System-Level Behavior
- Pico produces runtime logs and telemetry.
- ESP32 bridges Pico UART output to WebSocket clients for bench diagnostics.
- Logging must preserve the Pico REPL and avoid blocking safety-critical control
  behavior.
- The Pico's normal USB REPL/stdout path must stay direct. Only the custom UART
  logging path should be serialized; lock-coupling USB stdout to the logger was
  bench-verified to break `mpremote` raw-REPL access.
- Telemetry should help diagnose transport, control, hardware, and safety state
  without moving ownership away from the Pico.

## Related Docs
- Parent telemetry protocol: `../interfaces/telemetry-protocol.md`
- Parent ESP32 role: `../control-and-apps/esp32-telemetry-bridge.md`
- Pico implementation: `../../robot-pico-platform/docs/logging-and-telemetry.md`
- ESP32 implementation: `../../robot-esp32-platform/docs/telemetry-bridge.md`

## Observed deployment — 2026-11-30

The connected Pico runs the clean C++ USB-heartbeat skeleton, not the legacy
MicroPython application. The legacy protocol/logging implementations described
below are retained contracts, not proof they are active on that board. Pico
UART/controller/control integration remains unfinished. ESP32 readiness and
WebSocket client lifecycle pass on IDF 6.1.1; full robot integration is not
qualified. See [Pico runtime evidence](../verification/evidence/EV-2026-005/result.md)
and [gateway evidence](../verification/evidence/EV-2026-006/result.md).
