---
id: US-007
title: Independent Subagent Orchestration And Review
status: done
priority: high
risk_class: normal
review_policy_version: 2
review_profile: delivery
owner: parent-workspace
created: "2026-11-20"
updated: "2026-11-22"
completed: "2026-11-22"
dependencies: [{id: US-004, kind: blocks}, {id: US-005, kind: blocks}]
references: [docs/operations/agentic-development-workflow.md, docs/operations/human-agent-working-contract.md, docs/operations/subagent-orchestration.md]
diagrams: [{path: diagrams/orchestration-sequence.mmd, kind: sequence}]
evidence: [materials/session-review-loop-retrospective.md, materials/forward-test-evidence.md, materials/forward-test-report.md, reviews/delivery.md]
---
# US-007: Independent Subagent Orchestration And Review

## User Story
As the robot owner, I want the root orchestrator to delegate bounded work and
independent judgment without surrendering human interaction or lifecycle
authority, so specialist context improves quality without creating recursive
process or unsafe approval paths.

## Current And Target Behavior
The workspace has lifecycle skills and an unfinished policy-v1 implementation.
This session demonstrated that universal readiness review, reviewer vetoes,
broad freshness hashes, and mandatory re-review can amplify small findings into
an unbounded evaluator loop.

The target is one coherent manager workflow. Skills remain procedures;
temporary subagents perform bounded work, independent review, or safety
challenge; the root owns owner contact, integration, finding disposition,
approvals, lifecycle state, and termination. Review depth is proportional to
risk and ordinary corrections do not automatically trigger another reviewer.

## Boundaries And Non-Goals
- Parent-workspace workflow, skills, schemas, validators, tests, diagrams, and
  operations documentation are in scope.
- Android, ESP32, Pico, protocols, motor control, wiring, and physical hardware
  behavior do not change.
- The repository does not create persistent platform personas.
- Subagents do not contact the owner, grant approval, or mutate lifecycle state.
- Review is not required merely to exhaust optional improvements.

## Acceptance Criteria
- **AC-001:** One canonical manager contract distinguishes skills, bounded
  workers, advisers, challengers, and root authority, including context,
  packets, intermediate escalation, handoff, and shared-workspace containment.
- **AC-002:** Policy v2 routes `focused`, `delivery`, `readiness-delivery`, and
  `safety` profiles consistently across workflow, skills, templates, schemas,
  validation, and story guidance.
- **AC-003:** Reviewers evaluate a frozen binding basis and return advisory
  recommendations; the root records accepted, rejected, or deferred findings
  with rationale and verification evidence.
- **AC-004:** Each gate permits one review and one root-managed correction pass;
  another review is permitted only for material safety drift, unresolved
  evidence conflict, or owner request.
- **AC-005:** Safety challenge remains mandatory for hazardous, destructive, or
  irreversible work, is never human approval, and is repeated only after
  material safety drift or contradictory safety evidence.
- **AC-006:** Deterministic tests and behavioral scenarios catch genuine
  acceptance, ownership, evidence, safety, routing, and write-containment
  failures while non-binding reviewer suggestions remain non-blocking.
- **AC-007:** The session failure is retained as a retrospective and all active
  policy documents are reconciled in one migration without policy-v1 gates.

## Decisions And Semantics
- Policy v2 profiles are `focused`, `delivery`, `readiness-delivery`, and
  `safety`. Normal single-subsystem work defaults to `delivery`; cross-subsystem
  or ownership-sensitive work uses `readiness-delivery`; safety-control,
  future-autonomy, hazardous, destructive, and irreversible work uses `safety`.
- Soldering, cutting, drilling, fabrication, battery or energized wiring work,
  and motion-producing operations are safety-profile operations.
- A blocking candidate must locate a binding acceptance, ownership, safety,
  evidence, contradiction, or decision rule. Optional hardening, polish,
  speculative risks, and dormant unknowns are observations.
- Reviewer recommendations are `proceed`, `changes-recommended`, or
  `do-not-proceed`. They do not change lifecycle state.
- Root dispositions are `accepted`, `rejected`, or `deferred`. Severity alone
  has no veto authority.
- Readiness is checked only at the Ready transition. Delivery covers the final
  implementation and evidence. Safety currency follows `safety_basis_version`.
- Fresh context is an orchestrator attestation recorded by delegation ID and
  `context_source: none`; repository validation cannot prove model isolation.

## Verification And Evidence
Host/static evidence is sufficient because this story changes only repository
process and tooling. The retained forward tests are behavioral evaluations, not
claims of deterministic model quality. Historical policy-v1 review material is
kept under review history or explicitly labeled historical.
