# US-011 Safety Basis — Version 1

Planning basis dated 2026-12-01; not physical approval or completed qualification.
This basis binds the target behavior below. Its unresolved fields block dependent
physical operations and a Ready claim, not independent host analysis.

## Bound Behavior And Ownership

Expose fixed-size left/right signed count, sample time, validity and derived speed with explicit units. Control owns sample interpretation; service only displays snapshots. Pin/channel identity, polarity, quadrature mode and counts per output revolution are explicit config. Retain motor-output-disabled composition; never link motor enable as a convenience for encoder testing.

## Identity, Energy And Load Paths

Resolve only activated encoder pin/logic-level facts before connecting/energizing inputs. The GP12/13 versus GP20/21 conflict and supply voltage remain open. No automatic 5 V connection to Pico GPIO. Confirm available instrument capability and a safe manual-movement setup before the dependent observation.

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

## Required Gates And Stop Conditions

Applicable exact-image control firmware authorization, safe setup and owner
physical approval occur immediately before the dependent action. First power
after wiring changes and first motor enable retain separate applicable gates.
Stop for unexpected movement/output, signal-level/wiring/identity mismatch, lost
stop/disconnect path, abnormal current/temperature, unexplained reset or a failed
acceptance budget. Do not repeat a hazardous failed case without understanding
its safety consequence and revalidating the basis.

## Progressive Facts And Unresolved Limits

T002 separates manufacturer/documented 64-count and nominal ratio assumptions from physical scale. T005 cannot pass until left/right as-built mapping and safe levels are known. Available multimeter/waveform tool capability is unresolved; request the smallest observation needed only when that test requires it. Other battery/workshop inventory does not block host work.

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
