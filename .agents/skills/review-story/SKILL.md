---
name: review-story
description: Review an AI robot story for readiness or review its implementation and evidence for completion. Use for substantive review of requirements, diffs, protocols, control behavior, electronics, mechanics, safety, documentation, or Done claims; do not mutate or post feedback unless requested.
---

# Review Story

Review against the story, [`docs/backlog/workflow.md`](../../../docs/backlog/workflow.md),
system ownership boundaries, the Consequential Decisions And Questions and Communication And Handoffs
sections of the
[human-agent contract](../../../docs/operations/human-agent-working-contract.md),
the [subagent contract](../../../docs/operations/subagent-orchestration.md), and
the actual changed files and evidence. Select and read the applicable
[reviewer contract](references/reviewer-contracts.md). Lead with actionable
findings rather than a walkthrough.

## Select The Review

- **Readiness:** review definition and plan separately: outcome, current/target separation, ownership, dependencies,
  non-goals, risk, questions, acceptance, evidence depth, approvals, learning,
  diagram usefulness, pattern decision, task DAG, AC coverage, test modes,
  doubles and limitations, evidence depth, and physical gates.
- **Delivery:** requirement fit, correctness, regression risk, tests, runtime or
  physical evidence, documentation agreement, and honest claim level.

Select only relevant lenses:

- software architecture and maintainability;
- protocol compatibility, framing, freshness, and recovery;
- real-time control, motor authority, watchdog, stop, and degraded behavior;
- electrical identity, ratings, protection, measurement topology, and wiring;
- mechanical fit, load path, tolerance, fastening, workholding, and fabrication;
- safety gates, stop conditions, and evidence integrity;
- documentation, diagrams, and decision-relevant learning.

Policy-version-2 uses the story's review profile. `delivery` uses delivery only;
`readiness-delivery` uses readiness and delivery; `safety` adds the separate
challenger. Give reviewers the frozen binding basis and raw artifacts—not
implementer conclusions. Reviewers are read-only advisers; the root verifies,
disposes, and persists findings.

Order findings by severity and cite binding rules plus files, lines, concrete
code paths, physical principles, or missing evidence. Separate demonstrated
defects from observations and uncertainty. Do not invent requirements or make
optional hardening a gate. Use the contract's contextual decision request only
when review exposes a consequential owner choice; findings do not become
preference questions merely because they need correction.

Do not report a dormant registry or hardware unknown as a readiness defect or
delivery blocker unless a claimed outcome, implemented decision, or next
required operation depends on it. When it does, identify the exact dependency
and minimum evidence needed. Review physical gates at the hazardous operation,
not as a demand for inventory-wide qualification.

Never infer device or bench qualification from builds or agent reports. Finish
with a `proceed`, `changes-recommended`, or `do-not-proceed` recommendation,
evidence reviewed, affected boundary, findings, residual limitations, and next
phase. The root owns dispositions and lifecycle state.
