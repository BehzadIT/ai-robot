---
id: US-013
title: Android Control Through ESP32 With Motor Output Disabled
status: draft
priority: high
risk_class: safety-control
review_policy_version: 2
review_profile: safety
owner: android-esp32-pico-plus-parent
created: '2026-11-30'
updated: '2026-12-01'
dependencies:
- id: US-010
  kind: blocks
- id: US-008
  kind: informs
- id: US-003
  kind: informs
references:
- docs/operations/esp32-gateway-pico-control-clean-start-plan.md
- docs/overview/system-architecture.md
- docs/interfaces/command-protocol.md
- docs/control-and-apps/operator-control-model.md
- docs/operations/esp32-pico-architecture-reassessment.md
diagrams:
- path: diagrams/task-graph.mmd
  kind: task-graph
---
# US-013: Android Control Through ESP32 With Motor Output Disabled

## User Story

As an operator, I want Android drive, stop and recover intent to reach Pico through ESP32 so the new gateway path can be qualified before motors are enabled.

## Current And Target Behavior

Android implements the legacy direct-to-Pico WebSocket protocol; the observed clean Pico does not host that endpoint. The target moves the wireless endpoint to ESP32 and proves end-to-end admission with actuator output disabled, before US-012.

## Boundaries And Non-Goals

Android owns UI, app state and client lifecycle. ESP32 owns `/ws/control`, bounded translation/forwarding and session transport. Pico owns source admission, freshness, stop/recover and final permission. Preserve operator-intent semantics; exclude motor enable, drivetrain qualification and structured diagnostics (US-014).

## Acceptance Criteria

- **AC-001:** Android connects to the ESP32 control route and drive/stop/recover reaches the clean Pico admission boundary as bounded intent.
- **AC-002:** Preserve throttle/turn and command response semantics; transport acknowledgement cannot be presented as Pico acceptance unless it represents actual admission.
- **AC-003:** Disconnect/reconnect, stale input and competing sources follow US-010 policy, without automatic drive resumption or telemetry viewers gaining authority.
- **AC-004:** With output disabled, actual Android–ESP32–Pico observations show admitted/rejected/neutral states and stop/recover outcomes.
- **AC-005:** Concurrent log traffic and slow viewers do not delay intent freshness; client/gateway failure leaves stopping under Pico authority.

## Unknowns And Decisions

Refine endpoint configuration, response routing and client/session identity against the command protocol and US-010 policy. This story owns the production WebSocket control route; US-010 uses bounded test input. Motor-output-disabled integration is deliberately earlier than motor bring-up.

## Verification And Evidence

Android and ESP32 host checks plus actual motor-disabled three-platform integration, reconnect, source contention and log-load observations. Safety planning defines applicable exact-device authorization and stop conditions.

## Planning Status

An initial [implementation plan](implementation-plan.md) now records architecture,
pattern analysis, tasks, tests, evidence, diagrams and gates, informed by the
[2026-12-01 architecture reassessment](../../../operations/esp32-pico-architecture-reassessment.md).
The owner requested planning without a separate refinement pass. This definition
remains Draft; unresolved acceptance/contract decisions and the profile-specific
Ready checks are not silently waived. No firmware implementation or physical
approval is implied.
