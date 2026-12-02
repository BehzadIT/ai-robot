---
id: US-008
title: ESP32 Gateway Log Access
status: done
completed: '2026-12-02'
evidence:
- EV-2026-008
priority: high
risk_class: normal
review_policy_version: 2
review_profile: delivery
owner: esp32-plus-parent
created: '2026-11-30'
updated: '2026-12-02'
dependencies:
- id: US-006
  kind: blocks
references:
- docs/operations/esp32-gateway-pico-control-clean-start-plan.md
- docs/overview/system-architecture.md
- docs/interfaces/telemetry-protocol.md
- docs/backlog/items/US-006-migrate-esp32-platform-to-esp-idf-6-1-1/README.md
- docs/operations/esp32-pico-architecture-reassessment.md
diagrams:
- path: diagrams/task-graph.mmd
  kind: task-graph
---
# US-008: ESP32 Gateway Log Access

## User Story

As a bench operator, I want concurrent log connections through the ESP32 gateway so I can observe the robot without disrupting other clients.

## Current And Target Behavior

**Current:** US-006 qualified IDF 6.1.1 WebSocket readiness, registration, reconnect and capacity on the existing gateway. The clean Pico runtime currently emits USB heartbeats only.

**Target:** Replace `/ws` with `/ws/logs`, with the same readiness and live best-effort stream, four-client capacity, and bounded send work. This is not another SDK migration.

## Boundaries And Non-Goals

ESP32 owns connection lifecycle and best-effort log delivery. Preserve `/healthz`, one HTTP/WebSocket server and the IDF 6 pre/post-handshake fix. Exclude command forwarding, structured stats and Pico UART implementation; US-009 supplies real Pico-originated traffic.

## Acceptance Criteria

- **AC-001:** multiple `/ws/logs` clients on one server emit the existing readiness text then JSON before live text frames. Both deliver identical labeled test lines under the normal-load scenario in the plan. Preserve current line sanitization/truncation; do not relabel test traffic as Pico-originated.
- **AC-002:** Two simultaneous clients, both on `/ws/logs`, receive data. Ten disconnect/reconnect cycles for each client preserve the other client. `/healthz` reports the correct total and additive log-client counts within one second of each completed connection/cleanup.
- **AC-003:** Capacity is four registered WebSocket clients total on `/ws/logs`. A fifth receives the existing HTTP 503 rejection before upgrade, without evicting a healthy registered client. Readiness send failure does not register a client. `/healthz` remains available; HTTP 101 alone is not readiness evidence.
- **AC-004:** Application log memory and send work obey the finite limits in the [plan contract](implementation-plan.md#bounded-log-contract). Under its slow-reader/flood scenario, queues remain bounded, drops/errors are observable, the healthy client keeps receiving, and health requests complete within one second. Incomplete frames close only the affected session; stale work cannot target a reused descriptor.

## Decisions, Dependencies And Unknowns

- Owner decision 2026-12-01: `/ws/logs` replaces `/ws`; no compatibility alias. Retain readiness and live best-effort delivery without replay.
- Reuse US-006's four-client baseline as a total for the log route. US-006 is Done, so the sole blocking dependency is satisfied.
- On saturation, drop newly arriving best-effort logs and count them. On failed/partial/nonblocking send, close that session; do not retry an incomplete frame or replay logs after reconnect.
- Use labeled gateway-generated test input through the real broadcast path. The exact test image and disabled-by-default injection configuration are retained with evidence. No additional public test route is introduced. US-009 owns live Pico traffic; its completion is not required here.
- No unresolved owner decision remains. Device identity and isolated bench setup are revalidated at T005. No Pico wiring, encoder, battery or workshop qualification is required for host implementation.
- Extended outage/reset qualification, command/control latency guarantees, structured diagnostics, and Pico UART integration are excluded.

## Verification, Physical Gates And Learning

Host regression checks exercise production route/lifecycle/send seams with SDK/socket fakes, followed by ESP32 build and actual concurrent-client, capacity, reconnect and backpressure observations. Host doubles do not prove Wi-Fi scheduling or live Pico telemetry. Exact loads, pass limits and retained artifacts are in the plan.

Device work is ESP32-only with motor supply isolated, unchanged wiring and exact target/image/setup established before deployment. No Pico flashing, first power after wiring changes, or motor operation is included. Stop on setup mismatch, unexpected output/motion, abnormal heating/current, unexplained reset, or failed/inconclusive bounds. Retain fresh append-only evidence for changed behavior.

Decision-relevant learning: queue capacity bounds memory, not send latency. A synchronous socket operation can stall the server despite an API name containing `async`; the plan distinguishes host logic evidence from actual device timing.

## Implementation And Verification

Implemented and qualified on 2026-12-02. `/ws/logs` is the sole log route;
`/ws` returns 404. Seventeen host tests and ordinary/fixture ESP-IDF 6.1.1
builds pass. Normal delivery passes 300/300 identical ordered lines to both
clients; twenty reconnects preserve the survivor; four clients receive while
a fifth is rejected with HTTP503. The 60-second flood passes with actual pool
saturation, slow-session isolation, health responses within1s, healthy maximum
delivery gap92.73ms, and zero final pool/client counts.

[EV-2026-008](../../../verification/evidence/EV-2026-008/result.md) retains raw
passes, earlier failures, exact image/config/source identities and limitations.
All ACs are covered. Independent delivery review round2 resolves the device
evidence conflict; root dispositions are in [delivery review](reviews/delivery.md).
The owner approved callback wall time as diagnostic rather than an unsupported
10ms pass/fail limit; observed flood maximum11173us is retained unchanged.
The ordinary image has test injection disabled. Pico UART integration, command
latency, motors and extended reliability are outside this qualification.

## Refinement And Planning Result

Definition refinement is complete on 2026-12-01. The [implementation plan](implementation-plan.md) fixes the remaining application limits and qualification scenarios. The `delivery` profile uses a focused root Ready check; its [record](materials/readiness-check.md) recommends proceed. Independent delivery review and device evidence are retained with the delivered result. Ready authorizes neither a device flash nor motion by itself.
