---
story_id: US-010
plan_version: 1
updated: '2026-12-01'
tasks:
- id: T001
  title: Characterize the exact clean-start baseline
  status: planned
  depends_on: []
  parallel_safe: false
  repositories: &id001
  - pico
  - esp32
  - parent
  subsystems: &id002
  - command-admission
  - source-ownership
  - controller-mapping
  acceptance:
  - AC-001
  - AC-002
  - AC-003
  - AC-004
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
  - AC-003
  - AC-004
  - AC-005
  test_mode: static-only
  evidence_levels:
  - static
  test_support: []
  static_check:
    method: 'The owner selected neutral handoff on 2026-12-01: no preemption, no contender backlog. Pico
      permits acquisition only after current release/timeout and a neutral transition, using fresh post-release
      intent; sequence fences are per source and session. A transport-assigned source token identifies
      routing, not authority. Preserve source-scoped operator stop and independent Pico-local fault/stale
      stops. Recover clears eligible faults only; it cannot grant drive or reuse a target. Gateway heartbeat
      never refreshes Android intent; fresh repeated Xbox frames may refresh controller input without
      inventing state-sequence changes. Reset/session change invalidates ownership, queued intent and
      pending completions. A reserved stop/disconnect state cannot be overwritten by latest drive; recover/results
      use bounded event queues with explicit overflow rejection. Define the Pico acquisition generation/token
      and end-to-end pre-release-intent fence; local receive time alone is insufficient.'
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
  - kind: fake
    seam: Monotonic clock, validated input DTOs, null output and completion collector
    purpose: Exercise wraparound, takeover, leases, event overflow and stop/recover deterministically
      with no hardware.
    limitation: A null driver proves software intent only; it does not prove motor GPIO remains neutral
      on the physical image.
  red:
    test: State tests fail for competing sources, stale contender replay after release, heartbeat-only
      Android lease renewal, per-source sequence reset, wraparound/reboot, duplicate recover and full
      queues. Valid steady Xbox frames must stay fresh; stopped/reset/recovered state must remain neutral
      until new admitted intent. Delay a pre-release contender frame across neutral; old acquisition generation
      must be rejected, then a genuinely new current-generation command accepted.
    expected_failure: The existing clean-start implementation lacks these behaviors or their focused regression
      assertions; add named failing cases before production changes.
    command: python3 tools/robot.py verify pico-host
  green:
    implementation: Implement a deterministic admission step fed by bounded validated DTOs and a monotonic
      clock; keep joystick mapping in this domain. Use fixed-size enums/IDs and result codes. Inject a
      null output interface and make actuator enable unreachable in this target stage. Responses distinguish
      rejection, acceptance and asynchronous stop/recover completion. Preserve existing baseline constants
      unless T002 explicitly records a justified change.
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
  - kind: fake
    seam: Monotonic clock, validated input DTOs, null output and completion collector
    purpose: Exercise wraparound, takeover, leases, event overflow and stop/recover deterministically
      with no hardware.
    limitation: A null driver proves software intent only; it does not prove motor GPIO remains neutral
      on the physical image.
  red:
    test: Use fixture Xbox frames and a bounded test-intent producer to integrate both codec/admission
      paths on the host. Exercise pairing/disconnect event sequences, constant-input heartbeats, full
      queues, session reset and a pre-release contender frame delayed across release. Build exact clean
      firmware with null output. Actual pairing/reconnect and timing observations belong to T005.
    expected_failure: The existing clean-start implementation lacks these behaviors or their focused regression
      assertions; add named failing cases before production changes.
    command: python3 tools/robot.py verify pico-host
  green:
    implementation: Use fixture Xbox frames and a bounded test-intent producer to integrate both codec/admission
      paths on the host. Exercise pairing/disconnect event sequences, constant-input heartbeats, full
      queues, session reset and a pre-release contender frame delayed across release. Build exact clean
      firmware with null output. Actual pairing/reconnect and timing observations belong to T005.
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
    safe_setup: Motor power isolated, explicit null-output clean target identified. Firmware changes command-admission
      behavior, so applicable owner authorization and exact device/image identity are required even though
      motion is disabled.
    stop_conditions:
    - Unexpected motion or nonneutral motor output
    - Identity, wiring, level or setup mismatch
    - Lost disconnect/stop path, unsafe current/temperature or unexplained reset
    - Acceptance budget exceeded or observations inconclusive
    expected_result: With outputs disabled, pair/reconnect Xbox, hold steady input, interrupt its link,
      and alternate it with gateway test intent. Observe source, target, receive age and neutral/stop/recover
      state. On release/timeout, a previously rejected contender command never starts later; send a new
      command to acquire. Observe gateway/Pico reset and reconnect invalidating old ownership.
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
# US-010 Implementation Plan

## Planning Outcome And Readiness

Initial planning run on 2026-12-01, without a separate `refine-story` pass as
requested. Status remains **Draft**. This file is an implementation plan, not a
claim that definition refinement or independent Ready gates have passed.
T002 is an explicit contract gate; no implementation may silently decide a
remaining ownership, acceptance or safety question. Routine implementation
choices within the fixed boundaries remain agent-owned.

Neutral handoff is settled. T002 must bind the admission transition table to explicit source lease limits, neutral completion and stop/recover semantics. Preserve existing 250 ms controller staleness, 50 ms mapping cadence and project admission timeout baseline as characterization inputs, not an unreviewed safety guarantee. Any incompatible safety behavior or changed stop access requires an owner decision before dependent implementation.

## Architecture And Boundaries

The owner selected neutral handoff on 2026-12-01: no preemption, no contender backlog. Pico permits acquisition only after current release/timeout and a neutral transition, using fresh post-release intent; sequence fences are per source and session. A transport-assigned source token identifies routing, not authority. Preserve source-scoped operator stop and independent Pico-local fault/stale stops. Recover clears eligible faults only; it cannot grant drive or reuse a target. Gateway heartbeat never refreshes Android intent; fresh repeated Xbox frames may refresh controller input without inventing state-sequence changes. Reset/session change invalidates ownership, queued intent and pending completions. A reserved stop/disconnect state cannot be overwritten by latest drive; recover/results use bounded event queues with explicit overflow rejection.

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

Adapt DriveCommandManager and ControllerDriveMapper behavior behind fixed-size inputs. Reuse thresholds/deadzones and characterize stop/recover first. Replace global cross-source sequence comparison, signed elapsed-time assumptions, and parsing inside the control pipeline. Core 1 maps validated snapshots; core 0 parses.

The linked research records primary-source URLs and located code precedents.
Inspect installed SDK/kernel APIs before implementing; upstream examples do not
prove runtime behavior on this image. Reuse behavior through narrow ports and
fixed-size DTOs, rather than importing a whole legacy runtime with its startup,
logger or transport dependencies.

## Change Map And Interfaces

Pico: clean control admission state machine and injected null motor-output driver; adapt control manager/mapper behind typed DTOs. ESP32: extend command-UART codec with transport source/session IDs and a bounded test-intent producer, not the WebSocket endpoint. Parent: command ownership/freshness table and wire fixtures.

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

![Neutral source handoff](diagrams/admission-state.svg)

[Canonical admission diagram](diagrams/admission-state.mmd). Neutral transitions
are Pico-owned and do not replay previously rejected contender intent.

## Test Strategy And Doubles

- **Characterization:** T001 runs `python3 tools/robot.py verify pico-host` from the parent workspace and
  records current behavior before changes. This command is a future task command,
  not a claim that firmware tests were run during planning.
- **Red/green/refactor:** T003/T004 add named behavior/failure cases described
  below, observe failure, implement the smallest behavior, then preserve the
  stated boundary while refactoring. New test-file commands are planned harnesses;
  a zero-test discovery run is not passing evidence.
- **Doubles:** Monotonic clock, validated input DTOs, null output and completion collector. Exercise wraparound, takeover, leases, event overflow and stop/recover deterministically with no hardware. A null driver proves software intent only; it does not prove motor GPIO remains neutral on the physical image.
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

The owner selected neutral handoff on 2026-12-01: no preemption, no contender backlog. Pico permits acquisition only after current release/timeout and a neutral transition, using fresh post-release intent; sequence fences are per source and session. A transport-assigned source token identifies routing, not authority. Preserve source-scoped operator stop and independent Pico-local fault/stale stops. Recover clears eligible faults only; it cannot grant drive or reuse a target. Gateway heartbeat never refreshes Android intent; fresh repeated Xbox frames may refresh controller input without inventing state-sequence changes. Reset/session change invalidates ownership, queued intent and pending completions. A reserved stop/disconnect state cannot be overwritten by latest drive; recover/results use bounded event queues with explicit overflow rejection.

Neutral handoff is settled. T002 must bind the admission transition table to explicit source lease limits, neutral completion and stop/recover semantics. Preserve existing 250 ms controller staleness, 50 ms mapping cadence and project admission timeout baseline as characterization inputs, not an unreviewed safety guarantee. Any incompatible safety behavior or changed stop access requires an owner decision before dependent implementation.

Output: updated owning shared/platform interface docs, named finite limits and
acceptance checks, plus any selected compatibility fixtures. This is planning
contract work, not permission to wire, flash or enable output. If a consequential
choice remains, record it and stop only dependent tasks rather than guessing.

### T003 — Red/green/refactor isolated behavior

**Red:** State tests fail for competing sources, stale contender replay after release, heartbeat-only Android lease renewal, per-source sequence reset, wraparound/reboot, duplicate recover and full queues. Valid steady Xbox frames must stay fresh; stopped/reset/recovered state must remain neutral until new admitted intent.

**Green:** Implement a deterministic admission step fed by bounded validated DTOs and a monotonic clock; keep joystick mapping in this domain. Use fixed-size enums/IDs and result codes. Inject a null output interface and make actuator enable unreachable in this target stage. Responses distinguish rejection, acceptance and asynchronous stop/recover completion. Preserve existing baseline constants unless T002 explicitly records a justified change.

**Command:** `python3 tools/robot.py verify pico-host` (parent workspace; add the planned focused harness where
needed and assert cases actually execute). If a target is changed, run its owning
build in addition to the focused tests. Refactor only within the contract and
retain negative-path coverage.

### T004 — Integrate adapters and failure paths

Use fixture Xbox frames and a bounded test-intent producer to integrate both codec/admission paths on the host. Exercise pairing/disconnect event sequences, constant-input heartbeats, full queues, session reset and a pre-release contender frame delayed across release. Build exact clean firmware with null output. Actual pairing/reconnect and timing observations belong to T005.

Run named failing integration/fault tests before joining modules; preserve typed
ports so no UI or logging concern enters control logic. Output: integrated source,
passing host tests/builds and explicit residual device limitations. Adapters or
registered scenarios that are still placeholders must be implemented or replaced
by retained direct probes; a placeholder is not passing evidence.

### T005 — Device/bench qualification

**Goal:** With outputs disabled, pair/reconnect Xbox, hold steady input, interrupt its link, and alternate it with gateway test intent. Observe source, target, receive age and neutral/stop/recover state. On release/timeout, a previously rejected contender command never starts later; send a new command to acquire. Observe gateway/Pico reset and reconnect invalidating old ownership.

**Why:** qualify real scheduling, peripherals and failure behavior that doubles
cannot establish.

**Tools and protective equipment:** identified boards/host tools and suitable
measurement capability for the actual observation; use applicable component/tool
registry entries. Resolve instrument, PPE or workholding unknowns only when the
procedure needs them; do not assume unavailable tools or calibration.

**Safe setup:** Motor power isolated, explicit null-output clean target identified. Firmware changes command-admission behavior, so applicable owner authorization and exact device/image identity are required even though motion is disabled.

**Procedure:** identify running application and exact image; revalidate setup and
authority; execute finite normal and fault cases separately; capture concurrent
observable state and timestamps; return to neutral between cases. Freeze exact
case count, stimulus duration and measurable acceptance limits in T002 before
execution. Stop at a failed precondition; continue independent host tasks.

**Expected result and tolerance:** With outputs disabled, pair/reconnect Xbox, hold steady input, interrupt its link, and alternate it with gateway test intent. Observe source, target, receive age and neutral/stop/recover state. On release/timeout, a previously rejected contender command never starts later; send a new command to acquire. Observe gateway/Pico reset and reconnect invalidating old ownership. Compare measured behavior with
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
| AC-002 | T001, T002, T003, T005, T006 | T002 contract, focused host results and applicable T005 observations; T006 disposition. |
| AC-003 | T001, T002, T003, T004, T005, T006 | T002 contract, focused host results and applicable T005 observations; T006 disposition. |
| AC-004 | T001, T002, T004, T005, T006 | T002 contract, focused host results and applicable T005 observations; T006 disposition. |
| AC-005 | T002, T003, T004, T005, T006 | T002 contract, focused host results and applicable T005 observations; T006 disposition. |

## Plan Change Log

v1 is the initial researched task plan. All tasks remain planned. No firmware,
bench or motion result is claimed by this document. Material later scope changes
increment plan_version; ordinary current guidance is updated directly in Git.
