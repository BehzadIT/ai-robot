---
story_id: US-012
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
  - parent
  subsystems: &id002
  - drivetrain-control
  - motor-output
  - watchdog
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
  - AC-003
  - AC-004
  - AC-005
  test_mode: static-only
  evidence_levels:
  - static
  test_support: []
  static_check:
    method: US-010, US-011 and motor-disabled US-013 must be Done before this story starts. Core 1 owns
      output permission and hardware writes; motor HAL exposes neutral/init/write/disable behind the existing
      driver seam. Configure explicit track polarity, PWM limits, ramp/reversal constraints, feedback
      validity handling and stop completion before enable. Stale input uses admission/control timing,
      never a four-second watchdog fallback. Watchdog feeding requires completed control progress; service
      logs cannot feed it. Reset/boot must leave qualified electrical neutral and require fresh intent.
      Require actual watchdog arming success before powered motor output, with isolated lifecycle bootstrap
      and fail-closed output interlock; no unarmed powered exception.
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
  - AC-005
  test_mode: tdd
  evidence_levels:
  - static
  - host
  test_support:
  - kind: fake
    seam: Encoder, motor-output recorder, watchdog and monotonic clock
    purpose: Verify state/output ordering, saturation, failure handling and progress feeding without energizing
      motors.
    limitation: Fake writes cannot establish electrical boot state, torque, track stopping, thermal margin
      or watchdog reset behavior.
  red:
    test: Control tests fail for boot/reset neutral, explicit stop, stale/disconnect, encoder invalidity,
      PID saturation/anti-windup, direction reversal, stalled control progress and recover-without-drive.
      Fake outputs must show stop dominates queued drive and watchdog is not fed by service progress.
      First-drive and arm-failure cases must prove powered-output enable stays closed until watchdog armed;
      reset clears enable.
    expected_failure: The existing clean-start implementation lacks these behaviors or their focused regression
      assertions; add named failing cases before production changes.
    command: python3 tools/robot.py verify pico-host
  green:
    implementation: Adapt reusable drivetrain/PID code through the clean tick with fixed-size state and
      bounded execution. Wire qualified encoder snapshots, then null-output tests, then the motor HAL.
      Implement safe neutral initialization before enabling PWM and before scheduler-dependent control.
      Preserve the staged watchdog policy and characterize its unarmed phase explicitly.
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
  - AC-002
  - AC-005
  test_mode: tdd
  evidence_levels:
  - static
  - host
  test_support:
  - kind: fake
    seam: Encoder, motor-output recorder, watchdog and monotonic clock
    purpose: Verify state/output ordering, saturation, failure handling and progress feeding without energizing
      motors.
    limitation: Fake writes cannot establish electrical boot state, torque, track stopping, thermal margin
      or watchdog reset behavior.
  red:
    test: Run admission-to-output host tests with fake encoders, motor writes, watchdog and time, including
      unarmed/arm-failure output interlock and reset clearing. Build exact clean firmware. Motor-isolated
      startup/reset, watchdog bootstrap and all real output/track observations belong to T005.
    expected_failure: The existing clean-start implementation lacks these behaviors or their focused regression
      assertions; add named failing cases before production changes.
    command: python3 tools/robot.py verify pico-host
  green:
    implementation: Run admission-to-output host tests with fake encoders, motor writes, watchdog and
      time, including unarmed/arm-failure output interlock and reset clearing. Build exact clean firmware.
      Motor-isolated startup/reset, watchdog bootstrap and all real output/track observations belong to
      T005.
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
  - motion
  test_support: []
  physical:
    approval_gate: Revalidate exact device/image and existing scoped authorization; obtain explicit applicable
      control/energized/motion approval at the action boundary. Planning is not deployment authority.
      Powered output additionally requires the isolated stop/bootstrap cycle, actual armed status and
      verified fail-closed arm-failure interlock.
    safe_setup: A secured lifted/restrained robot, verified disconnect reachable outside the tracks, qualified
      power/driver connections and suitable observation tools are mandatory. No ground driving. Revalidate
      exact firmware, mechanical load path, wiring and authorization immediately before output enable.
      Dangerous watchdog fault injection waits for a verified independent disconnect and neutral reset
      behavior. Apply the MDD10A regeneration warning to the selected supply and stop/reversal arrangement.
    stop_conditions:
    - Unexpected motion or nonneutral motor output
    - Identity, wiring, level or setup mismatch
    - Lost disconnect/stop path, unsafe current/temperature or unexplained reset
    - Acceptance budget exceeded or observations inconclusive
    expected_result: After approval and precondition checks, run bounded low-output lifted-track tests
      separately for each side, then both. Measure encoder sign/feedback and actual stop on explicit command,
      input loss, gateway loss and approved control-stall/reset injection. Recover remains neutral. Capture
      output and track behavior separately; zero PWM alone is not proof of stopped tracks or a universal
      brake mode.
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
# US-012 Implementation Plan

## Planning Outcome And Readiness

Initial planning run on 2026-12-01, without a separate `refine-story` pass as
requested. Status remains **Draft**. This file is an implementation plan, not a
claim that definition refinement or independent Ready gates have passed.
T002 is an explicit contract gate; no implementation may silently decide a
remaining ownership, acceptance or safety question. Routine implementation
choices within the fixed boundaries remain agent-owned.

Not decision-complete for motion: T002 must settle measurable maximum bench output, stop-time/distance tolerance, duration/load envelope and feedback-fault response against hardware sources and owner intent. Power protection, driver mode and workholding activate only at their dependent bench gate. No assumed fuse/disconnect, brake behavior or fabricated calibration.

## Architecture And Boundaries

US-010, US-011 and motor-disabled US-013 must be Done before this story starts. Core 1 owns output permission and hardware writes; motor HAL exposes neutral/init/write/disable behind the existing driver seam. Configure explicit track polarity, PWM limits, ramp/reversal constraints, feedback validity handling and stop completion before enable. Stale input uses admission/control timing, never a four-second watchdog fallback. Watchdog feeding requires completed control progress; service logs cannot feed it. Reset/boot must leave qualified electrical neutral and require fresh intent.

Use the shared [architecture reassessment](../../../operations/esp32-pico-architecture-reassessment.md)
as the research/target baseline. Android owns operator intent and client state;
ESP32 owns gateway/controller transport and diagnostics; Pico owns admission,
freshness, encoder truth and all actuator/safety decisions. Neither telemetry
nor a successful socket write grants motor permission.

### Powered-output watchdog interlock

Preserve staged arm-after-first-stop settings, but prohibit powered motor output
until the watchdog reports successful arming. In T005, with motor supply isolated
and the output path held neutral, exercise the required lifecycle/stop bootstrap
and verify actual armed status. A stop request while already idle does not count:
the existing RequestStop fast path does not increment completed_stop_cycles_.
Use an isolated qualification cycle or a reviewed explicit neutral bootstrap.
The output-enable interlock must remain closed on arm failure, reset, unarmed
status or an incomplete bootstrap. Repeat qualification after reset; never infer
arming from an acknowledgement or a log line alone. Test fake arm failure and
first-drive stall; verify real arming/reset behavior before connecting motor
energy. No unarmed powered trial or bypass exception is included in this plan.
If the bootstrap needs a different staged policy, stop for the consequential
safety decision rather than relaxing the interlock. Apply the registered MDD10A
regeneration warning when selecting the actual supply and stop/reversal setup.

## Pattern Analysis

Reuse drivetrain/PID, motor-output and watchdog interfaces; adapt their runtime composition, allocation and logging dependencies. Preserve staged watchdog rollout, including arm-after-first-stop, until an intentional reviewed safety change replaces it. Existing 4000 ms watchdog config is not the stale-command stop budget.

The linked research records primary-source URLs and located code precedents.
Inspect installed SDK/kernel APIs before implementing; upstream examples do not
prove runtime behavior on this image. Reuse behavior through narrow ports and
fixed-size DTOs, rather than importing a whole legacy runtime with its startup,
logger or transport dependencies.

## Change Map And Interfaces

Pico: clean app composes qualified admission and encoder modules with Cytron HAL, PID and progress-based watchdog. Parent: integrate applicable limits, motion/stop evidence and exact snapshot records. No gateway/UI motor authority.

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

- **Characterization:** T001 runs `python3 tools/robot.py verify pico-host` from the parent workspace and
  records current behavior before changes. This command is a future task command,
  not a claim that firmware tests were run during planning.
- **Red/green/refactor:** T003/T004 add named behavior/failure cases described
  below, observe failure, implement the smallest behavior, then preserve the
  stated boundary while refactoring. New test-file commands are planned harnesses;
  a zero-test discovery run is not passing evidence.
- **Doubles:** Encoder, motor-output recorder, watchdog and monotonic clock. Verify state/output ordering, saturation, failure handling and progress feeding without energizing motors. Fake writes cannot establish electrical boot state, torque, track stopping, thermal margin or watchdog reset behavior.
- **Platform builds:** run `python3 tools/robot.py verify <target>` from the parent
  for the changed targets: `esp32`, `pico-host`, `pico-firmware`, and/or `android`
  according to the task repository list. The Pico firmware build must select
  `robot_pico_control_no_wifi`; a migrated firmware build does not substitute.
- **Evidence ladder:** host tests cover logic; T005 supplies motion and physical stop evidence.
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

US-010, US-011 and motor-disabled US-013 must be Done before this story starts. Core 1 owns output permission and hardware writes; motor HAL exposes neutral/init/write/disable behind the existing driver seam. Configure explicit track polarity, PWM limits, ramp/reversal constraints, feedback validity handling and stop completion before enable. Stale input uses admission/control timing, never a four-second watchdog fallback. Watchdog feeding requires completed control progress; service logs cannot feed it. Reset/boot must leave qualified electrical neutral and require fresh intent.

Not decision-complete for motion: T002 must settle measurable maximum bench output, stop-time/distance tolerance, duration/load envelope and feedback-fault response against hardware sources and owner intent. Power protection, driver mode and workholding activate only at their dependent bench gate. No assumed fuse/disconnect, brake behavior or fabricated calibration.

Output: updated owning shared/platform interface docs, named finite limits and
acceptance checks, plus any selected compatibility fixtures. This is planning
contract work, not permission to wire, flash or enable output. If a consequential
choice remains, record it and stop only dependent tasks rather than guessing.

### T003 — Red/green/refactor isolated behavior

**Red:** Control tests fail for boot/reset neutral, explicit stop, stale/disconnect, encoder invalidity, PID saturation/anti-windup, direction reversal, stalled control progress and recover-without-drive. Fake outputs must show stop dominates queued drive and watchdog is not fed by service progress.

**Green:** Adapt reusable drivetrain/PID code through the clean tick with fixed-size state and bounded execution. Wire qualified encoder snapshots, then null-output tests, then the motor HAL. Implement safe neutral initialization before enabling PWM and before scheduler-dependent control. Preserve the staged watchdog policy and characterize its unarmed phase explicitly.

**Command:** `python3 tools/robot.py verify pico-host` (parent workspace; add the planned focused harness where
needed and assert cases actually execute). If a target is changed, run its owning
build in addition to the focused tests. Refactor only within the contract and
retain negative-path coverage.

### T004 — Integrate adapters and failure paths

Run admission-to-output host tests with fake encoders, motor writes, watchdog and time, including unarmed/arm-failure output interlock and reset clearing. Build exact clean firmware. Motor-isolated startup/reset, watchdog bootstrap and all real output/track observations belong to T005.

Run named failing integration/fault tests before joining modules; preserve typed
ports so no UI or logging concern enters control logic. Output: integrated source,
passing host tests/builds and explicit residual device limitations. Adapters or
registered scenarios that are still placeholders must be implemented or replaced
by retained direct probes; a placeholder is not passing evidence.

### T005 — Device/bench qualification

**Goal:** After approval and precondition checks, run bounded low-output lifted-track tests separately for each side, then both. Measure encoder sign/feedback and actual stop on explicit command, input loss, gateway loss and approved control-stall/reset injection. Recover remains neutral. Capture output and track behavior separately; zero PWM alone is not proof of stopped tracks or a universal brake mode.

**Why:** qualify real scheduling, peripherals and failure behavior that doubles
cannot establish.

**Tools and protective equipment:** identified boards/host tools and suitable
measurement capability for the actual observation; use applicable component/tool
registry entries. Resolve instrument, PPE or workholding unknowns only when the
procedure needs them; do not assume unavailable tools or calibration.

**Safe setup:** A secured lifted/restrained robot, verified disconnect reachable outside the tracks, qualified power/driver connections and suitable observation tools are mandatory. No ground driving. Revalidate exact firmware, mechanical load path, wiring and authorization immediately before output enable. Dangerous watchdog fault injection waits for a verified independent disconnect and neutral reset behavior.

**Procedure:** identify running application and exact image; revalidate setup and
authority; execute finite normal and fault cases separately; capture concurrent
observable state and timestamps; return to neutral between cases. Freeze exact
case count, stimulus duration and measurable acceptance limits in T002 before
execution. Stop at a failed precondition; continue independent host tasks.

**Expected result and tolerance:** After approval and precondition checks, run bounded low-output lifted-track tests separately for each side, then both. Measure encoder sign/feedback and actual stop on explicit command, input loss, gateway loss and approved control-stall/reset injection. Recover remains neutral. Capture output and track behavior separately; zero PWM alone is not proof of stopped tracks or a universal brake mode. Compare measured behavior with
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
| AC-003 | T002, T005, T006 | T002 contract, focused host results and applicable T005 observations; T006 disposition. |
| AC-004 | T002, T005, T006 | T002 contract, focused host results and applicable T005 observations; T006 disposition. |
| AC-005 | T001, T002, T003, T004, T005, T006 | T002 contract, focused host results and applicable T005 observations; T006 disposition. |

## Plan Change Log

v1 is the initial researched task plan. All tasks remain planned. No firmware,
bench or motion result is claimed by this document. Material later scope changes
increment plan_version; ordinary current guidance is updated directly in Git.
