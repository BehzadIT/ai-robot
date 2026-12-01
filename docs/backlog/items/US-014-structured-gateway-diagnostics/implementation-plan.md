---
story_id: US-014
plan_version: 1
updated: '2026-12-01'
tasks:
- id: T001
  title: Characterize the exact clean-start baseline
  status: planned
  depends_on: []
  parallel_safe: false
  repositories: &id001
  - esp32
  - android
  - parent
  subsystems: &id002
  - structured-status
  - gateway-health
  - diagnostics-presentation
  acceptance:
  - AC-001
  - AC-005
  test_mode: characterization
  evidence_levels:
  - static
  - host
  test_support: []
  baseline:
    behavior: Record parent/child Git identities, applicable current tests/configuration, clean versus
      migrated capabilities and EV-2026-005/006 limitations. Do not flash or infer deployed features from
      legacy code.
    command: python3 -m unittest discover -s robot-esp32-platform/tests -p test_websocket_lifecycle.py
- id: T002
  title: Freeze the story interface and acceptance contract
  status: planned
  depends_on:
  - T001
  parallel_safe: false
  repositories: *id001
  subsystems: *id002
  acceptance:
  - AC-001
  - AC-002
  - AC-003
  - AC-004
  - AC-005
  test_mode: static-only
  evidence_levels:
  - static
  test_support: []
  static_check:
    method: 'Publish a versioned bounded snapshot at a capped cadence (initial target 2 Hz): gateway uptime/boot
      identity, per-route client counts, UART receive/error/drop counters, and Pico status presence/age.
      Pico-owned admission/source/encoder fields are optional/unavailable until implemented; never invent
      neutral/safe state from silence. Mark stale using local receive age. Keep logs line-oriented and
      compatible; no stats history grows with connection lifetime. Unknown additive fields are ignored
      by clients; incompatible units/semantics require a new version. `/healthz` reports gateway readiness,
      not robot safety.'
    command: python3 tools/docs/validate_backlog.py
- id: T003
  title: Implement isolated behavior with regression tests
  status: planned
  depends_on:
  - T002
  parallel_safe: false
  repositories: *id001
  subsystems: *id002
  acceptance:
  - AC-001
  - AC-002
  - AC-003
  - AC-005
  test_mode: tdd
  evidence_levels:
  - static
  - host
  test_support:
  - kind: fixture
    seam: Versioned status snapshots and fake receive clock/session writer
    purpose: Cover missing/stale sources, bounds, new fields, reconnect, slow clients and maximum formatting
      length.
    limitation: Does not demonstrate actual Android presentation, live UART data or control latency.
  red:
    test: Formatter/client tests fail for unavailable/stale Pico data, boot identity change, counter bounds,
      future unknown fields, maximum snapshot size, reconnect showing old state as current and stats viewers
      creating a control session.
    expected_failure: The existing clean-start implementation lacks these behaviors or their focused regression
      assertions; add named failing cases before production changes.
    command: python3 -m unittest discover -s robot-esp32-platform/tests -p test_gateway_stats.py
  green:
    implementation: Implement immutable snapshot copy, fixed maximum serialized length and a capped sender
      fed by a one-slot latest snapshot. Reuse per-route bounded send admission/drop cleanup from US-008;
      clients display origin and age/unavailability. Build a minimal useful Android diagnostic view and
      document a Linux WebSocket subscriber. No dependency from stop/admission to UI or stats delivery.
    command: python3 -m unittest discover -s robot-esp32-platform/tests -p test_gateway_stats.py
  refactor_boundary: Preserve Pico admission/motor/safety ownership, no-network clean startup, existing
    compatibility contracts and bounded transfer; do not broaden to unrelated platform cleanup.
- id: T004
  title: Integrate platform adapters and failure paths
  status: planned
  depends_on:
  - T003
  parallel_safe: false
  repositories: *id001
  subsystems: *id002
  acceptance:
  - AC-002
  - AC-003
  - AC-004
  - AC-005
  test_mode: tdd
  evidence_levels:
  - static
  - host
  test_support:
  - kind: fixture
    seam: Versioned status snapshots and fake receive clock/session writer
    purpose: Cover missing/stale sources, bounds, new fields, reconnect, slow clients and maximum formatting
      length.
    limitation: Does not demonstrate actual Android presentation, live UART data or control latency.
  red:
    test: Integrate log/stat adapters and Android snapshot presentation with fake sessions and clocks.
      Test reconnect, nonreading viewers, unavailable status and capped send work. Build changed platforms.
      Actual Android/Linux viewing and transport/tick observations belong to T005.
    expected_failure: The existing clean-start implementation lacks these behaviors or their focused regression
      assertions; add named failing cases before production changes.
    command: python3 -m unittest discover -s robot-esp32-platform/tests -p test_gateway_stats.py
  green:
    implementation: Integrate log/stat adapters and Android snapshot presentation with fake sessions and
      clocks. Test reconnect, nonreading viewers, unavailable status and capped send work. Build changed
      platforms. Actual Android/Linux viewing and transport/tick observations belong to T005.
    command: python3 -m unittest discover -s robot-esp32-platform/tests -p test_gateway_stats.py
  refactor_boundary: Preserve Pico admission/motor/safety ownership, no-network clean startup, existing
    compatibility contracts and bounded transfer; do not broaden to unrelated platform cleanup.
- id: T005
  title: Qualify the bounded device or bench scenarios
  status: planned
  depends_on:
  - T004
  parallel_safe: false
  repositories: *id001
  subsystems: *id002
  acceptance:
  - AC-001
  - AC-002
  - AC-003
  - AC-004
  - AC-005
  test_mode: physical-procedure
  evidence_levels:
  - device
  - bench
  test_support: []
  physical:
    approval_gate: Revalidate exact device/image and existing scoped authorization; obtain explicit applicable
      control/energized/motion approval at the action boundary. Planning is not deployment authority.
    safe_setup: Ordinary gateway/app deployment with an identified Pico heartbeat/status source and motor
      supply isolated. No actuator firmware change, new wiring or motion is required by this story; any
      such action is outside scope.
    stop_conditions:
    - Unexpected motion or nonneutral motor output
    - Identity, wiring, level or setup mismatch
    - Lost disconnect/stop path, unsafe current/temperature or unexplained reset
    - Acceptance budget exceeded or observations inconclusive
    expected_result: Actual Android and Linux consumers view structured stats while logs are active; remove
      Pico status input, verify unavailable/stale labels, reconnect a viewer and verify current boot/age/counters.
      Flood/drop diagnostics and confirm the US-009 heartbeat/tick observations remain within that contract.
    evidence_destination: New append-only docs/verification/evidence/EV-YYYY-NNN bundle; failed/inconclusive
      observations remain labeled.
- id: T006
  title: Reconcile evidence, documentation and review gates
  status: planned
  depends_on:
  - T005
  parallel_safe: false
  repositories: *id001
  subsystems: *id002
  acceptance:
  - AC-001
  - AC-002
  - AC-003
  - AC-004
  - AC-005
  test_mode: static-only
  evidence_levels:
  - static
  test_support: []
  static_check:
    method: Check AC-to-task/evidence coverage, exact repository identities, owning/shared docs and required
      reviews. Keep Draft until contract/definition gaps and the applicable Ready checks are resolved.
    command: python3 tools/docs/validate_backlog.py
---
# US-014 Implementation Plan

## Planning Outcome And Readiness

Initial planning run on 2026-12-01, without a separate `refine-story` pass as
requested. Status remains **Draft**. This file is an implementation plan, not a
claim that definition refinement or independent Ready gates have passed.
T002 is an explicit contract gate; no implementation may silently decide a
remaining ownership, acceptance or safety question. Routine implementation
choices within the fixed boundaries remain agent-owned.

Use the explicit minimum field set and 2 Hz default above; adjust only after size/traffic budget checks. No owner decision is currently required. Control status may remain unavailable without blocking this story; live control-load evidence is conditional on US-013 and must be labeled accurately.

## Architecture And Boundaries

Publish a versioned bounded snapshot at a capped cadence (initial target 2 Hz): gateway uptime/boot identity, per-route client counts, UART receive/error/drop counters, and Pico status presence/age. Pico-owned admission/source/encoder fields are optional/unavailable until implemented; never invent neutral/safe state from silence. Mark stale using local receive age. Keep logs line-oriented and compatible; no stats history grows with connection lifetime. Unknown additive fields are ignored by clients; incompatible units/semantics require a new version. `/healthz` reports gateway readiness, not robot safety.

Use the shared [architecture reassessment](../../../operations/esp32-pico-architecture-reassessment.md)
as the research/target baseline. Android owns operator intent and client state;
ESP32 owns gateway/controller transport and diagnostics; Pico owns admission,
freshness, encoder truth and all actuator/safety decisions. Neither telemetry
nor a successful socket write grants motor permission.

## Pattern Analysis

Extend bridge_status counters and WebSocket routing; reuse the single-server session lifecycle. Adapt Android transport/presentation to consume immutable stats without subscribing control policy to telemetry availability. Treat state as latest snapshot, not an event replay or parsed log.

The linked research records primary-source URLs and located code precedents.
Inspect installed SDK/kernel APIs before implementing; upstream examples do not
prove runtime behavior on this image. Reuse behavior through narrow ports and
fixed-size DTOs, rather than importing a whole legacy runtime with its startup,
logger or transport dependencies.

## Change Map And Interfaces

ESP32: diagnostics snapshot formatter and `/ws/stats` adapter separated from logs and control callbacks. Android: diagnostics capability in a feature-local presentation plus core protocol/transport DTOs. Parent: telemetry schema and Linux consumption example. Pico status production remains the US-009/010 seam.

Production source stays in its owning child repository. Parent docs own the
shared wire/behavior contract, byte fixtures, evidence and integrated snapshot.
Commit changed children first; update parent pointers only for an intentionally
qualified integrated state. Preserve unrelated work. No implementation is made
by this planning change.

## Diagram Index

## Task Graph

![Task dependencies](diagrams/task-graph.svg)

[Canonical Mermaid](diagrams/task-graph.mmd) declares ELK explicitly. T001–T006
form a serial DAG. Story-level blocks/informs dependencies remain in the
[definition](README.md); informational dependencies do not prevent safe work.
No task authorizes a second simultaneous writer in the same repository.
Cross-story host work may proceed only with disjoint ownership and the
repository containment contract; shared contract changes are serialized.

## Test Strategy And Doubles

- **Characterization:** T001 runs `python3 -m unittest discover -s robot-esp32-platform/tests -p test_websocket_lifecycle.py` from the parent workspace and
  records current behavior before changes. This command is a future task command,
  not a claim that firmware tests were run during planning.
- **Red/green/refactor:** T003/T004 add named behavior/failure cases described
  below, observe failure, implement the smallest behavior, then preserve the
  stated boundary while refactoring. New test-file commands are planned harnesses;
  a zero-test discovery run is not passing evidence.
- **Doubles:** Versioned status snapshots and fake receive clock/session writer. Cover missing/stale sources, bounds, new fields, reconnect, slow clients and maximum formatting length. Does not demonstrate actual Android presentation, live UART data or control latency.
- **Platform builds:** run `python3 tools/robot.py verify <target>` from the parent
  for the changed targets: `esp32`, `pico-host`, `pico-firmware`, and/or `android`
  according to the task repository list. The Pico firmware build must select
  `robot_pico_control_no_wifi`; a migrated firmware build does not substitute.
- **Evidence ladder:** host tests cover logic; T005 supplies device/integration observations, with motor output disabled where Pico is involved.
  Record actual latency, receive age, drop/error counts, image hashes and pass/
  fail/inconclusive outcomes. No test double establishes physical safety.
- **Regression:** preserve US-006 readiness/reconnect behavior, the existing
  snapshot bytes and repeated-state heartbeat, and independent Pico stale-stop.

## Detailed Tasks

### T001 — Characterize the exact baseline

Record current code/config/test and parent/child identities with bounded output.
Use EV-2026-005/006 as historical observations, then identify the actual target
before any device-dependent claim. Distinguish legacy MicroPython, migrated C++
and clean C++ applications. Preserve the existing no-CYW43 startup and review the
primary-source compatibility notes. Output: a concise baseline in `materials/`
with exact commands and limitations; disposable captures/builds use parent `temp/`.

### T002 — Freeze the contract before implementation

Publish a versioned bounded snapshot at a capped cadence (initial target 2 Hz): gateway uptime/boot identity, per-route client counts, UART receive/error/drop counters, and Pico status presence/age. Pico-owned admission/source/encoder fields are optional/unavailable until implemented; never invent neutral/safe state from silence. Mark stale using local receive age. Keep logs line-oriented and compatible; no stats history grows with connection lifetime. Unknown additive fields are ignored by clients; incompatible units/semantics require a new version. `/healthz` reports gateway readiness, not robot safety.

Use the explicit minimum field set and 2 Hz default above; adjust only after size/traffic budget checks. No owner decision is currently required. Control status may remain unavailable without blocking this story; live control-load evidence is conditional on US-013 and must be labeled accurately.

Output: updated owning shared/platform interface docs, named finite limits and
acceptance checks, plus any selected compatibility fixtures. This is planning
contract work, not permission to wire, flash or enable output. If a consequential
choice remains, record it and stop only dependent tasks rather than guessing.

### T003 — Red/green/refactor isolated behavior

**Red:** Formatter/client tests fail for unavailable/stale Pico data, boot identity change, counter bounds, future unknown fields, maximum snapshot size, reconnect showing old state as current and stats viewers creating a control session.

**Green:** Implement immutable snapshot copy, fixed maximum serialized length and a capped sender fed by a one-slot latest snapshot. Reuse per-route bounded send admission/drop cleanup from US-008; clients display origin and age/unavailability. Build a minimal useful Android diagnostic view and document a Linux WebSocket subscriber. No dependency from stop/admission to UI or stats delivery.

**Command:** `python3 -m unittest discover -s robot-esp32-platform/tests -p test_gateway_stats.py` (parent workspace; add the planned focused harness where
needed and assert cases actually execute). If a target is changed, run its owning
build in addition to the focused tests. Refactor only within the contract and
retain negative-path coverage.

### T004 — Integrate adapters and failure paths

Integrate log/stat adapters and Android snapshot presentation with fake sessions and clocks. Test reconnect, nonreading viewers, unavailable status and capped send work. Build changed platforms. Actual Android/Linux viewing and transport/tick observations belong to T005.

Run named failing integration/fault tests before joining modules; preserve typed
ports so no UI or logging concern enters control logic. Output: integrated source,
passing host tests/builds and explicit residual device limitations. Adapters or
registered scenarios that are still placeholders must be implemented or replaced
by retained direct probes; a placeholder is not passing evidence.

### T005 — Device/bench qualification

**Goal:** Actual Android and Linux consumers view structured stats while logs are active; remove Pico status input, verify unavailable/stale labels, reconnect a viewer and verify current boot/age/counters. Flood/drop diagnostics and confirm the US-009 heartbeat/tick observations remain within that contract.

**Why:** qualify real scheduling, peripherals and failure behavior that doubles
cannot establish.

**Tools and protective equipment:** identified boards/host tools and suitable
measurement capability for the actual observation; use applicable component/tool
registry entries. Resolve instrument, PPE or workholding unknowns only when the
procedure needs them; do not assume unavailable tools or calibration.

**Safe setup:** Ordinary gateway/app deployment with an identified Pico heartbeat/status source and motor supply isolated. No actuator firmware change, new wiring or motion is required by this story; any such action is outside scope.

**Procedure:** identify running application and exact image; revalidate setup and
authority; execute finite normal and fault cases separately; capture concurrent
observable state and timestamps; return to neutral between cases. Freeze exact
case count, stimulus duration and measurable acceptance limits in T002 before
execution. Stop at a failed precondition; continue independent host tasks.

**Expected result and tolerance:** Actual Android and Linux consumers view structured stats while logs are active; remove Pico status input, verify unavailable/stale labels, reconnect a viewer and verify current boot/age/counters. Flood/drop diagnostics and confirm the US-009 heartbeat/tick observations remain within that contract. Compare measured behavior with
T002's recorded budgets/limits. Unknown tolerances are not a pass and are not
invented during a hazardous operation.

**Failure indications:** stale/misrouted results, missed timing bounds, unexpected
reset, output, direction or feedback, unbounded backlog and unavailable evidence.

**Stop conditions:** unexpected motion/nonneutral output; mismatched identity,
wiring or logic levels; lost stop/disconnect path; abnormal current/heat; failed
budget or inconclusive observation. Isolate power using the established procedure
before investigating any physical fault.

**How the result changes the decision:** passing evidence permits only this
story's claimed outcome. Failure/inconclusive evidence leaves the dependent task
open; it does not permit escalation to motor output or broader motion.

**Evidence to retain:** new append-only EV bundle with identities, setup,
authorization source, images/hashes, commands, timestamps, observations and
limitations. Retain failed attempts. Do not rewrite old evidence to a new state.

### T006 — Reconcile and close the appropriate gates

Update platform and shared docs to the actual verified result, link AC evidence
and retain unresolved facts without claiming completion. Run applicable platform
checks and parent backlog/link/diagram validation. Apply `readiness-delivery`
review gates from the workflow: the relevant independent readiness review and
safety challenge precede Ready where required; delivery review follows actual
implementation/evidence. Readiness is evaluated before starting implementation,
not postponed until T006; this final task checks that the records and delivered
behavior still agree. A review recommendation never supplies physical approval.

No story becomes Done without its required evidence. Preserve platform ownership
and commit boundaries; record an integrated parent snapshot only when applicable.

## Physical Gates And Progressive Unknowns

T001–T004 host work needs no physical approval. T005 is conditional on the
scenario-specific identity/setup/authorization checks above. Existing task
authority may be reused only for unchanged supported scope; control firmware,
energized wiring and motor enable follow the human-agent contract. New wiring
requires a first-power gate; motion requires a verified independent stop path.
No broad inventory-clearance phase is created. If an implementation operation changes control/safety or introduces hazardous work, escalate its treatment before that operation.

## Traceability

| Acceptance criterion | Planned tasks | Required evidence |
| --- | --- | --- |
| AC-001 | T001, T002, T003, T005, T006 | T002 contract, focused host results and applicable T005 observations; T006 disposition. |
| AC-002 | T002, T003, T004, T005, T006 | T002 contract, focused host results and applicable T005 observations; T006 disposition. |
| AC-003 | T002, T003, T004, T005, T006 | T002 contract, focused host results and applicable T005 observations; T006 disposition. |
| AC-004 | T002, T004, T005, T006 | T002 contract, focused host results and applicable T005 observations; T006 disposition. |
| AC-005 | T001, T002, T003, T004, T005, T006 | T002 contract, focused host results and applicable T005 observations; T006 disposition. |

## Plan Change Log

v1 is the initial researched task plan. All tasks remain planned. No firmware,
bench or motion result is claimed by this document. Material later scope changes
increment plan_version; ordinary current guidance is updated directly in Git.
