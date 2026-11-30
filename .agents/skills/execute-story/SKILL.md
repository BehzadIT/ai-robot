---
name: execute-story
description: Implement a Ready AI robot backlog story through code, documentation, tests, device work, and evidence until it is Done or honestly Blocked. Use when executing a specific US-NNN story; preserve platform ownership and physical approval gates.
---

# Execute Story

Read the story, its `implementation-plan.md`, [`docs/backlog/workflow.md`](../../../docs/backlog/workflow.md),
the Consequential Decisions And Questions and Communication And Handoffs sections of the
[human-agent contract](../../../docs/operations/human-agent-working-contract.md),
the [subagent contract](../../../docs/operations/subagent-orchestration.md), and
the nearest platform `AGENTS.md` before editing.

## Start

- Confirm status is Ready and every `blocks` dependency is Done.
- State the subsystem boundary, implementation pattern, engineering reason, and
  evidence level required by the claims.
- Change status to In Progress and regenerate the backlog index.
- Check scope assumptions and the relevant implementation milestone. Identify
  deployed runtime before relying on device functionality; continue independent
  host work while hardware facts remain unresolved.
- Reuse existing authorization for ordinary in-scope steps under the human-agent
  contract. Ask before hazardous operations or consequential scope/risk changes;
  exact-device and physical preconditions remain separate requirements.

## Execute And Verify

- Edit only the owning parent or child repository; update shared docs with any
  protocol, wiring, safety, or ownership change.
- Execute the task DAG and update task status honestly. Work in small observable slices. Use the repository-owned platform command or
  `tools/robot.py` scenario when available.
- Delegate only bounded, non-overlapping tasks using the
  [worker contract](references/delegated-worker.md). The root snapshots dirty
  state, serializes writers per Git repository, audits every returned diff, and
  alone owns shared artifacts, integration, lifecycle state, and owner contact.
- Distinguish static/host, runtime, connected-device, bench/HIL, and ground
  motion evidence. A lower level never qualifies a higher-level claim.
- Explain unfamiliar embedded concepts briefly when they affect a choice:
  physical reason, failure symptom, expected observation, tool limits, and
  authoritative source.
- Retain physical observations in a new append-only evidence bundle. Link
  evidence from the story instead of pasting large logs.
- Ignore dormant registry unknowns that cannot change the current task. When a
  task first depends on an unavailable identity, measurement, setting, fit, or
  condition, ask the owner just in time for the smallest useful observation and
  state the decision it unlocks. Reconcile the result into story evidence and
  shared component, wiring, or mechanical documentation.
- Use applicable documented ratings without demanding redundant measurement,
  while preserving variant and operating conditions. Do not treat prior
  operation as proof of protection, isolation, thermal margin, or safe
  energized behavior.
- Continue routine implementation decisions within the approved plan. If a
  discovery materially changes scope, architecture, ownership, safety,
  acceptance evidence, destructive action, or cost, record the pending decision
  and pause only dependent work. Use the contract's contextual decision request
  before asking; persist the answer and reconcile the plan before resuming.

## Finish

Run focused checks during implementation, then one coherent final validation
pass that proves completion claims. Reuse valid results when their inputs have
not changed; repeat only for relevant changes, failures or unresolved uncertainty.
Inspect their full results,
and review the acceptance criteria. Obtain and adjudicate any required delivery
review while the story remains In Progress; apply at most one correction pass
and rerun targeted checks. Change the story directly from In Progress to Done
only after that gate and all required evidence are complete. Otherwise leave it
In Progress with explicit unverified work. A dependent task may be blocked while other work
continues; mark the whole story Blocked only when the activated fact prevents
all remaining required paths, with the blocker owner and unblock condition.
Regenerate and validate the backlog index.

For policy-version-2 `delivery`, `readiness-delivery`, and `safety` profiles,
obtain one fresh read-only delivery review before the Done transition from the frozen requirements, raw
diff, checks, documentation, and evidence. The root verifies locators, records
accepted/rejected/deferred dispositions, and closes accepted findings with one
targeted correction pass and fresh checks. Do not automatically re-review.
Another review is allowed only for material safety drift, unresolved evidence
conflict, or owner request. Re-run a safety challenger only after material
safety drift or contradictory safety evidence.

Keep the story front door current: scope, acceptance status, decisions and
evidence links. Keep raw observations in evidence, not progress appendices.
Use a proportionate handoff to distinguish implemented, verified,
unverified, blocked, and remaining work; name the preserved boundary, evidence
level, owner decisions or approvals, and next dependent action.
