---
name: plan-story
description: Turn a decision-complete AI robot story into a deterministic implementation plan and Ready story. Use for architecture analysis, task breakdown, tests, doubles, evidence, diagrams, physical gates, and readiness; do not implement tasks.
---
# Plan Story

Read the story, [workflow](../../../docs/backlog/workflow.md), nearest `AGENTS.md`,
the Consequential Decisions And Questions and Communication And Handoffs sections of the
[human-agent contract](../../../docs/operations/human-agent-working-contract.md),
and [planning checklist](references/planning-checklist.md). Inspect docs,
code/tests, Git, and analogues. Record `reuse`, `extend`, `adapt`, `replace`, or
`no precedent`; retain non-trivial analysis under `materials/`.
Follow the [subagent contract](../../../docs/operations/subagent-orchestration.md)
for delegated research and independent readiness review.

Resolve repository and precedent facts independently. When investigation
reveals an unresolved owner decision that materially affects architecture,
ownership, scope, evidence, safety, or cost, record it and pause only dependent
planning. Explain the situation, evidence, viable consequences,
recommendation, uncertainty, and readiness effect before a compact question
interaction. Use at most three tightly related decisions and persist every
answer and rationale in the plan before continuing.

Create `implementation-plan.md` and observable `TNNN` tasks with an acyclic DAG,
parallel safety, AC coverage, test mode, doubles, evidence, and physical gates.
Do not add bulk hardware qualification as a prerequisite. Leave registry
unknowns dormant unless a planned task depends on them; attach each activated
unknown to the first dependent task and define the smallest just-in-time owner
observation or measurement that resolves it. Use applicable manufacturer
ratings for planning when their scope and conditions are preserved; require
physical evidence only for the as-built fact the decision needs.
Check whether required capabilities belong to the selected/deployed application,
not merely another implementation in the repository. Identify critical runtime
smoke tests separately from host builds, particularly for dependency upgrades.
Prefer named red/green/refactor TDD for isolated behavioral changes; do not
require mechanical tests for prose or generated artifacts. Use a bounded retained spike only for a
genuine unknown; never silently promote prototype code. Render diagrams,
validate, perform the profile-specific Ready check, then mark Ready. Later material scope changes increment
`plan_version`; update the current plan directly. Use Git for editorial history
and preserve completed evidence unchanged.

Select policy-version-2 `review_profile`: `focused` for tiny, `delivery` for
normal single-subsystem work, `readiness-delivery` for cross-subsystem or
ownership-sensitive work, and `safety` for safety-control, future-autonomy,
hazardous, destructive, or irreversible work. Only the latter two profiles use
a fresh readiness reviewer. `safety` also requires a challenger and
`safety_basis_version` plus `safety_basis_path`; its recommendation is not
physical approval. Retain the challenge basis in that dedicated file so
unrelated plan changes do not invalidate it. Freeze the
binding review basis before delegation. The root adjudicates findings and may
apply one correction pass without automatic re-review.

Finish with a proportionate handoff summarizing the
selected approach, task graph, acceptance coverage, test strategy, evidence
levels, gates, residual uncertainty, and Ready decision. If no owner decision
was needed or remains, say so without asking for acknowledgment.
