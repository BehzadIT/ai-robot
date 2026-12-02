---
story_id: US-008
plan_version: 6
updated: '2026-12-02'
tasks:
- id: T001
  title: Characterize the exact clean-start baseline
  status: done
  depends_on: []
  parallel_safe: false
  repositories: &id001
  - esp32
  - parent
  subsystems: &id002
  - gateway-log-routing
  - websocket-lifecycle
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
    command: python3 -m unittest discover -s robot-esp32-platform/tests -p test_websocket_lifecycle.py
- id: T002
  title: Freeze the story interface and acceptance contract
  status: done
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
  test_mode: static-only
  evidence_levels:
  - static
  test_support: []
  static_check:
    method: Use `/ws/logs` as the sole log route on one server; remove `/ws` and update owned clients. Tag registered
      sessions by route plus connection generation; log broadcast targets only log routes. Retain readiness
      text/JSON and `/healthz`. Bound log message length, queued/in-flight work and per-client backlog;
      when full, drop logs and increment counters. Copy session identities under a short lock, release
      it before socket I/O, and reject stale session-generation work after disconnect/server restart.
      A failed slow log client is closed without removing healthy clients. No command route is added here.
    command: python3 tools/docs/validate_backlog.py
- id: T003
  title: Implement isolated behavior with regression tests
  status: done
  depends_on:
  - T002
  parallel_safe: false
  repositories: *id001
  subsystems: *id002
  acceptance:
  - AC-001
  - AC-002
  - AC-004
  test_mode: tdd
  evidence_levels:
  - static
  - host
  test_support:
  - kind: fake
    seam: HTTP server session/send and work-admission seam
    purpose: Exercise route targeting, short/failed sends, reused descriptors and full work budget deterministically.
    limitation: Cannot prove ESP-IDF socket timing, real Wi-Fi behavior or heap pressure on the board.
  red:
    test: Route tests fail until both paths preserve readiness and receive the same test log, route membership
      excludes future control/stat sessions, a closed/reused descriptor cannot receive stale work, and
      full/failed send admission frees payload ownership exactly once.
    expected_failure: The existing clean-start implementation lacks these behaviors or their focused regression
      assertions; add named failing cases before production changes.
    command: python3 -m unittest discover -s robot-esp32-platform/tests -p test_gateway_log_routes.py
  green:
    implementation: Extend the existing route registration and client record. Use a fixed outstanding
      broadcast budget and nonblocking complete-write-or-error send override; a bounded dispatcher owns payload lifetime and cleanup.
      Bound each send batch and close failed slow consumers. Do not equate the async API name with a latency
      guarantee.
    command: python3 -m unittest discover -s robot-esp32-platform/tests -p test_gateway_log_routes.py
  refactor_boundary: Preserve Pico admission/motor/safety ownership, no-network clean startup, approved
    interface contracts and bounded transfer; do not broaden to unrelated platform cleanup.
- id: T004
  title: Integrate platform adapters and failure paths
  status: done
  depends_on:
  - T003
  parallel_safe: false
  repositories: *id001
  subsystems: *id002
  acceptance:
  - AC-002
  - AC-003
  - AC-004
  test_mode: tdd
  evidence_levels:
  - static
  - host
  test_support:
  - kind: fake
    seam: HTTP server session/send and work-admission seam
    purpose: Exercise route targeting, short/failed sends, reused descriptors and full work budget deterministically.
    limitation: Cannot prove ESP-IDF socket timing, real Wi-Fi behavior or heap pressure on the board.
  red:
    test: Use fake HTTP sessions and a probe-output fixture to test route readiness, log/total counts,
      four-client capacity, fifth-client rejection and independent cleanup. Build ESP32. Execute actual
      route/socket probes only in T005.
    expected_failure: The existing clean-start implementation lacks these behaviors or their focused regression
      assertions; add named failing cases before production changes.
    command: python3 -m unittest discover -s robot-esp32-platform/tests -p test_gateway_log_routes.py
  green:
    implementation: Use fake HTTP sessions and a probe-output fixture to test route readiness, log/total
      counts, four-client capacity, fifth-client rejection and independent cleanup. Build ESP32. Execute
      actual route/socket probes only in T005.
    command: python3 -m unittest discover -s robot-esp32-platform/tests -p test_gateway_log_routes.py
  refactor_boundary: Preserve Pico admission/motor/safety ownership, no-network clean startup, approved
    interface contracts and bounded transfer; do not broaden to unrelated platform cleanup.
- id: T005
  title: Qualify the bounded device or bench scenarios
  status: done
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
  test_mode: physical-procedure
  evidence_levels:
  - device
  - bench
  test_support: []
  physical:
    approval_gate: Revalidate exact device/image and existing scoped authorization; obtain explicit applicable
      control/energized/motion approval at the action boundary. Planning is not deployment authority.
    safe_setup: ESP32 device only; unchanged robot control wiring, motor supply isolated for a neutral
      bench. No Pico flash or motor operation.
    stop_conditions:
    - Unexpected motion or nonneutral motor output
    - Identity, wiring, level or setup mismatch
    - Lost disconnect/stop path, unsafe current/temperature or unexplained reset
    - Acceptance budget exceeded or observations inconclusive
    expected_result: Two clients, both on `/ws/logs`, receive a labeled test line. Disconnect/reconnect
      each independently, verify counts, then use a client that stops reading and confirm the healthy
      client and health handler remain responsive. Measure send work duration and memory/outstanding-work
      bounds rather than only connection success.
    evidence_destination: New append-only docs/verification/evidence/EV-YYYY-NNN bundle; failed/inconclusive
      observations remain labeled.
- id: T006
  title: Reconcile evidence, documentation and review gates
  status: done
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
  test_mode: static-only
  evidence_levels:
  - static
  test_support: []
  static_check:
    method: Check AC-to-task/evidence coverage, exact repository identities, owning/shared docs and required
      reviews. Verify the recorded Ready basis remains applicable; reopen planning for material contract changes.
    command: python3 tools/docs/validate_backlog.py
---
# US-008 Implementation Plan

## Planning Outcome And Readiness

Definition refinement and planning completed on 2026-12-01. The story became Ready following the focused root check required by the normal single-subsystem `delivery` profile. The [check record](materials/readiness-check.md) identifies the inspected basis and limits. No owner decision remains. T001–T006 are implemented and qualified under owner-approved v6; see EV-2026-008 and the delivery review. Earlier failed observations remain retained.

T002 publishes/verifies the contract below in the owning interface/platform docs before source changes. It does not defer a decision-critical product or acceptance question to implementation. A consequential change reopens planning; routine details within these limits remain agent-owned.

### Bounded log contract

| Item | Fixed planning contract |
| --- | --- |
| Routes/readiness | One server; multiple `/ws/logs` clients share the current readiness text then JSON and live text stream. Preserve meaningful readiness/status fields and sanitization/truncation; remove fields describing the unused inaccessible history store. No history replay. |
| Capacity | Four registered WebSocket sessions on `/ws/logs`, with no compatibility alias. Preserve HTTP 503 rejection before upgrade; disable automatic LRU eviction of registered clients on excess connection attempts. Keep seven HTTPD sockets (existing four-plus-three budget), including room for health/probe work. |
| Payload | Keep network maximum 511 payload bytes plus NUL (`BRIDGE_MESSAGE_MAX=512`); retain existing UART line maximum of 384 bytes and its truncation marker. |
| New network log storage | Eight broadcast slots total, including queued/in-flight work, each with 512 payload bytes. Metadata plus payload allocation at most 6144 bytes total, checked at build time. Existing upstream 32 x 385-byte line queue remains separately bounded (12320 payload bytes). SDK TCP buffers/stacks are separate, not included in this cap. Remove the unused 96-line retained-history payload store, which has no reader/replay API; retain the required upstream 32-line queue. |
| Admission/dispatch | Producers use zero-wait slot admission, drop-new on full and count drops; no allocation per incoming line. At most one queued/running HTTPD drain callback. One recipient socket attempt per callback; retain a bounded recipient cursor in the shared broadcast slot and return to HTTPD between recipients. Release the slot exactly once after all captured recipients are attempted or invalidated. Queue-work notification failure retains the bounded queued slot for later notification or shutdown cleanup; ownership is released exactly once after dispatch/discard; a finite dispatcher wake at most every 10 ms retries notification without busy spinning. Empty/no-client broadcasts release immediately. |
| Session validity | Capture server epoch and connection generation with recipient identities at admission. Revalidate before sends. No registry lock across socket I/O. Server shutdown drains/discards outstanding work before pool reuse. No stale work reaches a newly reused descriptor. |
| Send policy | Install per-WebSocket nonblocking send override after successful upgrade, before readiness. Readiness and live text frames coalesce header and payload into one bounded buffer and make one `MSG_DONTWAIT` socket attempt per frame, no wait/retry. Keep a complete-write-or-error override for SDK-generated control frames. Return an error on zero, short, EAGAIN or failed send; close that session before further frames. SDK success alone cannot establish complete writes. Preserve HTTP response behavior on non-WebSocket sessions. Keep `CONFIG_HTTPD_QUEUE_WORK_BLOCKING` disabled. |
| Work/timing acceptance | At most one socket call per callback and four per broadcast, one per recipient; no network waits. Retain maximum callback elapsed time as diagnostic evidence, without an unsupported numeric pass/fail cutoff. Health response <=1 s; healthy log delivery gap <=1 s during flood. These are US-008 device qualification thresholds, not hard real-time guarantees or future command freshness budgets. |
| Observability | Retain total `ws_clients`; expose `ws_log_clients`, equal to total until other route types exist. Expose drop count, send-error count and current/peak occupied broadcast slots through additive `/healthz` fields. Avoid recursive logging of every drop. |

The 8-slot pool holds eight lines with one shared payload per line rather than a copy per recipient. The 6 KiB ceiling allows 2 KiB for metadata above the 4 KiB payload pool. Drop-new deliberately favors finite memory over complete log delivery. Nonblocking send is selected instead of the SDK's default five-second send timeout so a non-reading consumer cannot monopolize the HTTPD task. OS scheduling and radio behavior still require T005 evidence.

### Fixed device scenarios

Use an isolated ESP32 and identified test image with a disabled-by-default bench fixture feeding labeled `[bridge][US-008-test]` lines through `bridge_network_broadcast_text`, not a parallel sender or public test endpoint. Retain fixture source/configuration and exact image hash; ordinary builds leave injection off. No Pico connection or UART wiring change is needed.

1. Normal stream: 30 seconds at 10 numbered lines/s, up to 384 bytes each, with two clients on `/ws/logs`. After readiness, both receive all 300 lines identically and in order. Separate readiness/control frames from test lines.
2. Reconnect: ten cycles per client, keeping the other client connected and the 10 Hz stream active. No survivor disconnect; readiness completes within 2 s per new connection; health counts converge within 1 s after each operation.
3. Capacity: four clients on `/ws/logs`; a fifth attempt receives pre-upgrade HTTP 503. All four keep receiving and `/healthz` completes within 1 s. Close all; total and log-client counts return to zero within 1 s. Inject readiness failures in host tests; no stale registration remains.
4. Backpressure: one reading client and one client that stops reading; inject 1000 numbered 384-byte lines/s for 60 s. Poll health once/s. Healthy delivery gaps and each health request remain <=1 s, occupied slots never exceed eight; retain callback duration as diagnostic data. Gaps in numbered logs are allowed. Actually observe a full application pool or socket backpressure/error, with corresponding counters; a buffered no-read socket alone does not demonstrate saturation. If not achieved, record inconclusive and add a finite fixture-controlled send-failure case through the same production send seam. No infinite stress run.
5. After traffic stops, pool occupancy returns to zero within 1 s; after clients close, all counts return to zero within 1 s. No reset/crash. Peak new network allocation respects 6144 bytes; retain heap/pool readings, but do not claim inventory-wide or extended stability qualification.

No product decision remains. Device setup and deployment authority are checked only at the dependent action. Failure to meet a threshold leaves implementation open rather than silently relaxing acceptance.

## Architecture And Boundaries

Use `/ws/logs` as the sole log route on one server; remove `/ws` and update owned clients. Tag registered sessions by connection generation; log broadcast targets only log routes. Retain readiness text/JSON and `/healthz`. Bound log message length, queued/in-flight work and per-client backlog; when full, drop logs and increment counters. Copy session identities under a short lock, release it before socket I/O, and reject stale session-generation work after disconnect/server restart. A failed slow log client is closed without removing healthy clients. No command route is added here.

Use the shared [architecture reassessment](../../../operations/esp32-pico-architecture-reassessment.md)
as the research/target baseline. Android owns operator intent and client state;
ESP32 owns gateway/controller transport and diagnostics; Pico owns admission,
freshness, encoder truth and all actuator/safety decisions. Neither telemetry
nor a successful socket write grants motor permission.

## Pattern Analysis

Extend the existing network and telemetry components; reuse US-006 handshake/readiness tests. Replace unrestricted broadcast work admission and sends under the registry mutex. Preserve the existing four-client baseline until explicit route-capacity tests establish how it is shared.

The linked research records primary-source URLs and located code precedents.
Inspect installed SDK/kernel APIs before implementing; upstream examples do not
prove runtime behavior on this image. Reuse behavior through narrow ports and
fixed-size DTOs, rather than importing a whole legacy runtime with its startup,
logger or transport dependencies.

## Change Map And Interfaces

ESP32: components/network/bridge_network.c, telemetry_bridge and diagnostics; add focused host cases and route probes. Parent: telemetry contract and evidence links. Keep app_main as composition, not a second router or log processor.

Production source stays in its owning child repository. Parent docs own the
shared wire/behavior contract, byte fixtures, evidence and integrated snapshot.
Commit changed children first; update parent pointers only for an intentionally
qualified integrated state. Preserve unrelated work. No implementation is made
by this planning change.

## Diagram Index

The serial task DAG below covers contract publication, host implementation, device qualification and closure. No wiring or subsystem topology changes are introduced.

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
- **Doubles:** HTTP server session/send and work-admission seam. Exercise route targeting, short/failed sends, reused descriptors and full work budget deterministically. Cannot prove ESP-IDF socket timing, real Wi-Fi behavior or heap pressure on the board.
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

Use `/ws/logs` as the sole log route on one server; remove `/ws` and update owned clients. Tag registered sessions by connection generation; log broadcast targets only log routes. Retain readiness text/JSON and `/healthz`. Bound log message length, queued/in-flight work and per-client backlog; when full, drop logs and increment counters. Copy session identities under a short lock, release it before socket I/O, and reject stale session-generation work after disconnect/server restart. A failed slow log client is closed without removing healthy clients. No command route is added here.

Apply the fixed bounded log contract and scenarios above. T002 reconciles interface docs and confirms code/configuration can satisfy them before T003; US-006 extended stability and SDK cleanup remain excluded.

Output: updated owning shared/platform interface docs, named finite limits and
acceptance checks, plus any selected compatibility fixtures. This is planning
contract work, not permission to wire, flash or enable output. If a consequential
choice remains, record it and stop only dependent tasks rather than guessing.

### T003 — Red/green/refactor isolated behavior

**Red:** Route tests fail until both paths preserve readiness and receive the same test log, route membership excludes future control/stat sessions, a closed/reused descriptor cannot receive stale work, and full/failed send admission frees payload ownership exactly once.

**Green:** Extend the existing route registration and client record. Use a fixed outstanding broadcast budget and nonblocking complete-write-or-error send override; a bounded dispatcher owns payload lifetime and cleanup. Bound each send batch and close failed slow consumers. Do not equate the async API name with a latency guarantee.

**Command:** `python3 -m unittest discover -s robot-esp32-platform/tests -p test_gateway_log_routes.py` (parent workspace; add the planned focused harness where
needed and assert cases actually execute). If a target is changed, run its owning
build in addition to the focused tests. Refactor only within the contract and
retain negative-path coverage.

### T004 — Integrate adapters and failure paths

Use fake HTTP sessions and a probe-output fixture to test route readiness, log/total counts, four-client capacity, fifth-client rejection and independent cleanup. Build ESP32. Execute actual route/socket probes only in T005.

Run named failing integration/fault tests before joining modules; preserve typed
ports so no UI or logging concern enters control logic. Output: integrated source,
passing host tests/builds and explicit residual device limitations. Adapters or
registered scenarios that are still placeholders must be implemented or replaced
by retained direct probes; a placeholder is not passing evidence.

### T005 — Device/bench qualification

**Goal:** Two clients, both on `/ws/logs`, receive a labeled test line. Disconnect/reconnect each independently, verify counts, then use a client that stops reading and confirm the healthy client and health handler remain responsive. Measure send work duration and memory/outstanding-work bounds rather than only connection success.

**Why:** qualify real scheduling, peripherals and failure behavior that doubles
cannot establish.

**Tools and protective equipment:** identified boards/host tools and suitable
measurement capability for the actual observation; use applicable component/tool
registry entries. Resolve instrument, PPE or workholding unknowns only when the
procedure needs them; do not assume unavailable tools or calibration.

**Safe setup:** ESP32 device only; unchanged robot control wiring, motor supply isolated for a neutral bench. No Pico flash or motor operation.

**Procedure:** identify running application and exact image; revalidate setup and
authority; execute finite normal and fault cases separately; capture concurrent
observable state and timestamps; return to neutral between cases. Use the fixed case counts, durations and limits above; T002 checks their propagation before execution. Stop at a failed precondition; continue independent host tasks.

**Expected result and tolerance:** Two clients, both on `/ws/logs`, receive a labeled test line. Disconnect/reconnect each independently, verify counts, then use a client that stops reading and confirm the healthy client and health handler remain responsive. Measure send work duration and memory/outstanding-work bounds rather than only connection success. Compare measured behavior with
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
checks and parent backlog/link/diagram validation. Apply `delivery`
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
| AC-002 | T001, T002, T003, T004, T005, T006 | T002 contract, focused host results and applicable T005 observations; T006 disposition. |
| AC-003 | T001, T002, T004, T005, T006 | T002 contract, focused host results and applicable T005 observations; T006 disposition. |
| AC-004 | T002, T003, T004, T005, T006 | T002 contract, focused host results and applicable T005 observations; T006 disposition. |

## Plan Change Log

v6 records owner approval on 2026-12-02 to remove the unsupported 10ms callback-duration gate. Retain wall-time maxima as diagnostics; bounded work/memory, no socket retries, health<=1s and healthy-delivery-gap<=1s remain binding. No replacement arbitrary duration is introduced.


v5 slices each shared broadcast across callbacks with one recipient send attempt per callback after v4 observed 11074us for two sends (individual maximum6300us), with no drops/send errors. The eight slots include this in-flight cursor; payload and memory bounds remain fixed. This tightens work per callback without relaxing10ms or delivery thresholds. The finite1000Hz fixture uses esp_timer rather than changing the production FreeRTOS tick.


v4 removes an unreachable 96x385-byte history store after device heap diagnostics showed only 8948 bytes free at idle. No replay feature existed; log replay remains excluded. It increases the configurable HTTPD stack margin from the observed 356-byte spare margin. Meaningful readiness fields remain; unused history-only fields are removed consistently with the owner compatibility decision. UART queue, payload, network pool and timing acceptance stay fixed.


v3 coalesces each text frame into one nonblocking write after device diagnostics observed EAGAIN on separate header/payload writes. Fixed payload/memory limits, no retry policy and timing acceptance remain unchanged. This is a bounded transport implementation change, with no control or safety ownership change.


v2 records the owner decision to replace `/ws` outright with `/ws/logs`. All client scenarios use the sole log route; other bounds remain unchanged. Prior two-route evidence remains historical and does not qualify v2.


v1 completes refinement of the initial researched plan with fixed log limits and device scenarios; scope and ownership remain unchanged. All tasks remain planned. No firmware, bench or motion result is claimed. Material later scope changes increment plan_version; ordinary editorial history remains in Git.
