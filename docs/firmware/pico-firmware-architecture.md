# Pico Firmware Architecture

## Purpose
Describe the Pico firmware's role in the overall robot system.

Detailed Pico module layout and runtime implementation notes live in
`../../robot-pico-platform/docs/firmware-architecture.md`.

## System Role
- Pico is the robot's real-time control authority.
- Pico owns motor control, encoder interpretation, safety stop behavior,
  drivetrain timing, and command freshness handling.
- The legacy Pico application implements the Android command server. The
  connected board observed on 2026-11-30 runs the clean C++ USB-heartbeat
  skeleton; it has no UART transport, command server or drivetrain output yet.
- Legacy Pico logging can feed the ESP32 bridge; integration into the connected
  clean-start target remains future work. See
  [EV-2026-005](../verification/evidence/EV-2026-005/result.md).

## Boundary With Other Subsystems
- Android sends operator intent and owns app transport lifecycle.
- ESP32 bridges telemetry and must not own drivetrain safety or motor output.
- Parent protocol docs define shared command and telemetry semantics.

## Related Docs
- Parent architecture: `../overview/system-architecture.md`
- Parent command protocol: `../interfaces/command-protocol.md`
- Parent telemetry protocol: `../interfaces/telemetry-protocol.md`
- Pico implementation: `../../robot-pico-platform/docs/firmware-architecture.md`
