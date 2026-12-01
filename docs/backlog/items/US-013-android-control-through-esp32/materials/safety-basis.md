# US-013 Safety Basis — Version 1

Planning basis dated 2026-12-01; not physical approval or completed qualification.
This basis binds the target behavior below. Its unresolved fields block dependent
physical operations and a Ready claim, not independent host analysis.

## Bound Behavior And Ownership

Android continues sending compact drive/stop/recover intent. ESP32 assigns an opaque connection/session identity and translates validated bounded JSON to US-010 intent DTOs; it cannot acknowledge Pico acceptance before receiving the correlated Pico result. Preserve sequence and response semantics through a bounded pending-request map keyed by gateway boot, connection session and request sequence. Socket FD reuse/reboot cannot route an old completion to a new client. On timeout, report unknown/unavailable outcome rather than success, and never retry old drive. Disconnect invalidates pending requests and sends reserved source-loss state; Pico independently expires intent.

## Identity, Energy And Load Paths

Identify exact Android app/gateway/Pico images and isolated motor supply. Pico admission firmware changes require the applicable explicit authorization. USB/logging readiness is not a substitute for observing the Pico admission result.

Record exact boards/images/config and the actual power/logic/motor energy paths
before device work. For US-010/011/013, motor output remains disabled and motor
supply isolated; for US-012 only the explicitly approved constrained-output gate
may energize motion. USB/logic power is not proof of isolated motor power.

## Failure And Recovery Basis

Loss/staleness, reset, invalid frames, overflow, source conflict and diagnostic
backpressure cannot restore old drive. Pico controls neutral/fault/recover and
watchdog progress. No command/USB/network service is a physical emergency stop.
Use a reachable verified disconnect for motion cases; confirm reset output state
before watchdog/stall injection. Recover requires fresh intent before movement.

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

## Required Gates And Stop Conditions

Applicable exact-image control firmware authorization, safe setup and owner
physical approval occur immediately before the dependent action. First power
after wiring changes and first motor enable retain separate applicable gates.
Stop for unexpected movement/output, signal-level/wiring/identity mismatch, lost
stop/disconnect path, abnormal current/temperature, unexplained reset or a failed
acceptance budget. Do not repeat a hazardous failed case without understanding
its safety consequence and revalidating the basis.

## Progressive Facts And Unresolved Limits

The neutral-handoff policy is settled in US-010. T002 must freeze response timeout/error mapping and latency acceptance against that story lease table. Retain the current local-network trust scope; source/session tokens and CRC do not authenticate an operator. Public exposure needs a separate security decision.

Tools, PPE, instrument accuracy and workholding are not assumed. No purchase or
energized work is authorized. Resolve only the smallest fact for the first
required dependent test and retain it in a new append-only evidence bundle.

## Safer Staging And Evidence

Host fake clock/encoder/driver checks precede isolated device checks; encoder
feedback and motor-disabled Android integration precede motor bring-up. No ground
motion is included. Retain explicit setup, exact images, authorization provenance,
normal/fault observations and measurement limitations. Host results cannot replace
electrical, bench or motion evidence. An independent challenge must review this
exact basis before the safety Ready gate; implementation changes that materially
alter it require a new basis version and challenge under the workflow.
