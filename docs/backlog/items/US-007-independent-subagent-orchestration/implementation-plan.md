---
story_id: US-007
plan_version: 10
updated: "2026-11-22"
tasks:
  - id: T001
    title: Establish manager and role contracts
    status: done
    depends_on: []
    parallel_safe: false
    repositories: [parent]
    subsystems: [agent-workflow, agent-skills]
    acceptance: [AC-001]
    test_mode: static-only
    evidence_levels: [static]
    test_support: []
    static_check: {method: Inspect canonical orchestration and worker contracts.}
  - id: T002
    title: Implement policy-v2 artifact and lifecycle validation
    status: done
    depends_on: [T001]
    parallel_safe: false
    repositories: [parent]
    subsystems: [backlog, validation]
    acceptance: [AC-002, AC-003, AC-004, AC-005]
    test_mode: tdd
    evidence_levels: [static, host]
    test_support: [{kind: fixture, seam: temporary story dossier, purpose: exercise profile routing and bounded review artifacts, limitation: does not prove model judgment}]
    red: {test: Policy-v1 fixtures fail against policy-v2 routing and disposition rules., expected_failure: Old universal readiness and verdict semantics disagree with the new interface., command: "python3 -m unittest tools.docs.tests.test_validate_backlog.BacklogValidationTests.test_review_policy_gates"}
    green: {implementation: Update schemas, templates, validator, and matrix fixtures., command: "python3 -m unittest tools.docs.tests.test_validate_backlog"}
    refactor_boundary: Keep deterministic validation separate from semantic judgment.
  - id: T003
    title: Reconcile active skills and operating documentation
    status: done
    depends_on: [T002]
    parallel_safe: false
    repositories: [parent]
    subsystems: [agent-skills, operations]
    acceptance: [AC-001, AC-002, AC-003, AC-004, AC-005, AC-007]
    test_mode: static-only
    evidence_levels: [static]
    test_support: []
    static_check: {method: Search active sources for contradictory policy-v1 gates and validate every changed skill.}
  - id: T004
    title: Run bounded behavioral scenarios and integrated checks
    status: done
    depends_on: [T002, T003]
    parallel_safe: false
    repositories: [parent]
    subsystems: [verification, documentation]
    acceptance: [AC-004, AC-005, AC-006, AC-007]
    test_mode: spike
    evidence_levels: [static, host]
    test_support: [{kind: fixture, seam: retained scenario packets, purpose: distinguish true blockers from reviewer overreach, limitation: model behavior is nondeterministic}]
    spike:
      question: Does policy v2 preserve genuine gates while terminating non-binding review loops?
      bounded_scope: Evaluate the predefined scenarios once against observable routing, recommendation, root disposition, and stop behavior.
      success_condition: Genuine acceptance, ownership, evidence, safety, and containment failures block; optional or invented requirements do not.
      failure_action: Correct the narrow contract and rerun only the failed case plus one adjacent regression case.
      retained_output: docs/backlog/items/US-007-independent-subagent-orchestration/materials/forward-test-report.md
---
# US-007 Implementation Plan

## Architecture And Boundaries
Extend the existing parent-workspace lifecycle with an OpenAI-style manager
pattern. The root remains the only owner-facing controller; skills are
procedures and subagents are bounded capabilities. No platform or physical
behavior changes.

## Pattern Analysis
Extend the existing lifecycle skills and validator. Adapt manager orchestration
and bounded evaluator practices; replace the recursive policy-v1 gate.

## Change Map
The orchestration contract owns semantics. Workflow and skills route work;
schemas, templates, and the validator enforce the durable interface; US-007
materials retain the behavioral evidence and retrospective.

## Diagram Index
[Orchestration sequence](diagrams/orchestration-sequence.svg) shows root-only
interaction, conditional reviewers, root adjudication, and exceptional review.

## Test Strategy And Doubles
Filesystem story fixtures exercise deterministic gates. Retained scenario
packets exercise behavioral routing but cannot prove general model judgment.

## Task Graph
`T001 --> T002 --> T003 --> T004`, with T003 beginning after the validated
artifact interface exists.

## Detailed Tasks
Implement policy v2 as one migration: canonical contract, story and plan,
workflow and skills, artifact schema and templates, validator and tests,
diagram and behavioral evidence, then one delivery review. Historical policy-v1
records remain evidence but cannot act as active gates.

## Physical Gates
None. This story performs no device, bench, fabrication, energized, or motion
operation.

## Traceability
Task frontmatter maps all acceptance criteria. Deterministic checks cover the
artifact contract; T004 covers review sensitivity and loop termination.

## Verification
Use filesystem fixtures for deterministic routing, provenance, disposition,
freshness, and exception rules. Use bounded behavioral cases for reviewer
sensitivity and termination. Run skill validation, backlog tests, live
validation, repository-wide contradiction search, and diagram freshness.

## Plan Change Log
- v1-v7: Developed the initial universal-review model through repeated
  readiness findings.
- v8: Removed recursive evaluator requirements from forward testing.
- v9: Replaced policy v1 coherently with risk-proportional profiles, advisory
  reviewers, root adjudication, one correction pass, and explicit re-review
  exceptions after the session exposed an unbounded feedback loop.
- v10: Reconciled active skill ownership, profile-specific Ready checks,
  profile escalation validation, hash-bound safety basis, delivery-before-Done
  ordering, and auditable review/correction limits after consistency audit.
