# Project Summary

## Purpose
This documentation set is the canonical working reference for the DIY tracked robot project spanning mechanics, power, firmware, telemetry, and operator control.

## Current status
- `Verified 2026-12-02`: ESP32 `/ws/logs` passes concurrent log delivery, reconnect, four-client capacity and bounded flood qualification; `/ws` was removed. Evidence: [EV-2026-008](../verification/evidence/EV-2026-008/result.md). Test traffic was gateway-generated; live Pico integration is not qualified.
- `Observed 2026-11-30`: the connected Pico runs the C++ `robot_pico_control_no_wifi` skeleton with USB service/control heartbeats; UART integration and drivetrain behavior are not implemented in that target.
- `Legacy implementation`: MicroPython motor control, control endpoints and UART logging remain in the repository; they are not the application observed on the connected Pico.
- `Verified 2026-11-30`: ESP32 builds/runs with ESP-IDF 6.1.1 and passes WebSocket readiness, multiple-client, reconnect and capacity checks. Pico UART forwarding remains implemented in ESP32 code but is not end-to-end qualified with the connected skeleton.
- `Implemented`: Android app sends drive and stop commands over WebSocket.
- `Planned`: next clean-start C++ architecture moves robot wireless gateway
  duties to the ESP32 and keeps Pico Wi-Fi/CYW43 out of the reliable control
  firmware dependency path.
- `Owner reported`: the current robot uses Pololu 37D motors, Cytron MDD10A,
  a 4S2P LiFePO4 battery pack, and a tracked chassis.
- `Conflicting`: available sources disagree about the exact BMS model and the
  live pinout for the second encoder.
- `Unknown`: the exact encoder supply voltage has not been bench-confirmed.

## What this file is the source of truth for
- Overall identity and current project scope.
- Which subsystems are active today.
- Which unknowns still block deeper engineering work.

## Project snapshot
The robot is a tracked crawler platform with the Pico as the real-time controller. The Pico owns motors, encoder feedback, drive behavior, command admission, stale-input stop behavior, and safety authority. The legacy Pico application implements the control API. The connected clean-start C++ skeleton currently exposes USB diagnostics only; its future UART/control integration moves wireless endpoints to the ESP32 gateway. The Android app is an operator client, not an autonomy layer.

The ESP32 firmware code now lives in the broader `robot-esp32-platform` repo. That repo identity is intentionally wider than the original telemetry bridge because ESP32 is the target owner for Wi-Fi/WebSocket gateway duties, controller transport, diagnostics, and best-effort logs/stats while preserving Pico control authority.

The project is not purely software. Future work depends on consistent documentation of the mechanical stack, battery system, charger and BMS constraints, wiring, firmware behavior, and the distinction between intended design and current implementation.

The canonical component-by-component current and target behavior is maintained
in [`system-architecture.md`](system-architecture.md). Capability sequencing and
exploratory direction are maintained separately in
[`capability-roadmap.md`](capability-roadmap.md).

## Current primary stack
- Chassis: suspension crawler platform, double-layer aluminum structure.
- Motor stack: 2x Pololu 37D 30:1 metal gearmotors with integrated encoders.
- Motor driver: Cytron MDD10A.
- Main controller: Raspberry Pi Pico 2 W.
- Telemetry bridge: ESP32-DevKitC-class board.
- Operator app: Android Compose app.
- Power: 4S2P LiFePO4 pack with DALY-family BMS.

## Sources
- Manual/source file: [robot-project-components-updated.pdf](../assets/reference/robot-project-components-updated.pdf)
- Manual/source file: [robot-project-complete-component-list.txt](../assets/reference/robot-project-complete-component-list.txt)

## Related Docs

- System architecture: `system-architecture.md`
- Capability roadmap: `capability-roadmap.md`
- Known issues: `../verification/known-issues-and-open-questions.md`

## Observed snapshot evidence

See [EV-2026-005](../verification/evidence/EV-2026-005/result.md) for connected
Pico runtime identity and [EV-2026-006](../verification/evidence/EV-2026-006/result.md)
for ESP32 gateway qualification and its limits.
