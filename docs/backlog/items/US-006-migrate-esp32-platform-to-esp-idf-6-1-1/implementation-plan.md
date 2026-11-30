---
story_id: US-006
plan_version: 2
updated: '2026-11-30'
tasks:
- id: T001
  title: Capture the migration baseline and protected invariants
  status: done
  depends_on: []
  parallel_safe: false
  repositories:
  - parent
  - esp32
  subsystems:
  - esp32-toolchain
  - transport-contracts
  - verification
  acceptance:
  - AC-003
  - AC-006
  - AC-011
  test_mode: characterization
  evidence_levels:
  - static
  - host
  test_support: []
  baseline:
    behavior: Record the 5.5 doctor result, tracked configuration and lock identities,
      named sdkconfig invariants, interface files, current repository identities,
      and legacy installation inventory without changing them.
    command: python3 tools/robot.py doctor --platform esp32 --json
- id: T002
  title: Implement exact ESP-IDF 6.1.1 discovery and reporting
  status: done
  depends_on:
  - T001
  parallel_safe: true
  repositories:
  - esp32
  subsystems:
  - agent-adapter
  - eim-integration
  acceptance:
  - AC-005
  - AC-011
  test_mode: tdd
  evidence_levels:
  - host
  test_support:
  - kind: fixture
    seam: Temporary EIM registry and fake ESP-IDF installation directories
    purpose: Exercise selected-installation parsing and IDF_PATH precedence without
      changing the real registry.
    limitation: A fixture cannot prove that the installed EIM activation script works.
  - kind: mock
    seam: Adapter command runner
    purpose: Return controlled idf.py version output and activation failures.
    limitation: Process mocking does not qualify the real ESP-IDF Python environment.
  red:
    test: Selection tests require IDF_PATH precedence, EIM selected-entry fallback,
      explicit missing or malformed registry failures, unfinished-entry rejection,
      and exact activated version 6.1.1.
    expected_failure: The current adapter falls back to /home/behzad/Projects/esp-idf
      and reports a configured 5.5 constant.
    command: python3 -m unittest discover -s tests -p 'test_robot_adapter.py'
  green:
    implementation: Refactor SDK discovery behind testable functions, remove the hard-coded
      5.5 fallback, activate only the resolved installation, parse actual idf.py --version
      output, and fail closed unless it is exactly v6.1.1.
    command: python3 -m unittest discover -s tests -p 'test_robot_adapter.py'
  refactor_boundary: Preserve the adapter result schema, scenario identifiers, Gate
    1 behavior, and ESP-IDF as the authoritative command runner.
- id: T003
  title: Migrate ESP-IDF component declarations and generated state
  status: done
  depends_on:
  - T001
  parallel_safe: true
  repositories:
  - esp32
  subsystems:
  - cmake-components
  - sdkconfig
  - component-manager
  acceptance:
  - AC-001
  - AC-002
  - AC-003
  - AC-004
  - AC-011
  test_mode: tdd
  evidence_levels:
  - static
  - host
  test_support:
  - kind: fixture
    seam: Empty out-of-tree ESP-IDF build directory under parent temp/us006
    purpose: Prevent a prior 5.5 CMake cache or generated file from masking migration
      errors.
    limitation: Compilation does not verify device, Wi-Fi, Bluetooth, UART, or lwIP
      runtime behavior.
  red:
    test: Toolchain invariant tests and an ESP-IDF 6.1.1 clean configure/build reject
      5.5 identities, legacy aggregate driver dependencies, obsolete project Kconfig
      values, and missing direct split-component dependencies.
    expected_failure: The tracked 5.5 sdkconfig and lock file fail version assertions
      and ESP-IDF 6.1.1 exposes migration errors before the declarations are corrected.
    command: python3 -m unittest discover -s tests -p 'test_toolchain_migration.py'
  green:
    implementation: Declare esp_driver_uart and every subsequently exposed ESP-IDF
      6 dependency at its direct consumer, regenerate sdkconfig and dependencies.lock
      with 6.1.1 for classic esp32, and reconcile only obsolete Kconfig names while
      preserving the baseline behavior matrix.
    command: bash -lc 'source /home/behzad/.espressif/tools/activate_idf_v6.1.1.sh
      >/dev/null && idf.py -B /home/behzad/Projects/ai-robot/docs/backlog/items/US-006-migrate-esp32-platform-to-esp-idf-6-1-1/local-work/build-precleanup
      build'
  refactor_boundary: Do not change C runtime sources, protocol payloads, UART pins,
    heartbeat constants, partition intent, transport ownership, or add an ESP-IDF
    5.5 compatibility branch.
- id: T004
  title: Lock migration invariants and update toolchain documentation
  status: done
  depends_on:
  - T002
  - T003
  parallel_safe: false
  repositories:
  - parent
  - esp32
  subsystems:
  - toolchain-documentation
  - migration-regression-tests
  acceptance:
  - AC-003
  - AC-004
  - AC-005
  - AC-006
  test_mode: tdd
  evidence_levels:
  - static
  - host
  test_support:
  - kind: fixture
    seam: Tracked sdkconfig, dependencies.lock, CMake declarations, and documentation
      files
    purpose: Assert exact baseline identity and protected configuration/interface
      facts.
    limitation: Text assertions cannot demonstrate runtime behavior or prove every
      generated default is equivalent.
  red:
    test: Regression checks reject 5.5 references, wrong lock identity, missing protected
      configuration values, aggregate driver dependencies at affected consumers, and
      documentation that does not name 6.1.1 as the sole baseline.
    expected_failure: Current tracked files still identify 5.5 and the controller
      transport and BTstack declarations retain legacy driver dependencies.
    command: python3 -m unittest discover -s tests -p 'test_*.py'
  green:
    implementation: Add focused invariant checks and update ESP32-local and parent
      toolchain documentation, including the direct-dependency learning note, without
      rewriting command, telemetry, controller, wiring, or ownership contracts.
    command: python3 -m unittest discover -s tests -p 'test_*.py'
  refactor_boundary: Keep generated SDK state in sdkconfig and dependencies.lock;
    keep durable operational explanations in platform or shared docs rather than source
    comments.
- id: T005
  title: Qualify the complete host migration from an empty build directory
  status: done
  depends_on:
  - T004
  parallel_safe: false
  repositories:
  - parent
  - esp32
  subsystems:
  - host-verification
  - agent-adapter
  - esp-idf-build
  acceptance:
  - AC-001
  - AC-002
  - AC-003
  - AC-004
  - AC-005
  - AC-006
  - AC-011
  test_mode: characterization
  evidence_levels:
  - static
  - host
  - runtime
  test_support:
  - kind: fixture
    seam: Fresh pre-cleanup build directory under temp/us006
    purpose: Demonstrate that no old build cache is required.
    limitation: Host output is not device qualification and cannot unlock cleanup
      by itself.
  baseline:
    behavior: The real EIM-selected installation activates as 6.1.1; adapter tests,
      adapter doctor, parent doctor, invariant checks, clean configuration, and compilation
      all pass with retained output and no project-owned dependency or obsolete-Kconfig
      diagnostics.
    command: python3 -m unittest discover -s tests -p 'test_*.py' && python3 tools/robot_adapter.py
      doctor --json && python3 ../tools/robot.py doctor --platform esp32 --json
- id: T006
  title: Repair and exercise IDF 6 WebSocket lifecycle
  status: done
  depends_on:
  - T005
  parallel_safe: false
  repositories:
  - esp32
  subsystems:
  - websocket-lifecycle
  acceptance:
  - AC-009
  - AC-010
  test_mode: tdd
  evidence_levels:
  - host
  - device
  test_support:
  - kind: stub
    seam: SDK transport calls around extracted production C callbacks
    purpose: Exercise admission, readiness failure, registration and cleanup
    limitation: Does not qualify the actual SDK network stack
  red:
    test: Handshake callback invariant rejects old GET/timer setup
    expected_failure: Callbacks/config flags missing
    command: python3 -m unittest discover -s tests -v
  green:
    implementation: Use SDK pre/post-handshake callbacks, close owned sockets, exercise
      production callbacks with C harness and actual receive-only network probe
    command: python3 tools/ws_lifecycle_probe.py --host <bridge-ip> --output <capture.json>
  refactor_boundary: Keep payload formatters, four-client limit, UART and controller
    constants unchanged.
- id: T007
  title: Record exact-device flash and bounded startup/network evidence
  status: done
  depends_on:
  - T006
  parallel_safe: false
  repositories:
  - parent
  - esp32
  subsystems:
  - device-evidence
  acceptance:
  - AC-007
  - AC-008
  - AC-009
  - AC-011
  test_mode: characterization
  evidence_levels:
  - device
  test_support: []
  baseline:
    behavior: Verified writes, serial boot/Wi-Fi/Bluetooth initialization, two-client
      readiness/counts, ten reconnects and admission capacity are retained in EV-2026-006;
      preserve failed attempts and actual setup limitations.
    command: python3 tools/docs/validate_us002_records.py
- id: T008
  title: Reconcile scope/docs, validate, review and publish integrated commits
  status: done
  depends_on:
  - T001
  - T002
  - T003
  - T004
  - T005
  - T006
  - T007
  parallel_safe: false
  repositories:
  - parent
  - esp32
  subsystems:
  - documentation
  - delivery
  - git-integration
  acceptance:
  - AC-006
  - AC-011
  - AC-012
  test_mode: static-only
  evidence_levels:
  - static
  - host
  test_support: []
  static_check:
    method: Validate all scoped claims, docs, append-only evidence and diagrams; obtain
      independent delivery review; confine scratch; commit/push ESP32 before parent
      pointer/docs.
    command: python3 tools/docs/validate_backlog.py && python3 tools/docs/validate_us002_records.py
      && npm run diagrams:check
---
# US-006 Implementation Plan

## Architecture And Boundaries

ESP32 owns SDK selection, build configuration and gateway connection lifecycle.
Pico retains all motor/control/safety authority; no Pico/Android production
change occurs. The owner's explicit 2026-11-30 scope decision replaces the
original wider completion requirements with the migration and gateway correction
specified in the current definition. Preserve the
[original plan](materials/implementation-plan-before-owner-rescope.md) as history.

## Pattern Analysis

Reuse the structured adapter and SDK commands; adapt EIM's selected finished
installation through an exact-version adapter; declare direct split-component
dependencies; regenerate SDK state with named behavior invariants. Use IDF 6
pre/post-handshake callbacks on the HTTP-server task, replacing the obsolete
GET/timer path. A custom close callback owns socket release. Logs/readiness
remain transport diagnostics, never motion permission.

## Change Map

| Owner | Files | Purpose |
| --- | --- | --- |
| ESP32 | tools/robot_adapter.py and tests | EIM/override selection and actual version enforcement |
| ESP32 | component CMake, sdkconfig, dependencies.lock | Reproducible classic ESP32 / IDF 6.1.1 state |
| ESP32 | components/network/bridge_network.c, lifecycle probe/tests | Correct handshake initialization and owned-socket cleanup |
| ESP32 | README and platform docs | Baseline, lifecycle and evidence limitations |
| Parent | shared overview/protocol status/toolchain/source records | Distinguish observed runtime from legacy capabilities |
| Parent | story, diagrams, evidence, submodule pointer | Traceability, owner scope decision and integrated snapshot |

## Diagram Index

[Migration gates](diagrams/migration-gates.svg) shows the scoped delivery and
explicitly deferred integration/cleanup. [Task graph](diagrams/task-graph.svg)
shows current dependencies.

## Test Strategy And Doubles

Adapter fixtures/mock processes cover selection/version failures. The C callback
harness stubs transport/client bookkeeping and cannot prove SDK networking.
Named config/lock checks are static. Fresh empty-directory build output is host
compilation evidence. EV-2026-006 contains actual device lifecycle observations;
its raw failed first probe, later passes, setup and stability limitations remain
visible. Pico UART, controller integration, motion, extended network recovery
and external SDK removal are not inferred from lower-level checks.

Process deviation: initial adapter tests followed the first edit; retrospective
original-HEAD failures are not represented as a pre-edit red run. The later
handshake invariant did fail before the correction and passes afterward.

## Task Graph

`T001 -> {T002,T003} -> T004 -> T005 -> T006 -> T007 -> T008`

Only root writes and integrates. Final delivery review uses fresh independent
read-only context against this version, raw changes, validation and evidence.
The earlier correction-only review is not claimed to cover the full migration.

## Detailed Tasks

T001–T005 capture baseline, implement adapter/component migration, retain named
invariants and establish clean host qualification. T006 repairs the IDF runtime
API regression and the socket leak discovered during reconnect testing. T007
retains precise device evidence without promoting it to full robot qualification.
T008 reconciles current docs, confines task scratch to ignored `local-work/`,
validates the final result, obtains delivery review, commits the ESP32 repository,
then records/pushes the integrated parent snapshot after the child push succeeds.

Canonical evidence stays in `docs/verification/evidence/`; its original paths and
raw hashes are immutable. Old `temp/us006/` working captures were relocated to
story `local-work/` at owner request. Rebuild into a fresh directory there if
needed; old CMake caches retain historical absolute paths. No unrelated scratch
or other child work is deleted. Do not push raw local-work or SDK registry data.

## Physical Gates

No additional physical operation is needed for closure of this narrower scope.
Owner explicitly authorized the ESP32 flashes and waived the extra image-approval
interaction. The exact USB identity and image hashes were verified. Initial
flash isolation was human-confirmed; later owner-selected powered-track setup
was recorded without an isolated-bench claim, with the connected Pico identified
as a no-hardware-output skeleton. No actuator firmware, controller commands,
wiring change, motor qualification or Pico flash was performed.

Shared safety/physical rules remain applicable to future work. Deleting legacy
SDK files still requires a separate fresh audit, backup, exact list and explicit
authorization; this closure does not grant it. See
[deferred work](materials/deferred-work.md).

## Traceability

| Acceptance | Tasks | Evidence |
| --- | --- | --- |
| AC-001 | T003,T005 | Fresh IDF 6.1.1 build; host execution/correction records |
| AC-002 | T003,T004 | Direct requirements and audio exclusion checks/build |
| AC-003 | T001,T003,T004 | Config matrix/delta, generated config and regression assertions |
| AC-004 | T003,T004 | Generated lock format and identity checks |
| AC-005 | T002,T004,T005 | Adapter unit tests and both doctor outputs |
| AC-006 | T004,T008 | Updated current runtime and baseline docs; delivery audit |
| AC-007 | T007 | EV-2026-002 and EV-2026-006 exact identity, writes and setup |
| AC-008 | T007 | EV-2026-006 startup capture |
| AC-009 | T006,T007 | 28 gateway observations and ordinary websocat captures |
| AC-010 | T006 | Production callback harness; unchanged formatter/controller hashes |
| AC-011 | T001,T005,T007,T008 | Append-only failed/pass observations, relocation and retained SDK |
| AC-012 | T008 | Final validation/review and child-first commit/push record |

## Plan Change Log

- Version 1 (2026-11-19): original wider migration/device/cleanup plan.
- Version 2 (2026-11-30): owner explicitly rescaled completion to the delivered
  migration and WebSocket correction; retain original definition/plan and defer
  Pico integration, wider qualification and external SDK cleanup transparently.
  Close only after final validation, delivery review and integrated Git snapshot.
