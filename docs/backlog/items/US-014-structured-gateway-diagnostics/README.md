---
id: US-014
title: Structured Gateway Diagnostics
status: draft
priority: medium
risk_class: normal
review_policy_version: 2
review_profile: readiness-delivery
owner: esp32-android-plus-parent
created: '2026-11-30'
updated: '2026-12-01'
dependencies:
- id: US-009
  kind: blocks
- id: US-010
  kind: informs
- id: US-013
  kind: informs
references:
- docs/operations/esp32-gateway-pico-control-clean-start-plan.md
- docs/overview/system-architecture.md
- docs/interfaces/telemetry-protocol.md
- docs/operations/esp32-pico-architecture-reassessment.md
diagrams:
- path: diagrams/task-graph.mmd
  kind: task-graph
review_profile_rationale: Cross-platform transport/interface behavior needs independent
  readiness and delivery review when planned and executed.
---
# US-014: Structured Gateway Diagnostics

## User Story

As a bench operator, I want structured gateway and Pico diagnostics alongside logs so I can distinguish connectivity problems from control-state problems without affecting control.

## Current And Target Behavior

Gateway health/readiness exists and richer stats are planned. The target adds best-effort `/ws/stats` for Android and Linux consumers, using Pico-reported state only where available and clearly distinguishing unavailable data.

## Boundaries And Non-Goals

ESP32 owns bridge health/delivery; Pico owns control truth; clients own presentation. Preserve `/healthz` and compatible logs. Include a focused Android stats presentation and a documented Linux consumption path. Exclude new command authority, motor enable and extended platform stability qualification.

## Acceptance Criteria

- **AC-001:** Document and expose bounded structured stats on `/ws/stats`, distinguishing gateway health from Pico-reported state and unavailable/stale data.
- **AC-002:** Android displays the selected diagnostics and Linux clients can consume the documented stream while log clients remain active.
- **AC-003:** Stats clients reconnect and resume current observations without acquiring control ownership or restoring drive intent.
- **AC-004:** Log/stat backpressure is bounded and droppable; load observations show transport heartbeat remains responsive, with command freshness checks when the command path is available.
- **AC-005:** `/healthz` remains available and diagnostics do not fabricate safety acknowledgements or control state.

## Unknowns And Decisions

Refine the minimum useful stats fields, cadence, freshness labeling and Android presentation. US-010/US-013 inform real control-state reporting; this story may proceed using transport health and explicitly unavailable control fields without blocking on motor bring-up. Do not silently include broad outage/reset testing.

## Verification And Evidence

Host formatting/client checks plus actual concurrent log/stats, reconnect and transport-load observations. Use clearly labeled doubles for unavailable control paths, not evidence of live command qualification.

## Planning Status

An initial [implementation plan](implementation-plan.md) now records architecture,
pattern analysis, tasks, tests, evidence, diagrams and gates, informed by the
[2026-12-01 architecture reassessment](../../../operations/esp32-pico-architecture-reassessment.md).
The owner requested planning without a separate refinement pass. This definition
remains Draft; unresolved acceptance/contract decisions and the profile-specific
Ready checks are not silently waived. No firmware implementation or physical
approval is implied.
