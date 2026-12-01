---
story_id: US-013
plan_version: 1
updated: '2026-12-01'
tasks:
- id: T001
  title: Characterize the exact clean-start baseline
  status: planned
  depends_on: []
  parallel_safe: false
  repositories: &id001
  - android
  - esp32
  - pico
  - parent
  subsystems: &id002
  - operator-client
  - gateway-command-routing
  - pico-response-correlation
  acceptance:
  - AC-001
  - AC-002
  - AC-003
  test_mode: characterization
  evidence_levels:
  - static
  - host
  test_support: []
  baseline:
    behavior: Record parent/child Git identities, applicable current tests/configuration, clean versus
      migrated capabilities and EV-2026-005/006 limitations. Do not flash or infer deployed features from
      legacy code.
    command: python3 tools/robot.py verify android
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
    method: Android continues sending compact drive/stop/recover intent. ESP32 assigns an opaque connection/session
      identity and translates validated bounded JSON to US-010 intent DTOs; it cannot acknowledge Pico
      acceptance before receiving the correlated Pico result. Preserve sequence and response semantics
      through a bounded pending-request map keyed by gateway boot, connection session and request sequence.
      Socket FD reuse/reboot cannot route an old completion to a new client. On timeout, report unknown/unavailable
      outcome rather than success, and never retry old drive. Disconnect invalidates pending requests
      and sends reserved source-loss state; Pico independently expires intent. Define the Pico acquisition
      generation/token and end-to-end pre-release-intent fence; local receive time alone is insufficient.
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
  test_mode: tdd
  evidence_levels:
  - static
  - host
  test_support:
  - kind: fake
    seam: Android socket transport, gateway UART endpoint and Pico completion clock
    purpose: Inject disconnect, no response, duplicate/late result and descriptor/session reuse deterministically.
    limitation: Cannot qualify Android radio, ESP32 task scheduling, physical UART or Pico stale-stop
      timing.
  red:
    test: Client/gateway tests fail for reconnect clearing held drive, duplicate/out-of-order responses,
      reused request sequence in a new session, old completion after server reset, oversized/malformed
      JSON and full command/result admission. Viewers and nonowner control clients cannot gain authority
      through route registration. Delay a pre-release contender frame across neutral; old acquisition
      generation must be rejected, then a genuinely new current-generation command accepted.
    expected_failure: The existing clean-start implementation lacks these behaviors or their focused regression
      assertions; add named failing cases before production changes.
    command: python3 tools/robot.py verify android
  green:
    implementation: Add endpoint selection and typed transport result handling behind the Android interface.
      Gateway handlers validate size/schema/ranges and enqueue without blocking. Separate latest intent
      from stop/recover/session events; maintain bounded response correlation and cleanup. Preserve recoverable
      protocol errors and new-explicit-input-after-reconnect behavior. Do not silently convert socket
      write success into accepted drive.
    command: python3 tools/robot.py verify android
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
  - AC-002
  - AC-003
  - AC-005
  test_mode: tdd
  evidence_levels:
  - static
  - host
  test_support:
  - kind: fake
    seam: Android socket transport, gateway UART endpoint and Pico completion clock
    purpose: Inject disconnect, no response, duplicate/late result and descriptor/session reuse deterministically.
    limitation: Cannot qualify Android radio, ESP32 task scheduling, physical UART or Pico stale-stop
      timing.
  red:
    test: Use fake Pico completions to integrate gateway request/session correlation and Android transport.
      Inject missing/late results, fake clocks, log work saturation, reused descriptors and a pre-release
      command delayed across the handoff epoch. Build changed platforms. Real Android/UART/admission and
      measured timing under load belong to T005.
    expected_failure: The existing clean-start implementation lacks these behaviors or their focused regression
      assertions; add named failing cases before production changes.
    command: python3 tools/robot.py verify android
  green:
    implementation: Use fake Pico completions to integrate gateway request/session correlation and Android
      transport. Inject missing/late results, fake clocks, log work saturation, reused descriptors and
      a pre-release command delayed across the handoff epoch. Build changed platforms. Real Android/UART/admission
      and measured timing under load belong to T005.
    command: python3 tools/robot.py verify android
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
    safe_setup: Identify exact Android app/gateway/Pico images and isolated motor supply. Pico admission
      firmware changes require the applicable explicit authorization. USB/logging readiness is not a substitute
      for observing the Pico admission result.
    stop_conditions:
    - Unexpected motion or nonneutral motor output
    - Identity, wiring, level or setup mismatch
    - Lost disconnect/stop path, unsafe current/temperature or unexplained reset
    - Acceptance budget exceeded or observations inconclusive
    expected_result: Actual Android drives observed targets only, sends stop/recover and receives correlated
      Pico responses. Toggle Android Wi-Fi, restart gateway, disconnect controller, reconnect with throttle
      UI previously active, and introduce log load. Confirm neutral handoff and that fresh post-reconnect
      input is required. All runs keep the null-output/motor-isolated target.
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
safety_basis_version: 1
safety_basis_path: materials/safety-basis.md
---
# US-013 Implementation Plan

## Planning Outcome And Readiness

Initial planning run on 2026-12-01, without a separate `refine-story` pass as
requested. Status remains **Draft**. This file is an implementation plan, not a
claim that definition refinement or independent Ready gates have passed.
T002 is an explicit contract gate; no implementation may silently decide a
remaining ownership, acceptance or safety question. Routine implementation
choices within the fixed boundaries remain agent-owned.

The neutral-handoff policy is settled in US-010. T002 must freeze response timeout/error mapping and latency acceptance against that story lease table. Retain the current local-network trust scope; source/session tokens and CRC do not authenticate an operator. Public exposure needs a separate security decision.

## Architecture And Boundaries

Android continues sending compact drive/stop/recover intent. ESP32 assigns an opaque connection/session identity and translates validated bounded JSON to US-010 intent DTOs; it cannot acknowledge Pico acceptance before receiving the correlated Pico result. Preserve sequence and response semantics through a bounded pending-request map keyed by gateway boot, connection session and request sequence. Socket FD reuse/reboot cannot route an old completion to a new client. On timeout, report unknown/unavailable outcome rather than success, and never retry old drive. Disconnect invalidates pending requests and sends reserved source-loss state; Pico independently expires intent.

Use the shared [architecture reassessment](../../../operations/esp32-pico-architecture-reassessment.md)
as the research/target baseline. Android owns operator intent and client state;
ESP32 owns gateway/controller transport and diagnostics; Pico owns admission,
freshness, encoder truth and all actuator/safety decisions. Neither telemetry
nor a successful socket write grants motor permission.

### End-to-end acquisition fence

US-010 T002 defines a Pico-owned acquisition generation/token, changed after
release/timeout/reset. Candidate intent must bind to the current token after
neutral, so a frame authored before release cannot acquire merely by arriving
late. US-013 carries the token through gateway/session routing and the client or
controller source adapter. Invalidate pre-release cached intent across gateway
TX, UART parsing and inter-core handoff; do not rebind a cached rejected drive to
a new token automatically. Preserve steady Xbox heartbeat semantics after valid
acquisition. Tests delay an old contender frame across neutral, verify rejection,
then send genuinely fresh intent bound to the current generation and verify
admission. Freeze exact token exchange and client/controller acquisition behavior
in the shared contract before either implementation proceeds.

## Pattern Analysis

Extend Android NavigationWebSocketApi and compact navigation protocol, keeping HomeViewModel/DriveControlPolicy responsible for operator lifecycle only. Extend the single gateway server and US-009 codec rather than bringing Pico WebSocket/network startup back. Reuse US-010 source/lease state.

The linked research records primary-source URLs and located code precedents.
Inspect installed SDK/kernel APIs before implementing; upstream examples do not
prove runtime behavior on this image. Reuse behavior through narrow ports and
fixed-size DTOs, rather than importing a whole legacy runtime with its startup,
logger or transport dependencies.

## Change Map And Interfaces

Android: endpoint configuration, transport adapter and reconnect/response tests under core/transport and core/protocol; only operator state changes belong in feature/drivecontrol. ESP32: bounded `/ws/control` adapter and session routing. Pico: existing typed admission/result seam, not a new motor-control path. Parent: command response/routing contract.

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

- **Characterization:** T001 runs `python3 tools/robot.py verify android` from the parent workspace and
  records current behavior before changes. This command is a future task command,
  not a claim that firmware tests were run during planning.
- **Red/green/refactor:** T003/T004 add named behavior/failure cases described
  below, observe failure, implement the smallest behavior, then preserve the
  stated boundary while refactoring. New test-file commands are planned harnesses;
  a zero-test discovery run is not passing evidence.
- **Doubles:** Android socket transport, gateway UART endpoint and Pico completion clock. Inject disconnect, no response, duplicate/late result and descriptor/session reuse deterministically. Cannot qualify Android radio, ESP32 task scheduling, physical UART or Pico stale-stop timing.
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

Android continues sending compact drive/stop/recover intent. ESP32 assigns an opaque connection/session identity and translates validated bounded JSON to US-010 intent DTOs; it cannot acknowledge Pico acceptance before receiving the correlated Pico result. Preserve sequence and response semantics through a bounded pending-request map keyed by gateway boot, connection session and request sequence. Socket FD reuse/reboot cannot route an old completion to a new client. On timeout, report unknown/unavailable outcome rather than success, and never retry old drive. Disconnect invalidates pending requests and sends reserved source-loss state; Pico independently expires intent.

The neutral-handoff policy is settled in US-010. T002 must freeze response timeout/error mapping and latency acceptance against that story lease table. Retain the current local-network trust scope; source/session tokens and CRC do not authenticate an operator. Public exposure needs a separate security decision.

Output: updated owning shared/platform interface docs, named finite limits and
acceptance checks, plus any selected compatibility fixtures. This is planning
contract work, not permission to wire, flash or enable output. If a consequential
choice remains, record it and stop only dependent tasks rather than guessing.

### T003 — Red/green/refactor isolated behavior

**Red:** Client/gateway tests fail for reconnect clearing held drive, duplicate/out-of-order responses, reused request sequence in a new session, old completion after server reset, oversized/malformed JSON and full command/result admission. Viewers and nonowner control clients cannot gain authority through route registration.

**Green:** Add endpoint selection and typed transport result handling behind the Android interface. Gateway handlers validate size/schema/ranges and enqueue without blocking. Separate latest intent from stop/recover/session events; maintain bounded response correlation and cleanup. Preserve recoverable protocol errors and new-explicit-input-after-reconnect behavior. Do not silently convert socket write success into accepted drive.

**Command:** `python3 tools/robot.py verify android` (parent workspace; add the planned focused harness where
needed and assert cases actually execute). If a target is changed, run its owning
build in addition to the focused tests. Refactor only within the contract and
retain negative-path coverage.

### T004 — Integrate adapters and failure paths

Use fake Pico completions to integrate gateway request/session correlation and Android transport. Inject missing/late results, fake clocks, log work saturation, reused descriptors and a pre-release command delayed across the handoff epoch. Build changed platforms. Real Android/UART/admission and measured timing under load belong to T005.

Run named failing integration/fault tests before joining modules; preserve typed
ports so no UI or logging concern enters control logic. Output: integrated source,
passing host tests/builds and explicit residual device limitations. Adapters or
registered scenarios that are still placeholders must be implemented or replaced
by retained direct probes; a placeholder is not passing evidence.

### T005 — Device/bench qualification

**Goal:** Actual Android drives observed targets only, sends stop/recover and receives correlated Pico responses. Toggle Android Wi-Fi, restart gateway, disconnect controller, reconnect with throttle UI previously active, and introduce log load. Confirm neutral handoff and that fresh post-reconnect input is required. All runs keep the null-output/motor-isolated target.

**Why:** qualify real scheduling, peripherals and failure behavior that doubles
cannot establish.

**Tools and protective equipment:** identified boards/host tools and suitable
measurement capability for the actual observation; use applicable component/tool
registry entries. Resolve instrument, PPE or workholding unknowns only when the
procedure needs them; do not assume unavailable tools or calibration.

**Safe setup:** Identify exact Android app/gateway/Pico images and isolated motor supply. Pico admission firmware changes require the applicable explicit authorization. USB/logging readiness is not a substitute for observing the Pico admission result.

**Procedure:** identify running application and exact image; revalidate setup and
authority; execute finite normal and fault cases separately; capture concurrent
observable state and timestamps; return to neutral between cases. Freeze exact
case count, stimulus duration and measurable acceptance limits in T002 before
execution. Stop at a failed precondition; continue independent host tasks.

**Expected result and tolerance:** Actual Android drives observed targets only, sends stop/recover and receives correlated Pico responses. Toggle Android Wi-Fi, restart gateway, disconnect controller, reconnect with throttle UI previously active, and introduce log load. Confirm neutral handoff and that fresh post-reconnect input is required. All runs keep the null-output/motor-isolated target. Compare measured behavior with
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
checks and parent backlog/link/diagram validation. Apply `safety`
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
No broad inventory-clearance phase is created. The dedicated [safety basis](materials/safety-basis.md) must be challenged against its exact version before Ready and revalidated at the action boundary.

## Traceability

| Acceptance criterion | Planned tasks | Required evidence |
| --- | --- | --- |
| AC-001 | T001, T002, T003, T004, T005, T006 | T002 contract, focused host results and applicable T005 observations; T006 disposition. |
| AC-002 | T001, T002, T003, T004, T005, T006 | T002 contract, focused host results and applicable T005 observations; T006 disposition. |
| AC-003 | T001, T002, T003, T004, T005, T006 | T002 contract, focused host results and applicable T005 observations; T006 disposition. |
| AC-004 | T002, T005, T006 | T002 contract, focused host results and applicable T005 observations; T006 disposition. |
| AC-005 | T002, T004, T005, T006 | T002 contract, focused host results and applicable T005 observations; T006 disposition. |

## Plan Change Log

v1 is the initial researched task plan. All tasks remain planned. No firmware,
bench or motion result is claimed by this document. Material later scope changes
increment plan_version; ordinary current guidance is updated directly in Git.
