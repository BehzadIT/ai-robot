# US-012 Safety Basis — Version 1

Planning basis dated 2026-12-01; not physical approval or completed qualification.
This basis binds the target behavior below. Its unresolved fields block dependent
physical operations and a Ready claim, not independent host analysis.

## Bound Behavior And Ownership

US-010, US-011 and motor-disabled US-013 must be Done before this story starts. Core 1 owns output permission and hardware writes; motor HAL exposes neutral/init/write/disable behind the existing driver seam. Configure explicit track polarity, PWM limits, ramp/reversal constraints, feedback validity handling and stop completion before enable. Stale input uses admission/control timing, never a four-second watchdog fallback. Watchdog feeding requires completed control progress; service logs cannot feed it. Reset/boot must leave qualified electrical neutral and require fresh intent.

## Identity, Energy And Load Paths

A secured lifted/restrained robot, verified disconnect reachable outside the tracks, qualified power/driver connections and suitable observation tools are mandatory. No ground driving. Revalidate exact firmware, mechanical load path, wiring and authorization immediately before output enable. Dangerous watchdog fault injection waits for a verified independent disconnect and neutral reset behavior.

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

## Required Gates And Stop Conditions

Applicable exact-image control firmware authorization, safe setup and owner
physical approval occur immediately before the dependent action. First power
after wiring changes and first motor enable retain separate applicable gates.
Stop for unexpected movement/output, signal-level/wiring/identity mismatch, lost
stop/disconnect path, abnormal current/temperature, unexplained reset or a failed
acceptance budget. Do not repeat a hazardous failed case without understanding
its safety consequence and revalidating the basis.

## Progressive Facts And Unresolved Limits

Not decision-complete for motion: T002 must settle measurable maximum bench output, stop-time/distance tolerance, duration/load envelope and feedback-fault response against hardware sources and owner intent. Power protection, driver mode and workholding activate only at their dependent bench gate. No assumed fuse/disconnect, brake behavior or fabricated calibration.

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
