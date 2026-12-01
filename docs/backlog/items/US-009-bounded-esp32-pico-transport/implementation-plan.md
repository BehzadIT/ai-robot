---
story_id: US-009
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
  - pico
  - parent
  subsystems: &id002
  - uart-contract
  - bounded-core-handoff
  - logging
  acceptance:
  - AC-001
  - AC-002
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
    command: python3 tools/robot.py verify pico-host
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
  - AC-004
  - AC-005
  test_mode: static-only
  evidence_levels:
  - static
  test_support: []
  static_check:
    method: Retain separate command/controller and log paths at 115200 baud as the planning baseline.
      Preserve snapshot type 0x01 and its 26-byte payload exactly. Reserve typed heartbeat, status and
      completion classes; US-010 owns intent payload definitions. Define explicit little-endian fields,
      maximum payload/frame size, version handling, CRC coverage and parser resynchronization in the shared
      interface before coding. Command link is bidirectional for typed status/results; raw logs remain
      on the separate line link. No control truth is reconstructed from text. A single TX owner serializes
      frames without interleaving bytes; input and output buffers, batch sizes and outstanding writes
      are finite.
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
  - AC-004
  - AC-005
  test_mode: tdd
  evidence_levels:
  - static
  - host
  test_support:
  - kind: fixture
    seam: Shared wire byte fixtures and fake monotonic clock/UART endpoints
    purpose: Make both codecs agree on bytes, parser recovery and receive ages; inject full queues and
      arbitrary chunks.
    limitation: Host fixtures cannot qualify UART signal levels, interrupts or cross-core worst-case timing.
  red:
    test: Golden-vector tests fail for partial/concatenated/corrupt/oversized/unknown frames and recover
      after errors; bounded queues report full; delayed service cannot make core 1 wait; log/USB saturation
      cannot block a zero-wait control event publish. Preserve a same-sequence Xbox snapshot with a new
      transport reception timestamp.
    expected_failure: The existing clean-start implementation lacks these behaviors or their focused regression
      assertions; add named failing cases before production changes.
    command: python3 tools/robot.py verify pico-host
  green:
    implementation: Add fixed-size codec/DTOs and one-owner UART scheduling. Use static FreeRTOS transfer
      objects with zero-wait producers and bounded consumers. Control heartbeat/status is an overwriteable
      snapshot; control log records are a separate droppable ring. The service task formats and writes
      USB/log output in bounded batches. Do not call printf/fflush, transport drivers, heap allocation
      or unbounded locks from core 1. Count malformed/overflow/drop/session/freshness events.
    command: python3 tools/robot.py verify pico-host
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
  - AC-001
  - AC-003
  - AC-004
  - AC-005
  test_mode: tdd
  evidence_levels:
  - static
  - host
  test_support:
  - kind: fixture
    seam: Shared wire byte fixtures and fake monotonic clock/UART endpoints
    purpose: Make both codecs agree on bytes, parser recovery and receive ages; inject full queues and
      arbitrary chunks.
    limitation: Host fixtures cannot qualify UART signal levels, interrupts or cross-core worst-case timing.
  red:
    test: Cross-test the shared golden bytes against both codecs with fake UARTs. Build the exact clean
      no-Wi-Fi task composition without motors/encoders. Simulate full queues, UART error events, clock
      wrap and log/USB backpressure. Budget frame serialization and bounded batches from configured wire
      rates; actual UART/tick observations belong to T005.
    expected_failure: The existing clean-start implementation lacks these behaviors or their focused regression
      assertions; add named failing cases before production changes.
    command: python3 tools/robot.py verify pico-host
  green:
    implementation: Cross-test the shared golden bytes against both codecs with fake UARTs. Build the
      exact clean no-Wi-Fi task composition without motors/encoders. Simulate full queues, UART error
      events, clock wrap and log/USB backpressure. Budget frame serialization and bounded batches from
      configured wire rates; actual UART/tick observations belong to T005.
    command: python3 tools/robot.py verify pico-host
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
    safe_setup: Confirm exact boards, UART pin directions, 3.3 V-compatible logic and common ground with
      motor supply isolated. Existing code pin numbers are precedent only; verify whether the command
      return wire exists before enabling it. Any new wiring needs de-energized work and the applicable
      first-power gate.
    stop_conditions:
    - Unexpected motion or nonneutral motor output
    - Identity, wiring, level or setup mismatch
    - Lost disconnect/stop path, unsafe current/temperature or unexplained reset
    - Acceptance budget exceeded or observations inconclusive
    expected_result: Send valid, CRC-corrupt, truncated and oversized test frames, then a valid frame;
      observe valid/error/stale counters. Show an identifiable Pico-generated line on both log WebSocket
      clients while USB remains available. Stall USB reading and flood logs, recording control tick lateness
      and command-link receive age. Motor output stays absent.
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
# US-009 Implementation Plan

## Planning Outcome And Readiness

Initial planning run on 2026-12-01, without a separate `refine-story` pass as
requested. Status remains **Draft**. This file is an implementation plan, not a
claim that definition refinement or independent Ready gates have passed.
T002 is an explicit contract gate; no implementation may silently decide a
remaining ownership, acceptance or safety question. Routine implementation
choices within the fixed boundaries remain agent-owned.

T002 must freeze the shared maximum frame size, payload layouts, queue depths and traffic budget using 11520 bytes/s per direction and the existing 34-byte snapshot. No physical wiring assumption is promoted to fact. This plan chooses separate links on code/traffic evidence; combining links requires an explicit contract change, not an implementer shortcut.

## Architecture And Boundaries

Retain separate command/controller and log paths at 115200 baud as the planning baseline. Preserve snapshot type 0x01 and its 26-byte payload exactly. Reserve typed heartbeat, status and completion classes; US-010 owns intent payload definitions. Define explicit little-endian fields, maximum payload/frame size, version handling, CRC coverage and parser resynchronization in the shared interface before coding. Command link is bidirectional for typed status/results; raw logs remain on the separate line link. No control truth is reconstructed from text. A single TX owner serializes frames without interleaving bytes; input and output buffers, batch sizes and outstanding writes are finite.

Use the shared [architecture reassessment](../../../operations/esp32-pico-architecture-reassessment.md)
as the research/target baseline. Android owns operator intent and client state;
ESP32 owns gateway/controller transport and diagnostics; Pico owns admission,
freshness, encoder truth and all actuator/safety decisions. Neither telemetry
nor a successful socket write grants motor permission.

## Pattern Analysis

Extend the existing A5/5A version/type/length/CRC16-CCITT envelope and reuse exact Xbox snapshot vectors. Adapt the vector parser into bounded storage. Replace clean-task synchronous logging, spin-until-acquired mailboxes and heap-backed runtime DTOs on the new path. Keep USB diagnostics as a service-owned sink.

The linked research records primary-source URLs and located code precedents.
Inspect installed SDK/kernel APIs before implementing; upstream examples do not
prove runtime behavior on this image. Reuse behavior through narrow ports and
fixed-size DTOs, rather than importing a whole legacy runtime with its startup,
logger or transport dependencies.

## Change Map And Interfaces

ESP32: controller_transport becomes the sole command-UART TX/RX owner, while telemetry_bridge retains the separate log link. Pico: add clean-app service UART, fixed codec and RTOS handoff modules beside main.cpp; link reusable codec primitives without importing migrated network runtime. Parent: shared wire contract and golden byte fixtures in docs/interfaces/fixtures/.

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

![Transport ownership](diagrams/transport-boundary.svg)

[Canonical transport diagram](diagrams/transport-boundary.mmd). Typed results and
status return on the command link; raw log text uses the separate log link.

## Test Strategy And Doubles

- **Characterization:** T001 runs `python3 tools/robot.py verify pico-host` from the parent workspace and
  records current behavior before changes. This command is a future task command,
  not a claim that firmware tests were run during planning.
- **Red/green/refactor:** T003/T004 add named behavior/failure cases described
  below, observe failure, implement the smallest behavior, then preserve the
  stated boundary while refactoring. New test-file commands are planned harnesses;
  a zero-test discovery run is not passing evidence.
- **Doubles:** Shared wire byte fixtures and fake monotonic clock/UART endpoints. Make both codecs agree on bytes, parser recovery and receive ages; inject full queues and arbitrary chunks. Host fixtures cannot qualify UART signal levels, interrupts or cross-core worst-case timing.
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

Retain separate command/controller and log paths at 115200 baud as the planning baseline. Preserve snapshot type 0x01 and its 26-byte payload exactly. Reserve typed heartbeat, status and completion classes; US-010 owns intent payload definitions. Define explicit little-endian fields, maximum payload/frame size, version handling, CRC coverage and parser resynchronization in the shared interface before coding. Command link is bidirectional for typed status/results; raw logs remain on the separate line link. No control truth is reconstructed from text. A single TX owner serializes frames without interleaving bytes; input and output buffers, batch sizes and outstanding writes are finite.

T002 must freeze the shared maximum frame size, payload layouts, queue depths and traffic budget using 11520 bytes/s per direction and the existing 34-byte snapshot. No physical wiring assumption is promoted to fact. This plan chooses separate links on code/traffic evidence; combining links requires an explicit contract change, not an implementer shortcut.

Output: updated owning shared/platform interface docs, named finite limits and
acceptance checks, plus any selected compatibility fixtures. This is planning
contract work, not permission to wire, flash or enable output. If a consequential
choice remains, record it and stop only dependent tasks rather than guessing.

### T003 — Red/green/refactor isolated behavior

**Red:** Golden-vector tests fail for partial/concatenated/corrupt/oversized/unknown frames and recover after errors; bounded queues report full; delayed service cannot make core 1 wait; log/USB saturation cannot block a zero-wait control event publish. Preserve a same-sequence Xbox snapshot with a new transport reception timestamp.

**Green:** Add fixed-size codec/DTOs and one-owner UART scheduling. Use static FreeRTOS transfer objects with zero-wait producers and bounded consumers. Control heartbeat/status is an overwriteable snapshot; control log records are a separate droppable ring. The service task formats and writes USB/log output in bounded batches. Do not call printf/fflush, transport drivers, heap allocation or unbounded locks from core 1. Count malformed/overflow/drop/session/freshness events.

**Command:** `python3 tools/robot.py verify pico-host` (parent workspace; add the planned focused harness where
needed and assert cases actually execute). If a target is changed, run its owning
build in addition to the focused tests. Refactor only within the contract and
retain negative-path coverage.

### T004 — Integrate adapters and failure paths

Cross-test the shared golden bytes against both codecs with fake UARTs. Build the exact clean no-Wi-Fi task composition without motors/encoders. Simulate full queues, UART error events, clock wrap and log/USB backpressure. Budget frame serialization and bounded batches from configured wire rates; actual UART/tick observations belong to T005.

Run named failing integration/fault tests before joining modules; preserve typed
ports so no UI or logging concern enters control logic. Output: integrated source,
passing host tests/builds and explicit residual device limitations. Adapters or
registered scenarios that are still placeholders must be implemented or replaced
by retained direct probes; a placeholder is not passing evidence.

### T005 — Device/bench qualification

**Goal:** Send valid, CRC-corrupt, truncated and oversized test frames, then a valid frame; observe valid/error/stale counters. Show an identifiable Pico-generated line on both log WebSocket clients while USB remains available. Stall USB reading and flood logs, recording control tick lateness and command-link receive age. Motor output stays absent.

**Why:** qualify real scheduling, peripherals and failure behavior that doubles
cannot establish.

**Tools and protective equipment:** identified boards/host tools and suitable
measurement capability for the actual observation; use applicable component/tool
registry entries. Resolve instrument, PPE or workholding unknowns only when the
procedure needs them; do not assume unavailable tools or calibration.

**Safe setup:** Confirm exact boards, UART pin directions, 3.3 V-compatible logic and common ground with motor supply isolated. Existing code pin numbers are precedent only; verify whether the command return wire exists before enabling it. Any new wiring needs de-energized work and the applicable first-power gate.

**Procedure:** identify running application and exact image; revalidate setup and
authority; execute finite normal and fault cases separately; capture concurrent
observable state and timestamps; return to neutral between cases. Freeze exact
case count, stimulus duration and measurable acceptance limits in T002 before
execution. Stop at a failed precondition; continue independent host tasks.

**Expected result and tolerance:** Send valid, CRC-corrupt, truncated and oversized test frames, then a valid frame; observe valid/error/stale counters. Show an identifiable Pico-generated line on both log WebSocket clients while USB remains available. Stall USB reading and flood logs, recording control tick lateness and command-link receive age. Motor output stays absent. Compare measured behavior with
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
| AC-001 | T001, T002, T003, T004, T006 | T002 contract, focused host results and applicable T005 observations; T006 disposition. |
| AC-002 | T001, T002, T003, T005, T006 | T002 contract, focused host results and applicable T005 observations; T006 disposition. |
| AC-003 | T004, T005, T006 | T002 contract, focused host results and applicable T005 observations; T006 disposition. |
| AC-004 | T002, T003, T004, T005, T006 | T002 contract, focused host results and applicable T005 observations; T006 disposition. |
| AC-005 | T001, T002, T003, T004, T005, T006 | T002 contract, focused host results and applicable T005 observations; T006 disposition. |

## Plan Change Log

v1 is the initial researched task plan. All tasks remain planned. No firmware,
bench or motion result is claimed by this document. Material later scope changes
increment plan_version; ordinary current guidance is updated directly in Git.
