---
id: US-010
title: Pico Command Admission And Source Ownership Without Motor Output
status: draft
priority: high
risk_class: safety-control
review_policy_version: 2
review_profile: safety
owner: pico-esp32-plus-parent
created: '2026-11-30'
updated: '2026-12-01'
dependencies:
- id: US-009
  kind: blocks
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
- path: diagrams/admission-state.mmd
  kind: state
---
# US-010: Pico Command Admission And Source Ownership Without Motor Output

## User Story

As a robot operator, I want Pico to admit fresh intent from one explicitly selected source and enforce stop/recover so disconnected or competing clients cannot cause unintended drive targets.

## Current And Target Behavior

The clean runtime has no command-admission integration. Legacy admission and Xbox mapping are reuse candidates, not deployed clean-runtime behavior. The target exposes admitted targets and neutral/stop/recover state while all actuator output stays disabled.

## Boundaries And Non-Goals

Pico core 1 owns admission, source selection, freshness and safety state; ESP32 carries bounded intent and normalized controller snapshots. Keep transport parsing off core 1. Include Xbox receiver/mapping and source arbitration together. Exclude production Android/WebSocket routing (US-013), encoders and motor output.

## Acceptance Criteria

- **AC-001:** Bounded intent DTOs and normalized Xbox snapshots reach Pico-owned admission and produce observable admitted targets with motor output disabled.
- **AC-002:** Define and verify source ownership, acquisition, takeover and release across Xbox and gateway control clients; additional connections or viewers do not gain shared drive authority.
- **AC-003:** Missing/stale/invalid input and disconnect produce Pico-owned neutral/stop behavior; stop/recover and reconnect behavior cannot restore a previous drive target automatically.
- **AC-004:** Qualify Xbox pairing/reconnect, advancing frame counts during steady input and the existing repeated-state heartbeat contract end to end.
- **AC-005:** A bounded test-intent producer exercises gateway-source admission without requiring Android integration or actuator output.

## Unknowns And Decisions

Owner selected neutral handoff on 2026-12-01: no preemption; release or timeout, neutral, then fresh post-release intent. Preserve existing source-scoped stop access and independent Pico-local stale/fault stop. The initial plan records remaining transition/lease limits and safety gates; no separate refinement pass has been run.

## Verification And Evidence

Host state-machine/source-arbitration checks plus motor-disabled integrated UART/controller observations. Safety planning must define exact-target firmware authorization, safe setup, stop conditions and append-only evidence.

## Planning Status

An initial [implementation plan](implementation-plan.md) now records architecture,
pattern analysis, tasks, tests, evidence, diagrams and gates, informed by the
[2026-12-01 architecture reassessment](../../../operations/esp32-pico-architecture-reassessment.md).
The owner requested planning without a separate refinement pass. This definition
remains Draft; unresolved acceptance/contract decisions and the profile-specific
Ready checks are not silently waived. No firmware implementation or physical
approval is implied.
