# Telemetry Protocol

## Purpose
Document the observable telemetry and logging formats used between the Pico, ESP32, and bench tools.

## Observed deployment — 2026-11-30

The connected Pico runs the clean C++ USB-heartbeat skeleton, not the legacy
MicroPython application. The legacy protocol/logging implementations described
below are retained contracts, not proof they are active on that board. Pico
UART/controller/control integration remains unfinished. ESP32 readiness and
WebSocket client lifecycle pass on IDF 6.1.1; full robot integration is not
qualified. See [Pico runtime evidence](../verification/evidence/EV-2026-005/result.md)
and [gateway evidence](../verification/evidence/EV-2026-006/result.md).

## Current status
- `Implemented`: line-oriented UART log stream.
- `Implemented`: JSON telemetry packets from the Pico logger helper.
- `Planned`: ESP32 wireless gateway exposes logs, structured stats, and
  diagnostics to Android and bench clients without making telemetry part of the
  safety/control path.

## UART line behavior
- Plain `print()` output is mirrored to UART with tick prefixing.
- Structured logs emit line-oriented text with level and tick data.
- ESP32 forwards UART lines as WebSocket text frames.
- ESP32 also emits a small set of bridge-owned text lines prefixed with `[bridge]` for important lifecycle and warning conditions.
- New WebSocket clients currently receive readiness text and readiness JSON before joining the live stream.

## Target clean-start behavior
- ESP32 is the target wireless endpoint for robot logs, stats, and diagnostics.
- Log and stats WebSocket traffic is best-effort and may be dropped or
  throttled under backpressure.
- Command/control freshness must not depend on log delivery.
- The ESP32 may expose separate WebSocket routes for logs, stats, and control,
  but those routes should be served by one HTTP/WebSocket server.
- `/ws/logs` replaces `/ws` outright under the owner decision in US-008;
  update bench tools together rather than retaining a compatibility alias.

## US-008 gateway log contract

US-008 gateway delivery is device-qualified on 2026-12-02; see
[EV-2026-008](../verification/evidence/EV-2026-008/result.md). This does not
qualify live Pico-originated UART traffic. multiple `/ws/logs` clients share one server and the
readiness text, then readiness JSON, followed by live text logs without
replay. Four registered clients are allowed in total on `/ws/logs`;
a fifth is rejected with HTTP 503 before upgrade. Readiness failure must not
register a client. `/healthz` remains available.

Network payloads are limited to 511 bytes plus NUL; UART lines retain their
384-byte limit and existing truncation behavior. Eight fixed broadcast slots
include queued and in-flight work, with at most 6144 bytes of new pool storage.
Full admission drops the new log and increments a counter. One drain callback
attempts one recipient of a shared broadcast, retaining its cursor until complete,
using one nonblocking single-attempt
write of the coalesced header and payload per text frame. Failed or incomplete writes close only that session.
Connection generations and server epochs prevent stale delivery after reuse.
No client-registry lock spans socket I/O.

Health adds log-client counts, drops, send errors and current/peak pool occupancy.
The total client count equals the sum of route counts. Configuration lives in
the owning platform configuration header/module. Separate routes do not by
themselves isolate server scheduling: device qualification must establish the
story's 1 s health/healthy-client thresholds, while recording callback wall time as diagnostics under its fixed
flood scenario. These thresholds do not establish control latency guarantees.
Control routing and structured stats are later stories; Pico retains all
command-admission and motor/safety authority. Test traffic is explicitly labeled
`[bridge][US-008-test]`, never represented as Pico-originated.

## Structured telemetry packet
Current `telemetry()` output contains:
- `t`
- `tag`
- `data`

## Notes
The telemetry path is optimized for observability during live robot motion without halting execution.

## Related Docs
- System architecture: `../overview/system-architecture.md`
- Logging and telemetry: `../firmware/logging-and-telemetry.md`
- ESP32 telemetry bridge: `../control-and-apps/esp32-telemetry-bridge.md`
