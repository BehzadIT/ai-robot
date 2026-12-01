---
id: US-012
title: Safe Clean Pico Drivetrain Control
status: draft
priority: high
risk_class: safety-control
review_policy_version: 2
review_profile: safety
owner: pico-plus-parent
created: '2026-11-30'
updated: '2026-12-01'
dependencies:
- id: US-010
  kind: blocks
- id: US-011
  kind: blocks
- id: US-013
  kind: blocks
- id: US-003
  kind: informs
references:
- docs/operations/esp32-gateway-pico-control-clean-start-plan.md
- docs/overview/system-architecture.md
- docs/operations/human-agent-working-contract.md
- docs/interfaces/command-protocol.md
- docs/verification/known-issues-and-open-questions.md
- docs/operations/esp32-pico-architecture-reassessment.md
diagrams:
- path: diagrams/task-graph.mmd
  kind: task-graph
---
# US-012: Safe Clean Pico Drivetrain Control

## User Story

As a robot operator, I want the clean Pico controller to drive and stop the drivetrain predictably so fresh admitted intent can produce safely qualified motion.

## Current And Target Behavior

The clean application has no motor output, encoder control or watchdog-controlled motion. Admission, encoder feedback and motor-disabled Android integration are separate prerequisite outcomes. The target integrates reusable drivetrain, PID, watchdog and motor-driver logic through Pico control authority.

## Boundaries And Non-Goals

Only Pico writes motor outputs and decides permission. Keep transport outside drivetrain logic and retain no-network startup. Include safe motor bring-up and stop/failure qualification; exclude autonomous behavior, unrestricted ground driving and unrelated electrical redesign.

## Acceptance Criteria

- **AC-001:** Drivetrain mixing, encoder feedback, PID and staged watchdog behavior are integrated through the fixed-period Pico control boundary with defined timing and limits.
- **AC-002:** Neutral, explicit stop, stale input, disconnect and recover behavior are observable before motor enable; output starts and resets in the qualified safe state.
- **AC-003:** On an explicitly approved lifted or otherwise secured bench setup, fresh admitted intent produces bounded expected track output with verified identity/direction and feedback.
- **AC-004:** Actual bench observations qualify stop, stale-input, source-loss, recovery and watchdog failure behavior before any live driving claim.
- **AC-005:** Only Pico controls actuators; logging/backpressure and gateway/client reconnects cannot bypass admission or stopping.

## Unknowns And Decisions

Refine reused control patterns, output limits, PID bring-up order, watchdog stages and measurable stop criteria. Activate only dependent power, driver, wiring and mechanical facts. Firmware affecting control and first motor enable require applicable owner authorization and verified setup; story creation grants neither.

## Verification And Evidence

Host control/fault checks, exact firmware identity, motor-disabled checks, then approved append-only bench/motion evidence. Builds and simulated output are not proof of physical stopping.

## Planning Status

An initial [implementation plan](implementation-plan.md) now records architecture,
pattern analysis, tasks, tests, evidence, diagrams and gates, informed by the
[2026-12-01 architecture reassessment](../../../operations/esp32-pico-architecture-reassessment.md).
The owner requested planning without a separate refinement pass. This definition
remains Draft; unresolved acceptance/contract decisions and the profile-specific
Ready checks are not silently waived. No firmware implementation or physical
approval is implied.
