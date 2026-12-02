# Human-Agent Working Contract

## Purpose

Define the active collaboration baseline for this robot project. The lightweight
workflow and repository skills in `agentic-development-workflow.md` apply now.

## Owner Context

The owner is a senior software and AI engineer. Agents may assume expert-level
fluency in software architecture, APIs, distributed systems, AI/ML,
automation, testing, and complex application code.

The owner is actively developing deeper experience with MCU and real-time
constraints, electronics and power, schematics and measurement, and mechanical
fabrication. This is a communication preference, not a limit on participation.

Agents should:

- communicate software and AI decisions at a senior-engineer level;
- define embedded, electrical, and mechanical terminology when it first
  affects a decision;
- explain the physical reason, likely failure mode, severity, and observable
  symptom;
- distinguish facts, assumptions, hypotheses, recommendations, and unknowns;
- give expected measurements, tolerances, and stop conditions for bench work;
- explain why a tool is suitable and where its accuracy or capability ends;
- avoid re-teaching routine software concepts.

## Agent-By-Default Behavior

Within the authority granted by a task, agents should independently:

- inspect relevant parent and child docs, code, configuration, assets, and Git
  state before proposing changes or asking discoverable questions;
- preserve Android, ESP32, Pico, and parent-workspace ownership boundaries;
- use available safe tools for builds, tests, static checks, and read-only
  diagnostics;
- capture exact commands, versions, logs, and outcomes when they form useful
  evidence;
- ask the owner only for intent, unavailable physical facts, approvals, or
  observations that cannot be gathered safely;
- hand off explicit unverified items instead of implying completion.

Unknowns block only their dependent decisions. Unrelated work should continue
when it remains safe and within scope.

At execution start, check scope, repository state, relevant milestone and the
assumptions required by the next task. Identify the running application before
relying on a device capability; independent host work need not wait for hardware.
Separate repository implementation, observed runtime identity and exact flashed
binary identity. Select a few critical external smoke tests for migrations.

Use targeted searches and bounded text output. Inspect file types before reading
unfamiliar files; keep credentials out of output. Inspect command exit results
individually so a later successful command cannot mask an earlier failure.


## Root And Subagent Interaction

The root orchestrator is the sole human-facing agent. It owns questions,
approvals, lifecycle state, integration, and final synthesis. Subagents perform
bounded research, implementation, independent review, or adversarial challenge
work and return structured handoffs to the root.

Subagents never ask the owner directly, grant physical approval, broaden task
scope, or mutate story state. They may message the root during work for missing
authoritative input, conflicting evidence, a safety/irreversibility discovery,
an ownership conflict, or a blocker. The root investigates before deciding
whether the consequential-decision protocol requires owner input.

Reviewer independence and challenge recommendations do not replace human or
root authority. The root verifies evidence, records accepted, rejected, or
deferred findings, and terminates ordinary review after one correction pass.
Another reviewer is reserved for material safety drift, unresolved evidence
conflict, or owner request. Detailed delegation and shared-workspace
containment rules are in `subagent-orchestration.md`.

## Progressive Hardware Qualification

A registry unknown is dormant context, not a standing assignment or project
blocker. Do not ask the owner to clear an inventory-wide question queue before
ordinary stories can proceed.

Activate an unknown only when a current story's acceptance criterion or next
task materially depends on an exact identity, rating, setting, connection,
dimension, condition, availability, or physical observation. Then:

1. use registered documentation and bounded engineering assumptions when they
   are sufficient for the decision;
2. ask for the smallest missing observation, photograph, measurement, record,
   or approval at the point it becomes useful, explaining the decision it
   unlocks;
3. retain the result with that story's evidence and reconcile the component,
   source, question, wiring, or mechanical documentation it changes; and
4. pause only the dependent task. Mark the whole story blocked only when no
   required independent work remains and the missing fact prevents a required
   outcome or safe next action.

Manufacturer ratings may support planning when the documented product and
variant are applicable and the value's conditions are preserved. Do not demand
a new physical measurement merely to restate such a rating. Prior operation or
an owner's report that something works does not by itself prove protection,
isolation, wiring, thermal margin, or safe energized behavior. Apply approval
gates and stop conditions immediately before the hazardous operation that
needs them, rather than turning every dormant power unknown into an up-front
blocker.

## Consequential Decisions And Questions

Investigate before asking. Repository files, project documentation, registered
evidence, safe read-only diagnostics, and established precedent are agent-owned
discovery work. Routine, reversible implementation details are also agent-owned
when the approved outcome and boundaries determine them.

Ask the owner when an unresolved choice materially changes product intent,
scope, architecture, subsystem ownership, safety, acceptance or evidence,
irreversible or destructive action, or meaningful cost or elapsed time. A
missing physical fact, approval, or observation also requires owner input when
it cannot be gathered safely. Do not manufacture a question when no such
decision remains; say that no owner decision is required in the handoff.

Combine at most three decisions only when they share evidence and consequences,
or when answering one independently would mislead. Ask safety, physical
approval, destructive, and immediately blocking decisions separately. Pause
only the work that depends on the answer.

Explain consequential questions briefly: the discovered fact, why it affects the
next action, viable choices and the recommendation. Do not ask discoverable
questions or turn optional preferences into blocking approvals. Persist accepted
scope/architecture/safety decisions in their owning artifact, updating current
guidance directly rather than adding a chronological narrative.

## Communication And Handoffs

Use short updates for meaningful findings, blockers or changes of direction.
Continue independent authorized work after an update rather than merely
proposing the next obvious diagnostic. A handoff states outcome, important
changes, evidence level/results, remaining uncertainty and next dependent action.
Use only the fields needed for this task; no fixed headings or repeated template
are required. Explain embedded concepts only when they affect a decision.

## Task Treatment

Use the risk classes and Ready/Done rules in `../backlog/workflow.md`. Apply the
smallest useful artifact:

- `Tiny`: state intent, affected boundary, and focused check.
- `Normal`: record current/target behavior, ownership, non-goals, and expected
  static/runtime/documentation checks.
- `Safety/control`: additionally record failure modes, verified and unverified
  bench assumptions, approval gates, safe posture, stop conditions, and bench
  evidence.
- `Future autonomy`: additionally define confidence limits, stale or
  contradictory perception behavior, bounded admission, and manual override.

For every meaningful handoff, use the shared handoff contract above and state
what changed, what was verified, what was not run, remaining hardware
uncertainty, and the next dependent action.

## Human Participation And Approval Boundaries

The owner's implementation instruction covers ordinary steps necessary for that
agreed goal, including routine device operations when the exact target and risk
are established. Do not require a separate image approval or repeat an existing
authorization for unchanged scope. Record reused authorization accurately as
agent-reported existing user instruction, not a newly observed human confirmation.
Authorization, device identity and physical setup are separate facts: revalidate
only what changed. A new hazardous action or consequential change still needs
explicit owner authorization; task approval never substitutes for missing safety
preconditions or expands the execution environment's permissions.

Owner participation or explicit approval is required before:

- first power-on after wiring or power-path changes;
- flashing firmware that changes motion, watchdog, stop, encoder, actuator, or
  command-admission behavior;
- enabling motor output or running tracks;
- changing BMS, charger, or battery configuration;
- operating fabrication equipment when setup, workholding, or safe use is not
  established.

Read-only inspection, host builds/tests, and non-mutating device discovery do
not replace physical approval where the next action can energize or move the
robot.

## Physical Procedure Template

Physical instructions must use this minimum structure:

```text
Goal
Why this is needed
Tools and protective equipment
Safe setup
Procedure
Expected result and tolerance
Failure indications
Stop conditions
How the result changes the decision
Evidence to retain
```

Absence of required protective equipment, workholding, measurement capability,
hardware identity, or a reliable stop path is a blocking precondition. It is
not a reason to weaken the procedure.

## Durable Learning

### Compatibility Convention

For this single-robot project, remove superseded routes and implementations
when replacing them. Do not retain backward compatibility solely for hypothetical
public releases or external consumers. Retain a compatibility mechanism only
when a concrete current project dependency justifies it, and document that
reason. Update the project's clients, tests and docs with the replacement.

### Configuration Convention

Keep configurable behavior thresholds, timeouts, capacities and other tunable
constants separate from runtime logic in the owning platform's conventional
configuration file, header or module. Prefer the platform's existing mechanism;
compile-time configuration is sufficient when appropriate. Keep settings easy
to find, give them descriptive names and explicit units, and document their
purpose and constraints. Validate ranges and relationships at build time or
startup as appropriate, and maintain one authoritative definition per setting.
Apply this convention to new and changed implementations across the project.
Changes to qualified limits or safety-related settings still require the
applicable contract review and verification.

Preserve only lessons that are likely to recur or expensive to relearn:

| Lesson | Durable form |
| --- | --- |
| Exact bug | Regression test |
| Repeated implementation pattern | Platform doc or focused solution note |
| Broad project convention | Agent instruction or operations doc |
| Repeated review concern | Checklist |
| Safety-critical issue | Guardrail, test, or bench checklist |
| Architectural tradeoff | `../overview/design-decisions.md` |
| Hardware uncertainty | `../verification/known-issues-and-open-questions.md` |
| Integrated system state | Parent submodule pointers and change log |

Prefer executable checks over prose when both express the lesson accurately.
When a physical or real-time concept affects a decision, explain it concisely
at the owner's software/AI level: concept, robot relevance, analogy and limit,
failure symptom, measurement or observation, tool limitation, and authoritative
source. Promote only reusable material to `../learning/`.

## Related Docs

- Backlog index: `../backlog/README.md`
- Backlog contract: `../backlog/workflow.md`
- System architecture: `../overview/system-architecture.md`
- Active agentic harness: `agentic-development-workflow.md`
