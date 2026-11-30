# Subagent Orchestration Contract

## Authority Model

The root orchestrator owns human interaction, planning, delegation,
integration, approvals, lifecycle state, finding disposition, and loop
termination. A skill is a reusable procedure. A subagent is a temporary bounded
worker, reviewer, or challenger; it is not a durable persona or transfer of
authority.

Use a subagent only when isolated context, bounded parallel work, specialist
tools, write ownership, or independent judgment materially improves the result.
Keep small sequential work in the root. Subagents report only to the root and
cannot contact the owner, change lifecycle state, broaden scope, grant physical
approval, or create another reviewer.

## Delegation And Handoff

Every packet states `role`, `objective`, `authoritative_inputs`,
`binding_criteria`, `expected_output`, `context_source`, `write_scope`,
`exclusions`, `escalation_conditions`, and `completion_budget`. Independent
review and challenge use `context_source: none`; continuity work receives only
the context it needs.

During work, message the root only for missing authoritative input,
contradictory evidence, a new safety or irreversible consequence, a material
scope or ownership conflict, or a blocker. The final handoff states coverage,
evidence, outcome or recommendation, located findings, assumptions, residual
uncertainty, and next action.

## Shared-Workspace Write Containment

Reviewers and challengers are read-only. A writing worker receives an exact Git
repository and path allowlist. Only one writer may be active in a repository at
a time. Before spawn, the root retains a baseline under `temp/` covering Git
status, binary diff, untracked hashes, and every allowed or already-dirty path.
After handoff, it audits the complete repository state and accepts only
attributable in-scope changes. Never use destructive repository-wide recovery.

## Risk-Proportional Routing

Policy version 2 uses one story `review_profile`:

- `focused`: tiny work; root performs a same-context focused check.
- `delivery`: normal single-subsystem work; one independent delivery review.
- `readiness-delivery`: cross-subsystem, architectural, or ownership-sensitive
  work; one readiness and one delivery review.
- `safety`: safety-control, future-autonomy, hazardous, destructive, or
  irreversible work; readiness, safety challenge, and delivery review.

Soldering, cutting, drilling, fabrication, battery or energized wiring work,
and motion-producing operations use `safety`. The root may escalate a profile
with rationale but cannot lower a required profile.

Use one final review of the combined delivery by default. An earlier bounded
review must resolve a consequential uncertainty, with explicit boundaries;
carry its findings forward rather than duplicating the same review surface.
Routine packaging corrections and targeted rechecks remain root-owned.

Completed delivery records bind implementation/material inputs to the Git
snapshot containing the committed review, including submodule revisions pinned
there. Later unrelated changes do not invalidate historical delivery evidence.
Active/uncommitted delivery checks remain bound to the current workspace;
current definition/plan checks remain strict. Missing historical objects fail
validation rather than silently accepting current files.

## Bounded Review And Root Adjudication

Reviewers check a frozen `review_basis`: acceptance criteria, approved plan
decisions and non-goals, ownership constraints, explicit claim-to-evidence
requirements, applicable safety and approval rules, and the directly affected
regression surface. They recommend; the root decides.

A blocking candidate must demonstrate a binding acceptance failure, safety or
ownership violation, missing evidence for an explicit claim, contradiction
between implementation and canonical evidence, or a decision gap that makes
the work unsafe or indeterminate. Optional hardening, style, speculative risk,
dormant unknowns, and reviewer-invented artifacts are observations, not gates.

The root verifies every locator and records each finding as `accepted`,
`rejected`, or `deferred`, with rationale and verification evidence. Severity
alone never grants veto authority. Each gate allows one review and one
root-managed correction pass. The root closes ordinary fixes with targeted
inspection and tests; there is no automatic re-review.

A second independent review is permitted only for `material-safety-drift`,
`unresolved-evidence-conflict`, or `owner-request`. If one correction pass
cannot close an accepted blocker, record a concrete blocker, request a truly
consequential owner decision, or split new work into another story.
Review artifacts record `review_round` (one or two), `correction_passes` (zero
or one), and the exceptional trigger. Round one cannot claim an exception;
round two is invalid without one.

## Safety Challenge And Action Boundary

The challenger reviews the dedicated hash-bound file named by the plan's
`safety_basis_path` and `safety_basis_version`. It adversarially checks identity, energy and load paths,
reversibility, workholding, protection, tools and PPE, stop conditions,
recovery, and safer alternatives. Its recommendation is never permission.
Immediately before hazardous action, the root revalidates the accepted basis
and obtains the existing human approval. Rechallenge only after material
safety drift or contradictory safety evidence; unrelated plan changes do not
invalidate `safety_basis_version`.
