---
id: US-009
title: Bounded ESP32–Pico Heartbeat And Status Transport
status: draft
priority: high
risk_class: normal
review_policy_version: 2
review_profile: readiness-delivery
owner: esp32-pico-plus-parent
created: '2026-11-30'
updated: '2026-12-01'
dependencies:
- id: US-008
  kind: blocks
- id: US-003
  kind: informs
references:
- docs/operations/esp32-gateway-pico-control-clean-start-plan.md
- docs/overview/system-architecture.md
- docs/interfaces/hardware-interfaces.md
- docs/interfaces/telemetry-protocol.md
- docs/verification/evidence/EV-2026-005/result.md
- docs/operations/esp32-pico-architecture-reassessment.md
diagrams:
- path: diagrams/task-graph.mmd
  kind: task-graph
- path: diagrams/transport-boundary.mmd
  kind: data-flow
review_profile_rationale: Cross-platform transport/interface behavior needs independent
  readiness and delivery review when planned and executed.
---
# US-009: Bounded ESP32–Pico Heartbeat And Status Transport

## User Story

As a robot developer, I want bounded heartbeat and return telemetry between ESP32 and the clean Pico runtime so I can qualify transport independently of motion.

## Current And Target Behavior

EV-2026-005 identifies the clean Pico as a USB-only RTOS skeleton. Legacy/migrated UART code and ESP32 forwarding exist, but do not establish an integrated clean-runtime path. The target is a bidirectional, observable transport with no operator commands or motor output.

## Boundaries And Non-Goals

ESP32 owns gateway transport; Pico core 0 owns UART parsing and bounded DTO publication, while core 1 consumes neutral/heartbeat state on its tick. Preserve USB diagnostics and no-CYW43 startup. Exclude command admission, controller intent mapping and actuator enable.

## Acceptance Criteria

- **AC-001:** Document a bounded heartbeat/status framing contract, integrity/range validation and freshness metadata, reconciled with existing Xbox snapshot transport.
- **AC-002:** Valid, invalid, missing and stale frames are observable through Pico state/counters; invalid input does not disrupt subsequent reception.
- **AC-003:** Identifiable Pico-originated log/status data reaches two gateway WebSocket clients while USB diagnostics remain available.
- **AC-004:** Log flooding and malformed traffic do not block heartbeat processing or core 1 ticks; parsing stays off core 1 and inter-core handoff is bounded.
- **AC-005:** Motor output and operator-intent forwarding remain disabled.

## Unknowns And Decisions

Refine whether existing UART channels/framing can be reused or extended; do not silently introduce an incompatible protocol. Confirm only the wiring/identity facts required by the selected transport. This story reports transport freshness; Pico admission/safety semantics belong to US-010.

## Verification And Evidence

Host parser/mailbox and fault checks plus actual ESP32–Pico valid/invalid/stale traffic, identifiable return telemetry and backpressure observations. No motion evidence is claimed.

## Planning Status

An initial [implementation plan](implementation-plan.md) now records architecture,
pattern analysis, tasks, tests, evidence, diagrams and gates, informed by the
[2026-12-01 architecture reassessment](../../../operations/esp32-pico-architecture-reassessment.md).
The owner requested planning without a separate refinement pass. This definition
remains Draft; unresolved acceptance/contract decisions and the profile-specific
Ready checks are not silently waived. No firmware implementation or physical
approval is implied.
