# ESP32–Pico Clean-Start Architecture Reassessment

Reviewed 2026-12-01 for US-008–US-014. This is planning research and a target
implementation baseline, not evidence that these capabilities run on the robot.
The existing Pico safety/control ownership is preserved. No firmware is changed.

## Primary Sources And Applicability

| Source inspected | Practice supported | Application and limit |
| --- | --- | --- |
| [ESP-IDF 6.1.1 HTTP server](https://docs.espressif.com/projects/esp-idf/en/v6.1.1/esp32/api-reference/protocols/esp_http_server.html) | HTTP server APIs need application-managed synchronization; queued work and WebSocket lifecycle callbacks have specific contracts. | Retain one server, but make callbacks short and bound queued telemetry. Multiple routes are not independent schedulers. |
| [ESP-IDF 6.1.1 WebSocket implementation](https://github.com/espressif/esp-idf/blob/v6.1.1/components/esp_http_server/src/httpd_ws.c) | `httpd_ws_send_frame_async` performs the send through the session send function; the name is not a guarantee of bounded nonblocking socket service. | Qualify slow-reader behavior and send timeouts. Do not retain a client-registry mutex across sends. |
| [ESP-IDF UART API](https://docs.espressif.com/projects/esp-idf/en/v6.1.1/esp32/api-reference/peripherals/uart.html) | Buffered writes can wait for ring-buffer space; UART errors and overflows need explicit handling. | One owner per UART, bounded producer admission and recovery; ring buffers alone do not prove bounded latency. |
| [FreeRTOS queue implementation/API](https://github.com/FreeRTOS/FreeRTOS-Kernel/blob/main/include/queue.h) | Queues copy items; zero block time and one-slot overwrite support distinct transfer policies. | Fixed-size DTOs; latest-value state is different from discrete stop/recover events. Use the project's installed kernel API, not an assumed upstream revision. |
| [FreeRTOS task API](https://github.com/FreeRTOS/FreeRTOS-Kernel/blob/main/include/task.h) | Periodic scheduling and core affinity are separate scheduling tools. | Pinned control/service tasks remain; affinity does not eliminate interrupt, memory or peripheral contention. |
| [Raspberry Pi SDK runtime documentation](https://www.raspberrypi.com/documentation/pico-sdk/runtime.html) and [USB stdio source](https://github.com/raspberrypi/pico-sdk/blob/master/src/rp2_common/pico_stdio_usb/stdio_usb.c) | USB stdio is a convenience driver with synchronization, connection and flush behavior. | Move runtime formatting/USB flushing off the control task; validate the installed SDK configuration. Boot diagnostics may precede the scheduler. |
| [PX4 architecture](https://docs.px4.io/v1.16/en/concept/architecture) and [PX4 v1.17 uORB](https://docs.px4.io/v1.17/en/middleware/uorb) | Modules communicate through messages; latest samples and queued events have different loss requirements. Blocking work is inappropriate in shared timing-sensitive execution. | Apply typed bounded handoff without importing PX4, uORB or a vehicle middleware framework. |
| [MAVLink serialization](https://mavlink.io/en/guide/serialization.html), [routing](https://mavlink.io/en/guide/routing.html), [heartbeat](https://mavlink.io/en/services/heartbeat.html) and [command protocol](https://mavlink.io/en/services/command.html) | Explicit wire identity, compatibility, integrity, routing, liveness and acknowledgement semantics. | Extend the small existing protocol with the same separation of concerns. CRC is corruption detection, not authentication; liveness is not drive authorization. No MAVLink dependency is proposed. |
| [ArduPilot telemetry logging](https://ardupilot.org/dev/docs/common-downloading-and-analyzing-data-logs-in-mission-planner.html) | Logging can share telemetry infrastructure but needs rate/bandwidth control. | A single link is viable with a scheduler and budget; separate physical links are a project tradeoff, not a universal best-practice mandate. |

Versioned vendor documentation is preferred for the installed ESP-IDF baseline.
Moving upstream sources inform patterns only; implementation must record installed
SDK/kernel identities. PX4 v1.16 architecture was accessible; v1.17 uORB was
checked for the more recent message-buffer guidance. This is targeted research,
not an exhaustive survey or a guarantee against future refactoring.

## Repository Findings And Pattern Decisions

| Finding | Located precedent | Decision |
| --- | --- | --- |
| The clean control task calls `LogLine`, takes `g_log_mutex` with `portMAX_DELAY`, then calls `printf`/`fflush`. | Pico `cpp/firmware/apps/pico_control_no_wifi/main.cpp` | **Replace** runtime control logging with nonblocking fixed-size records/snapshots drained by service work. The completed skeleton proof remains historical Done. |
| The generic mailbox spins until it acquires a lock; command/completion DTOs contain strings and optional heap-backed types. | Pico `cpp/include/robot/runtime/mailbox.hpp`, `transport_types.hpp` | **Adapt**, not wholesale reuse: static FreeRTOS transfer objects with bounded work and fixed-size enums/IDs. Do not carry the existing spinlock/string design into the deterministic path. |
| Controller parser returns vectors, and the old controller pipeline combines parsing with intent mapping. | Pico `cpp/include/robot/protocol/joystick_transport.hpp`, `control/controller_uart_pipeline.hpp` | **Adapt** bounded parsing on core 0; keep robot mapping, source selection and admission on core 1. |
| A bounded UART line queue already exists, but every broadcast allocates work and sends to clients while holding a mutex. | ESP32 `components/telemetry_bridge/telemetry_bridge.c`, `components/network/bridge_network.c` | **Extend** routes; **replace** unbounded application broadcast admission with a fixed outstanding-work cap and per-client drop/close policy. Release registry locks before I/O, protect against reused session/socket identities. |
| Xbox framing already has magic, version, type, length, CRC and a 100 ms repeated-state heartbeat. | ESP32 `components/controller_transport/controller_transport.c`; Pico joystick codec | **Extend** the envelope, keep existing snapshot bytes compatible and retain repeated state sequence numbers. Add transport/session identity separately; do not make a changed input sequence mandatory for valid steady input. |
| Old source fencing compares sequences globally and uses signed millisecond values. | Pico `cpp/src/control/drive_command_manager.cpp`, `controller_uart_pipeline.cpp` | **Adapt** ordering per source/session and wrap-safe local monotonic time. Cross-source sequence magnitudes and unrelated MCU clocks must not decide ownership/freshness. |
| Existing app has reconnect lifecycle, protocol DTOs and feature-local drive policy. | Android `core/transport/NavigationWebSocketApi.kt`, `core/protocol/navigation/NavigationProtocol.kt`, `feature/drivecontrol` | **Extend** endpoint/session routing and response correlation; keep gateway transport details out of UI/domain intent. |
| Drivetrain, encoder and watchdog interfaces already exist. | Pico `cpp/include/robot/hardware`, `cpp/src/control/drivetrain_controller.cpp` | **Reuse/adapt** behavior behind injected drivers. Do not import migrated network startup or synchronous logger dependencies with them. |

## Target Planning Baseline

1. **Hardware and links.** Retain two logical UART paths at the existing
   documented 115200 baud baseline: command/controller plus typed responses on
   the controller link; best-effort line logs on the log link. Code currently
   names ESP32 UART1 GPIO25/26, Pico UART1 GP4/5, and ESP32 UART2 GPIO16/17 for
   logs. These are configuration precedents, not a verified wiring map. Validate
   pin direction, common ground and logic levels immediately before device work.
   Adding the command return direction may need a wire; it is not assumed present.
   USB remains a local diagnostic sink. No automatic Pico UART stdio mirroring.
2. **Protocol ownership.** US-009 owns the envelope, bounded codec and scheduling
   contract; US-010 adds intent/source/admission payloads; US-013 maps WebSocket
   JSON and correlated Pico responses; US-014 adds presentation stats. Both MCU
   implementations share golden byte fixtures in the parent and test those exact
   bytes, rather than sharing platform-specific implementation code.
3. **Message classes.** Commands and control completions are typed frames on the
   command link. Log text is never parsed into control truth or acknowledgements.
   Low-rate typed status is distinct from best-effort text, even when both are
   presented on WebSocket. Unknown versions/types, bad CRCs and oversized payloads
   cannot advance a command lease. Extend v1 types without changing the existing
   Xbox snapshot layout; use an explicit new version for an incompatible layout.
4. **Transfer policy.** Latest drive/controller samples may coalesce. Stop,
   disconnect and session invalidation have reserved bounded delivery/state;
   recover and command results have explicit bounded queues and rejection on
   overflow. A later drive update cannot erase a pending stop. No silent loss of
   discrete control events; no retry of old drive intent after reconnect.
5. **Timing.** Preserve the 10 ms control-tick baseline as a target to verify,
   not a timing guarantee. Core 1 does bounded admission/control/encoder work,
   consumes fixed-size DTOs and publishes bounded snapshots. It does no transport
   parsing, USB/UART/socket I/O, formatting, heap allocation or unbounded waits.
   Log/status service work has bounded batches so core 0 still services ingress.
6. **Freshness.** Pico uses local monotonic receive time plus session/ordering
   validation. ESP32 uptime and Android wall-clock timestamps are diagnostic,
   not interchangeable clocks. Gateway heartbeat cannot refresh Android intent.
   A newly received valid steady Xbox snapshot heartbeat may refresh the
   controller lease even if its input-state sequence is unchanged. Gateway and
   Pico reset/session changes invalidate old queued intent and response routing.
7. **Source handoff — owner selected 2026-12-01.** No preemption. The current
   source releases or times out, Pico observes neutral, and the next source must
   provide fresh post-release intent before admission. Do not buffer a contender's
   earlier drive to execute after release. Existing source-scoped stop access is
   retained; Pico-local stale/fault stop is independent of source permissions.
   Viewer sessions never own control. Recover does not grant ownership or drive.
   A Pico-owned acquisition generation/token must fence delayed pre-release
   intent across gateway TX, UART parsing and inter-core queues. Local receive
   time alone cannot establish post-release intent. Old rejected drive cannot
   be rebound automatically to a new generation; US-010/013 freeze the exchange
   and test a frame delayed across the transition before implementation.
8. **WebSockets.** Retain one HTTP server and `/ws` compatibility, add logs,
   control and stats as adapters over separate application queues. Bound total
   sessions, messages, outstanding sends, send duration and memory. Do not claim
   control priority merely because the URL differs. Slow-reader tests must measure
   time to Pico admission and stale-stop, not just HTTP readiness. A failing slow
   reader is disconnected; Pico independently expires intent even if the server
   stalls. Client and server restarts cannot reuse an old completion session.
9. **Observability.** Control state is a typed Pico-owned snapshot, gateway state
   is gateway-owned, logs are lossy diagnostics. Include source identity, boot/
   session identity, local age and drop/error/deadline counters. Stats clients
   receive a bounded snapshot, not an ever-growing replay backlog. `/healthz`
   readiness is not proof of control availability, safety or physical stopping.
10. **Deployment scope.** Preserve the current local-network trust boundary.
    No public exposure, TLS/authentication system or ROS/DDS migration is added.
    A later remote-control product requires an explicit security design. CRC and
    session identifiers do not authenticate an operator.

At 115200 baud with 8N1, useful wire capacity is 11520 bytes/s per direction.
The existing 34-byte Xbox snapshot needs about 2.95 ms on the wire. This is a
calculation, not a latency measurement. US-009 must budget maximum frame length,
heartbeat cadence and bounded bursts before US-010 adds intent types. The
separate log link removes log bytes from that budget but not shared CPU, IRQ,
USB or network contention. Consolidation is a future option only if pin pressure
or measured reliability justifies it and its serialization/queue budget passes.

## Story Readiness And Next Gates

Seven initial implementation plans are requested without a separate refinement
pass. Each records implementation tasks, acceptance coverage, doubles, evidence
and a DAG. Definitions remain Draft: initial plans do not replace unresolved
acceptance/electrical/measurement decisions or the profile-specific Ready gates.
Motor-disabled integration precedes motor bring-up. No host checks or research
in this change qualify actual wiring, task timing, UART performance or stopping.

US-009 must freeze protocol bytes, frame and queue budgets in T002 before codec
implementation. US-010 must fix the explicit admission transition/lease table
and elapsed-time limits in T002; the owner's neutral-handoff choice is settled.
US-011 activates encoder pin/level/scale facts only at its dependent bench task.
US-012 requires measurable output/stop limits, safe workholding, a disconnect
path and watchdog/reset behavior before its motion gate. These are named gates,
not an inventory-wide prerequisite to host planning or unrelated stories.

Independent initial-plan checks also identified the legacy arm-after-first-stop
watchdog gap. US-012 now requires an isolated lifecycle/stop bootstrap, actual
arming success and a fail-closed output-enable interlock before connecting motor
energy. Already-idle stop acknowledgement does not perform that bootstrap in the
reuse candidate. Reset or arm failure closes permission; no unarmed powered trial
is planned. The MDD10A regeneration warning applies to the actual bench supply.

The [initial planning check record](../backlog/items/US-009-bounded-esp32-pico-transport/materials/planning-checks.md)
retains independent findings, root dispositions and the inspected/corrected safety
basis hashes. These checks do not represent formal passed Ready gates.
