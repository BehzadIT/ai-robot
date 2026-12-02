# ESP32 Gateway + Pico Control Clean-Start Plan

## Purpose
Create a parallel clean-start application path that moves robot wireless
gateway duties to the ESP32 while keeping the Pico as the real-time motor,
encoder, command-admission, stale-input, and safety authority.

This plan exists because the Pico 2 W C++ CYW43/FreeRTOS bring-up path has
shown fragile startup behavior. The next control firmware should be able to
boot, enumerate over USB, and run the control loop without requiring Pico
Wi-Fi/CYW43 initialization.

## Roadmap And Story Ownership

This file remains the cross-platform roadmap. Steps 1–3 remain Done; their
completion is retained without requalification in this decomposition. Remaining
work is tracked by the seven stories below. US-008 is Ready; US-009–US-014 remain Draft. Story definitions own scope and acceptance criteria; their implementation plans own tasks, tests and gates. Draft capture does not mean refinement or Ready planning is complete.

Initial implementation plans for all seven stories were added on 2026-12-01
without a separate refinement pass, as requested. They include task DAGs, AC
coverage, test doubles, evidence and physical gates. US-008 subsequently completed definition refinement, concrete acceptance limits and its focused root Ready check. The other six definitions remain Draft until remaining contract/acceptance decisions and their Ready checks are closed.
The [architecture reassessment](esp32-pico-architecture-reassessment.md) records
current primary-source research and the concrete reuse/adaptation decisions.

| Original step | Current scope / story |
| --- | --- |
| 4 | Partially covered by completed US-006; [US-008: gateway log access](../backlog/items/US-008-gateway-log-access/README.md) finishes the log route and preserves the lifecycle baseline. |
| 5 | [US-009: bounded heartbeat/status transport](../backlog/items/US-009-bounded-esp32-pico-transport/README.md), including real Pico return telemetry. |
| 6 | [US-010: command admission and source ownership](../backlog/items/US-010-pico-command-admission-source-ownership/README.md), with motor output disabled. |
| 7, encoder slice | [US-011: clean Pico encoder feedback](../backlog/items/US-011-clean-pico-encoder-feedback/README.md), with motor output disabled. |
| 7, motion slice | [US-012: safe drivetrain control](../backlog/items/US-012-safe-clean-pico-drivetrain/README.md), after admission, encoder and motor-disabled Android qualification. |
| 8, control slice | [US-013: Android through ESP32](../backlog/items/US-013-android-control-through-esp32/README.md), moved before motor bring-up and qualified with output disabled. |
| 8, diagnostics slice | [US-014: structured gateway diagnostics](../backlog/items/US-014-structured-gateway-diagnostics/README.md), independent of motor enable. |

The recorded 2026-11-30 baseline is a clean Pico USB-heartbeat skeleton and an
IDF 6.1.1 ESP32 gateway with qualified WebSocket lifecycle behavior. Legacy UART,
controller and drivetrain implementations are reuse candidates, not proof of
clean-runtime integration. See EV-2026-005 and EV-2026-006 below.

US-006's remaining extended Wi-Fi outage/recovery, boot/reset repetition and
intermittent timeout investigation stay separate follow-ups. Destructive legacy
SDK cleanup is also outside these seven stories. Their reactivation conditions
remain in [US-006 deferred work](../backlog/items/US-006-migrate-esp32-platform-to-esp-idf-6-1-1/materials/deferred-work.md).

## Architecture target
- Android and Linux clients connect to ESP32 WebSocket endpoints.
- ESP32 owns Wi-Fi, WebSocket routing, logs, stats, diagnostics, BLE controller
  connectivity, and bounded transport to the Pico.
- Pico owns command admission, command freshness, stale-input stop behavior,
  recover semantics, encoder truth, motor output, and all safety decisions.
- Pico does not require Wi-Fi or WebSocket service in the clean-start C++
  control firmware.
- Pico remains a Raspberry Pi Pico 2 W board, but the clean-start firmware
  treats it as a no-network controller: no Bluetooth role, no HTTP server, and
  no WebSocket server on Pico.
- Logs and stats are best-effort; command/control heartbeat traffic is bounded
  and prioritized separately.

## Pico dual-core / RTOS model
- Use pinned FreeRTOS tasks rather than unconstrained SMP scheduling.
- Treat core 0 as the service/transport core.
- Treat core 1 as the deterministic control engine.
- Keep inter-core communication narrow and explicit through bounded mailboxes or
  fixed-size DTO handoff.
- Do not share raw mutable state between service and control tasks.
- Do not hold locks while sleeping, logging, parsing large input, or waiting on
  I/O.
- Protect shared resources such as USB logging, UART peripherals, queues, and
  shared status snapshots with short critical sections only.
- Core 1 publishes fixed-size log records/status without waiting; core 0 service
  work owns formatting and USB/UART output in bounded batches. Replace the
  skeleton's synchronous control-task logging before transport integration.
  Existing mailbox spinlocks and string/vector DTOs are not automatically
  suitable for deterministic inter-core use.
- Prefer dropping best-effort logs/status over delaying command freshness or
  the control loop.

## Sequencing policy
- Prioritize the clean Pico no-Wi-Fi control firmware until its boot, USB
  logging, RTOS task layout, and control-loop skeleton are stable.
- Use small ESP32 gateway ripples only where they protect the final subsystem
  boundary, especially moving WebSocket ownership away from the Pico before
  Pico control logic is rebuilt around the wrong transport shape.
- Import old Pico control and motor logic only after the clean app has a proven
  no-network runtime skeleton and a planned bounded ESP32-to-Pico handoff.
- Keep every step small enough that a boot, RTOS, transport, or safety failure
  can be isolated without debugging the full old migrated firmware again.
- Preserve step numbers for traceability rather than treating them as a strict
  execution order. The main chain is US-008 -> US-009 -> US-010 -> US-013 ->
  US-012. US-011 can be developed independently with motor output disabled and
  also gates US-012. US-014 follows US-009 and can proceed without motor enable,
  reporting unavailable control state explicitly until admission is integrated.
- Qualify production Android routing and Pico admission with motor output
  disabled before motor bring-up. Do not infer motion qualification from that
  integration; US-012 owns the physical motion and stop evidence.

## Step 1 (Done): C++ bench loop tooling
Add a clean Pico SDK app and host-side flash/reboot helper before rebuilding
the control stages.

Status:
- `Done`: clean Pico app target, local build/flash helper, `picotool` install
  notes, BOOTSEL/app reboot commands, and `minicom` observation notes exist.
- `Verified`: clean app builds, flashes, emits heartbeat logs, and can be
  inspected through `picotool info -a`.

Implementation requirements:
- Add the clean Pico app in a new directory, separate from the existing migrated
  C++ runtime sources.
- Use the initial target name `robot_pico_control_no_wifi`.
- Keep the initial clean app minimal: USB stdio, picotool USB reset support,
  startup banner, and heartbeat only.
- Do not initialize CYW43, Wi-Fi, Bluetooth, HTTP, WebSocket, UART command
  transport, motors, encoders, or watchdog-controlled motion in this step.
- Add a repo-owned helper for build, UF2 flashing, reboot to BOOTSEL, reboot to
  normal app mode, and serial monitoring.
- Use host `picotool`; do not vendor Raspberry Pi host tools into the repo.

Completed checks:
- The clean app builds and produces `robot_pico_control_no_wifi.uf2`.
- The helper fails clearly when `picotool` is unavailable or lacks USB support.
- `picotool` v2.3.0 is installed locally with USB support.
- `picotool info -a` reports the clean app on RP2350 / Pico 2 W.
- `picotool reboot -f` can request app-mode reboot.
- `picotool reboot -f -u` can request BOOTSEL / UF2 mode.
- `minicom` can observe the clean app startup and heartbeat logs.

## Step 2 (Done): Baseline and naming
Add parallel targets and names without deleting or rewriting the current
firmware paths.

Status:
- `Done`: the current Pico firmware path remains separate from the clean Pico
  no-Wi-Fi app target.
- `Done`: the ESP32 platform keeps its existing build identity while its docs
  describe the target gateway capability.
- `Done`: the clean-start split is visible in build configuration and
  documentation without changing motor behavior.

Implementation requirements:
- Keep the current Pico firmware and current ESP32 bridge buildable.
- Add new clean-start targets beside existing targets where the build system
  naturally supports parallel targets.
- Use names that make the split obvious:
  - Current ESP32 platform app: `robot_esp32_platform`
  - Target ESP32 gateway role: documented as `robot_esp32_gateway` until the
    ESP-IDF project is intentionally renamed or split.
  - Current migrated Pico firmware: `robot_pico_firmware`
  - Pico no-Wi-Fi control app: `robot_pico_control_no_wifi`
- Do not change motor behavior in this step.

Completed checks:
- Existing builds still build.
- New targets are visible in build configuration or documentation.
- No current bench workflow is broken.

## Step 3 (Done): Pico no-Wi-Fi RTOS heartbeat/control skeleton
Create the first clean Pico RTOS shape before importing old control logic.

Status:
- `Done`: the clean app now links FreeRTOS, starts pinned service/control
  skeleton tasks, and builds as `robot_pico_control_no_wifi`.
- `Verified`: UF2 flash, app-mode reboot, `/dev/ttyACM0` serial observation,
  boot banner, service heartbeat on core 0, and control heartbeat on core 1.

Implementation requirements:
- Do not call `cyw43_arch_init()` or start Pico Wi-Fi.
- Do not add Pico Bluetooth, HTTP, or WebSocket service in this clean-start
  target.
- Bring up USB serial logging through the clean app.
- Bring up pinned FreeRTOS tasks with a service task on core 0 and a control
  heartbeat/control task on core 1.
- Print deterministic service/control heartbeat logs over USB.
- Keep the control task as a skeleton only: no motor output, no encoders, no
  watchdog-controlled motion, and no old control-core import yet.
- Document the clean app structure and the intended next integration point.

Success checks:
- `Done`: UF2 flashes normally.
- `Done`: Pico enumerates as `/dev/ttyACM0` after reboot.
- `Done`: serial monitor shows boot, service heartbeat, and control heartbeat
  logs.
- `Done`: repeated flash/reboot/observe cycles preserved USB enumeration.

## Step 4: ESP32 WebSocket gateway skeleton
Add the smallest ESP32 gateway shape needed before Pico control logic depends
on the new transport boundary.

Status: partially covered by US-006 / EV-2026-006 for existing `/ws` lifecycle,
readiness, reconnect and capacity. US-008 owns the remaining log-route work;
this step is not marked Done because `/ws/logs` and its data path remain open.

Implementation requirements:
- Replace `/ws` with `/ws/logs` and update owned bench tools; no backward compatibility alias (owner decision, US-008 v2).
- Confirm or preserve multiple connected WebSocket clients.
- Prefer one ESP32 HTTP/WebSocket server with multiple routes rather than
  multiple independent servers.
- Introduce planned routes as separate capabilities:
  - `/ws/logs` for line-oriented logs
  - `/ws/control` in US-013 after motor-disabled admission is qualified
  - `/ws/stats` in US-014, independently of motor enable
- Keep `/healthz` available.
- Preserve the ESP-IDF 6 handshake fix: its HTTP server skips the ordinary URI
  handler during WebSocket upgrade, so admission and client initialization use
  pre/post-handshake callbacks. A successful HTTP 101 response alone is not a
  passing connection test. Without Pico UART traffic, verify that two clients
  each receive readiness text and JSON, `/healthz` reports two registered
  clients, and disconnecting one leaves the other registered. Repeat these
  checks when changing ESP-IDF or the WebSocket lifecycle code; see
  [EV-2026-006](../verification/evidence/EV-2026-006/result.md).
- Do not forward Android control commands to the Pico in this step.

Success checks:
- Two WebSocket clients can connect at the same time.
- Logs are visible on `/ws/logs`; `/ws` is removed.
- `/healthz` reports bridge readiness.
- Disconnecting one client does not break the other client.

## Step 5: ESP32-to-Pico UART heartbeat/status pipe
Create the first bounded gateway-to-control transport without operator motion
commands.

Implementation requirements:
- The connected clean C++ target observed in
  [EV-2026-005](../verification/evidence/EV-2026-005/result.md) has USB heartbeats
  only. Assess reusable legacy/migrated UART code before adding this integration;
  reflashing the existing skeleton alone cannot supply it.
- Define a tiny UART frame for gateway heartbeat/status.
- Reconcile framing with the existing Xbox snapshot transport rather than
  introduce an incompatible parallel protocol without an explicit decision.
- Retain separate command/controller and raw-log UART paths as the planning
  baseline. Extend the existing version/type/length/CRC envelope while preserving
  snapshot bytes; typed status and completions return on the command link rather
  than being inferred from log text. Confirm physical return wiring just in time.
  Shared golden byte fixtures must agree on both MCU implementations.
- Include enough metadata for Pico-side freshness checks.
- Core 0 receives ESP32 UART bytes, parses frames, validates CRC/schema/ranges,
  and publishes fixed-size DTOs into a bounded mailbox.
- Core 1 consumes mailbox DTOs during its control tick but initially only logs
  or adopts neutral state.
- Core 1 emits only bounded records/snapshots for later service-side logging;
  it does not call printf/fflush or block on diagnostic I/O.
- Bad frames must be rejected without disrupting the receive loop.
- UART ingress/parsing must not run inside the core 1 control loop.
- Add a bounded Pico-to-ESP32 log/status return path, retaining USB diagnostics;
  expose receive/error/freshness counters to distinguish silence from bad frames.
- Do not enable Android operator-intent forwarding or motor output yet.

Success checks:
- ESP32 sends test heartbeat frames to Pico.
- Pico logs valid receive, invalid receive, and stale/missing input states.
- Identifiable Pico-originated lines reach both WebSocket clients; USB-only
  heartbeats and gateway readiness do not substitute for this end-to-end check.
- No motor output is enabled.
- Log flooding does not block UART heartbeat processing or core 1 ticks.

## Step 6: Pico command admission without motor output
Import the old Pico command-admission semantics into the clean control task,
but keep actuator output disabled.

US-010 owns admission and source policy using bounded test intent. US-013 owns
the production WebSocket control route and Android integration; it is not a
prerequisite for US-010, avoiding a circular dependency.

Implementation requirements:
- Add the bounded operator-intent DTO to the ESP32-to-Pico UART frame.
- Core 1 admits ESP32-routed operator intent into the clean command-admission
  boundary.
- Integrate normalized Xbox snapshots into Pico-owned intent mapping. The
  implementing story must define source ownership/takeover between Xbox and
  Android/Linux control clients; multiple connections must not imply shared drive
  authority.
- Owner selected neutral handoff on 2026-12-01: no preemption; the owner source
  releases or times out, Pico observes neutral, then a fresh post-release command
  may acquire ownership. Previously rejected contender intent is never replayed.
  Retain source-scoped operator stop and independent Pico-local fault/stale stop.
- Keep transport liveness separate from operator freshness. Use local monotonic
  receive age and per-source/session sequence fencing; unrelated MCU clocks and
  global cross-source sequence magnitudes cannot decide admission. Valid steady
  Xbox heartbeat frames remain acceptable with repeated input-state sequence.
- Pico owns stale-command stop behavior.
- Pico owns recover semantics.
- Pico owns final motor permission, but actuator output remains disabled in
  this step.
- ESP32 never decides whether motion is safe.
- The fixed-period control task owns the command-admission state machine and
  safe neutral/stale states.

Success checks:
- Fresh UART intent can update admitted drive targets in logs/status.
- Missing or stale ESP32 input causes Pico-side neutral/stop state.
- ESP32 reconnect does not resume motion without a fresh operator command.
- With motor output disabled, qualify Xbox pairing/reconnect, advancing frame
  counts during steady input, stale/disconnect handling, and source takeover;
  preserve the existing repeated-state heartbeat contract.
- No motor output is enabled.

## Step 7: Pico drivetrain logic and hardware-safe motor bring-up
Import drivetrain, encoder, PID, watchdog, and motor-output logic from the old
Pico C++ tree into the clean app in hardware-safe slices.

US-011 owns encoder feedback with motor output disabled. US-012 owns drivetrain
and motor enable, and depends on US-010, US-011 and the motor-disabled Android
path in US-013. The original step number does not put motion before Android
integration.

Implementation requirements:
- Reuse old Pico control logic only through the clean control-task boundary.
- Keep transport/protocol code outside the drivetrain and motor authority.
- Add encoder sampling before closed-loop motor writes.
- Add motor output only after neutral, stop, stale, and recover behavior are
  visible and verified.
- Keep first motion tests on a lifted or otherwise safe bench setup.

Success checks:
- Encoder readings are visible and stable before motor enable.
- Fresh admitted intent can update drive targets on a safe bench setup.
- Missing or stale ESP32 input causes Pico-side stop.
- Stop behavior is verified before live driving.
- Pico remains the only subsystem that writes motor output.

## Step 8: Android through ESP32 and gateway diagnostics
Move Android wireless control to the ESP32 gateway after the Pico clean control
path has proven motor-disabled command admission, and before motor bring-up.
US-013 qualifies this path without actuator output. US-014 separately adds
structured diagnostics; neither requires motion to demonstrate its outcome.

Implementation requirements:
- Android remains a WebSocket client.
- Android sends the same operator-intent semantics as the current protocol.
- ESP32 forwards only bounded command DTOs to Pico, not UI internals.
- Keep Android reconnect behavior: reconnect must not auto-resume robot motion.
- Add structured `/ws/stats` output for Android and Linux clients.
- Include gateway health and Pico-reported control status when available.
- Distinguish Linux log/status viewers from any client requesting control;
  viewers may coexist without acquiring Pico command-source ownership.
- Keep log and stats delivery best-effort and droppable under backpressure.
- Keep command heartbeat and controller transport independent from log broadcast
  work.
- A separate route on one server does not establish scheduling isolation. Bound
  outstanding telemetry work and sends, release client-registry locks before I/O,
  and measure control admission/timeout behavior under slow-reader/log load.
- Correlate acknowledgements to Pico results and the exact client session;
  gateway receipt or a successful WebSocket send is not Pico acceptance.

Success checks:
- Android can connect to ESP32 gateway.
- Android can send drive, stop, and recover intent through ESP32 to Pico.
- Pico remains the system that admits, rejects, times out, and executes motion.
- In US-013, admission and target/stop state are observed with motor output
  disabled; physical execution and stopping evidence belongs to US-012.
- Android or a Linux client can view stats while logs are active.
- Log flooding does not block command heartbeat.
- Stats continue across client reconnects.
- Gateway health remains visible through `/healthz`.

## Verification rules
- Documentation review: docs must distinguish current Pico WebSocket control
  from the target ESP32 gateway path.
- Ownership review: every step must preserve Pico motor and safety authority.
- ESP32 verification: build, multi-client WebSocket test, `/healthz`, client
  disconnect cleanup.
- Pico verification: UF2 flash, `/dev/ttyACM*` enumeration, `minicom`
  heartbeat logs, no-CYW43 startup.
- Integration verification: ESP32 heartbeat to Pico, Pico valid/stale/missing
  input handling, log backpressure check.
- Robot safety verification: motors disabled or lifted for first motion tests;
  stale-command stop verified before live driving.

## Defaults
- Use explicit routes and update owned bench tools with route replacements;
  retain compatibility only for a documented current dependency.
- Use one ESP32 HTTP/WebSocket server with multiple routes.
- Do not make Pico Wi-Fi/CYW43 part of the clean-start control firmware boot
  path.
- Do not put Bluetooth, HTTP, or WebSocket network responsibilities on Pico in
  the clean-start architecture.
- Treat logs and stats as best-effort.
- Treat command freshness and safety as Pico-owned.
