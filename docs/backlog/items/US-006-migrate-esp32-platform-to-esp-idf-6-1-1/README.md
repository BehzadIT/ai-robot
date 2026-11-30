---
id: US-006
title: Migrate ESP32 Platform To ESP-IDF 6.1.1
status: done
priority: high
risk_class: normal
owner: esp32-plus-parent-toolchain
created: '2026-11-19'
updated: '2026-11-30'
dependencies:
- id: US-002
  kind: informs
- id: US-003
  kind: informs
references:
- robot-esp32-platform/AGENTS.md
- robot-esp32-platform/docs/README.md
- docs/overview/system-architecture.md
- docs/operations/agentic-toolchain.md
- docs/reference/toolchain-requirements.yaml
- docs/reference/component-registry.yaml
diagrams:
- path: diagrams/migration-gates.mmd
  kind: deployment
- path: diagrams/task-graph.mmd
  kind: task-graph
review_policy_version: 2
review_profile: delivery
completed: '2026-11-30'
evidence:
- EV-2026-002
- EV-2026-005
- EV-2026-006
- reviews/delivery.md
- materials/closure-validation.md
- materials/integrated-snapshot.md
---
# US-006: Migrate ESP32 Platform To ESP-IDF 6.1.1

## User Story

As the robot platform maintainer, I want ESP-IDF 6.1.1 to be the sole supported
SDK baseline for the classic ESP32 gateway, with reproducible builds, accurate
SDK discovery and working WebSocket connection lifecycle, while preserving
Pico control and safety ownership.

## Owner-Approved Scope — 2026-11-30

The owner selected **“Rescope to the completed migration”** after reviewing the
outstanding original criteria. This version covers the implemented SDK
migration and the resulting WebSocket lifecycle repair. It does not claim
completion of the original broader physical/integration/SDK-removal plan.
The [pre-rescope definition](materials/definition-before-owner-rescope.md) and
[pre-rescope plan](materials/implementation-plan-before-owner-rescope.md) retain
that history. No prior evidence bundle was rewritten.

The owner will create separate stories for Pico UART/controller/control
integration. Extended Wi-Fi loss/recovery, controlled boot/reset repetition,
Bluetooth pairing/reconnect and controller heartbeat qualification, investigation
of intermittent resets/timeouts, and audited external SDK removal are explicitly
deferred. Their boundaries and reactivation conditions are retained in
[deferred work](materials/deferred-work.md). No future story ID is invented here.

The old ESP-IDF installation remains installed. “Sole supported baseline” means
this project's adapter, build and documentation require 6.1.1; it does not mean
6.1.1 is the only SDK installed on the host. Deletion requires its own audited
manifest, backup and explicit owner authorization.

## Current And Target Behavior

Before migration the tracked config/lock and adapter selected or reported 5.5,
and the adapter used a hard-coded checkout fallback. Project component
requirements relied on aggregate/transitive drivers.

The resulting ESP32 build uses 6.1.1-generated config and format-3 lock state,
direct UART/GPIO components, explicit SDK selection and actual version reporting.
IDF 6 skips the ordinary URI handler during WebSocket upgrade; pre/post-handshake
callbacks now perform admission and readiness/client registration. The custom
close callback also closes its underlying socket, repairing a pre-existing leak
found while testing reconnects. Existing text/JSON readiness formats and the
four-client limit are preserved.

The connected Pico identifies as `robot_pico_control_no_wifi`: USB service/control
heartbeats only, without the UART/control integration assumed by the old story.
This was an unfinished implementation, not evidence of broken UART wiring.

## Boundaries And Non-Goals

ESP32 owns gateway connectivity, normalized controller transport, diagnostics
and SDK support. Pico retains command admission, source selection, freshness,
stop/recover, encoders, motor outputs and final safety authority. Android retains
operator UI and client lifecycle. No Pico/Android production source, command or
telemetry schema, UART pin/framing, controller heartbeat, wiring or motor/control
behavior changes in this story. No motion qualification or firmware migration
of the Pico is included.

## Acceptance Criteria

- **AC-001:** An empty-directory configure/build succeeds with actual ESP-IDF
  6.1.1 for classic `esp32`, without missing project component dependencies.
- **AC-002:** Direct consumers declare `esp_driver_uart` and
  `esp_driver_gpio`. Disabled BTstack audio excludes its unused ES8388 codec;
  optional audio's real legacy I2C dependency is conditional, not a 5.5 fallback.
- **AC-003:** Regenerated `sdkconfig` identifies 6.1.1 and preserves the named
  Bluetooth controller-only/custom Bluepad32, Wi-Fi/WebSocket, flash/partition,
  logging, FreeRTOS and transport settings. SDK-required changes are explained;
  first-generation `IDF_INIT_VERSION` remains historical provenance.
- **AC-004:** Generated `dependencies.lock` records IDF 6.1.1, classic `esp32`
  and the current lock format 3.0.0.
- **AC-005:** Host tests prove explicit `IDF_PATH` precedence without fallback,
  finished selected EIM discovery, invalid/missing selection failures and exact
  activated-version enforcement. Both doctor commands report the actual 6.1.1.
- **AC-006:** Platform and shared docs agree on the baseline, observed deployed
  runtimes, preserved ownership and explicitly unfinished integration work.
- **AC-007:** Flash evidence records the exact USB identity, image hashes,
  owner authorization and reported setup accurately. Write verification passes.
  No motor-isolated qualification is inferred for the later owner-selected
  powered-track setup, and no Pico or actuator firmware change occurs.
- **AC-008:** Serial evidence shows initial startup, Bluetooth initialization,
  Wi-Fi connection and bridge readiness using the corrected firmware. This is
  initial startup evidence, not repeated outage/recovery or pairing qualification.
- **AC-009:** Actual device checks verify readiness on two simultaneous clients,
  registered counts, disconnect/reconnect, ten reconnect cycles, four-client
  capacity and fifth-client rejection. Ordinary `websocat` clients also receive
  both readiness messages. No live Pico stream is claimed.
- **AC-010:** Host checks exercise pre-upgrade admission, both readiness-send
  failure paths without registration, successful registration and socket cleanup.
  Protocol formatters and controller framing/heartbeat source stay unchanged.
- **AC-011:** Failed/inconclusive attempts and remaining uncertainty are retained;
  all legacy SDK artifacts remain intact. Durable evidence is append-only.
  Task scratch/build artifacts are confined to the ignored story `local-work/`;
  canonical source, documentation and evidence remain in their owning locations.
- **AC-012:** Final tests, documentation/evidence validation, diagrams and
  independent delivery review pass before Done. Commit the ESP32 repository
  first, then record its exact pointer and shared docs in the parent; push the
  child before the parent. No unrelated child work is included.

## Verification And Evidence

[EV-2026-005](../../../verification/evidence/EV-2026-005/result.md) establishes the
Pico runtime and IDF handshake incompatibility.
[EV-2026-006](../../../verification/evidence/EV-2026-006/result.md) retains the
corrected flash, 28 successful gateway observations, ordinary-websocat results,
initial failed attempt and limitations. Earlier bundles remain linked through
[execution history](materials/definition-before-owner-rescope.md).

[Host execution](materials/host-execution-2026-11-30.md) and the
[WebSocket correction record](materials/websocket-correction.md) separate host,
device and unverified claims. Fourteen ESP32 host tests pass in final closure validation. See the
[closure validation record](materials/closure-validation.md); final delivery
disposition is recorded in `reviews/delivery.md` before Done.

## Decisions And Remaining Uncertainty

Exact-version support and the gateway/control boundary are unchanged. The owner
waived a separate image-approval interaction and explicitly authorized flashing;
this is not a blanket change to the shared physical/safety workflow. Initial
flash isolation was human-confirmed; later powered-track observations are
recorded without an isolated-bench claim. Extended stability, clock accuracy,
Wi-Fi recovery and complete robot integration remain unqualified.

## Learning To Retain

Use SDK lifecycle callbacks rather than assuming old handler ordering. A clean
build does not establish runtime compatibility. Distinguish implemented repository
code from the application actually running on a board, and distinguish project
SDK support from host installation inventory.
