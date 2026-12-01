---
id: US-011
title: Clean Pico Encoder Feedback
status: draft
priority: high
risk_class: safety-control
review_policy_version: 2
review_profile: safety
owner: pico-plus-parent
created: '2026-11-30'
updated: '2026-12-01'
dependencies:
- id: US-003
  kind: informs
- id: US-010
  kind: informs
references:
- docs/operations/esp32-gateway-pico-control-clean-start-plan.md
- docs/overview/system-architecture.md
- docs/interfaces/hardware-interfaces.md
- docs/verification/known-issues-and-open-questions.md
- docs/operations/esp32-pico-architecture-reassessment.md
diagrams:
- path: diagrams/task-graph.mmd
  kind: task-graph
---
# US-011: Clean Pico Encoder Feedback

## User Story

As a control developer, I want trustworthy encoder feedback in the clean Pico runtime so drivetrain control can be qualified before motor outputs are enabled.

## Current And Target Behavior

Encoder code exists in older Pico applications, but the observed clean runtime has no encoder acquisition. The target acquires and exposes encoder counts/direction and derived feedback through the clean control boundary with motor output disabled.

## Boundaries And Non-Goals

Pico owns timing-sensitive acquisition and encoder truth. Preserve bounded service/control separation and USB diagnostics. Exclude PID tuning, motor writes, powered drivetrain tests and gateway command routing.

## Acceptance Criteria

- **AC-001:** Both encoders have an explicit applicable wiring/electrical basis before dependent powered measurement or connection work.
- **AC-002:** The clean runtime exposes encoder counts, direction and derived feedback with documented units and sampling assumptions.
- **AC-003:** Controlled safe shaft/track movement produces consistent channel identity, direction and count observations; stationary/no-input behavior is characterized.
- **AC-004:** Encoder acquisition and observability preserve control timing and motor output remains disabled.

## Unknowns And Decisions

Known encoder pinout conflicts and unconfirmed supply voltage activate only for dependent acquisition/bench tasks. Refine the smallest observation or measurement needed; do not assume legacy wiring matches the robot. Verify scale/polarity before closed-loop use. Safe manual movement setup must be defined before bench work.

## Verification And Evidence

Host decoder/scaling checks where applicable, firmware build, and motor-disabled physical encoder observations. Retain as-built facts in new evidence and reconcile affected wiring/component docs.

## Planning Status

An initial [implementation plan](implementation-plan.md) now records architecture,
pattern analysis, tasks, tests, evidence, diagrams and gates, informed by the
[2026-12-01 architecture reassessment](../../../operations/esp32-pico-architecture-reassessment.md).
The owner requested planning without a separate refinement pass. This definition
remains Draft; unresolved acceptance/contract decisions and the profile-specific
Ready checks are not silently waived. No firmware implementation or physical
approval is implied.
