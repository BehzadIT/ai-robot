# Initial Planning Checks — 2026-12-01

## Basis And Limits

The root requested one fresh read-only independent planning check over all seven
initial definitions/plans and one fresh safety challenge over US-010/011/012/013.
Agents `planning_readiness_check` and `planning_safety_challenge` started without
conversation context and inspected the frozen current file basis. The initial
planning reviewer confirmed all 41 frozen dirty/untracked file hashes still
matched during its review. Both returned findings to the root and wrote no files.

These were bounded initial-plan checks, not seven formal passed Ready gates.
Definitions remain Draft because the owner requested initial implementation
planning without a separate refinement pass. No firmware changes, flash,
measurement, physical setup or motion qualification occurred. Planned red/green
commands are not reported as executed tests. No review supplies physical approval.

## Findings And Root Disposition

| Finding | Disposition | Correction and targeted root verification |
| --- | --- | --- |
| Delayed pre-release contender frame can look fresh on arrival after neutral. | Accepted. | US-010/013 require a Pico acquisition-generation fence, queue/cache invalidation across gateway/UART/inter-core transfer, and a delayed-frame regression case. Shared research, design decision and state-flow guidance agree. Exact wire exchange remains a T002/pre-Ready contract gate. |
| Arm-after-first-stop can leave first powered drive unprotected by watchdog. | Accepted; independently reported by both agents. | US-012 requires isolated lifecycle/stop bootstrap, actual arming success and a fail-closed output interlock before motor energy. Already-idle stop is explicitly insufficient; arm failure/reset cannot enable output. Root verified `RequestStop`, `StopCycle` and `EnsureWatchdog` in the reuse candidate. No unarmed powered exception is planned. |
| T004 mentioned real-device checks despite host-only metadata and a T005 physical gate. | Accepted. | All seven T004 bodies and machine-readable red/green actions now describe host fakes/builds only. Real pairing, UART, Android, reset and timing checks are in T005 and inherit its exact-device/setup/authority requirements. |
| MDD10A regenerative current affects the actual supply and stop/reversal setup. | Accepted as a dependent bench constraint. | US-012 plan/safety basis reference the existing curated manufacturer warning. No supply or regeneration protection is presumed qualified. |

The root applied one correction pass and checked the located source behavior,
plan metadata/body consistency, acceptance coverage, links, schema/DAG validation
and generated diagrams. A second review was not requested; ordinary correction
verification is root-owned. The original reviewer hashes below identify the
inspected basis, not approval of the corrected content.

## Safety Basis Identification

| Story | Inspected v1 SHA256 | Corrected initial v1 SHA256 |
| --- | --- | --- |
| US-010 | `720c8583d475b5b5b7c7aa86fa11be14a47bd42954afea3dcd8470daad8ebad1` | `feb67a3ad3de562389f191afff027928ff258c240cd5235deedc77d7e451b9ec` |
| US-011 | `4e7f597a7a4997e3fdeb6a8c0eecbf21cff9c9fb8769c4a8c243de0fe9954f2b` | `4e7f597a7a4997e3fdeb6a8c0eecbf21cff9c9fb8769c4a8c243de0fe9954f2b` |
| US-012 | `da98440421a1e574d0e5e324039767b56c63b57b0304036320ca40ff43bc3caf` | `7d750c4c5433af3413f00532ebb292d21e303df3e1dfe34b8082cc028c39c4b9` |
| US-013 | `56063e8aae10c769e2e9fc18ffc7638f0361bb72622fa0e2b3a2987761ef8b74` | `7eb7c8d7d8cd16dd8c5b5e2235e493b749ad5affd3f65994d11f124cd4212efb` |

No safety basis has passed a formal Ready challenge. The corrected initial v1
basis must be frozen and independently challenged for that gate when the remaining
decision-critical fields are settled; it is not represented as a current approval.

## Remaining Ready Gates

- US-009: concrete wire bytes, maximum frame/payload, queue depths and traffic/
  scheduling budget in the shared interface before codec implementation.
- US-010: explicit source transitions, acquisition token exchange, lease/timebase
  limits and stop/recover table; the owner's no-preemption neutral handoff is fixed.
- US-011: targeted pin/logic-level/scale facts activate at the dependent encoder
  tasks; do not make unrelated inventory a prerequisite to host work.
- US-012: measurable output/duration/feedback-fault/physical stop limits plus
  the watchdog interlock, actual power arrangement, restraint and disconnect gates.
- US-013: response/latency budgets and end-to-end acquisition/session correlation.
- US-008/014: finite application buffer/send budgets and the specified focused or
  independent Ready check appropriate to their review profiles.

See the [shared reassessment](../../../../operations/esp32-pico-architecture-reassessment.md)
for the inspected primary sources and [initial implementation plan](../implementation-plan.md)
for this story's task/evidence detail. These plans intentionally do not claim
that research eliminates the possibility of later architectural change.
