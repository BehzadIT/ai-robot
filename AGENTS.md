# AGENTS.md

## Purpose
This repository is the integration workspace for the AI robot system.

It provides shared project context for agents and humans working across the
Android operator app, ESP32 platform firmware, Pico control firmware, and
system documentation.

## Repository Layout
- `docs/`: canonical shared robot documentation.
- `robot-android-app/`: Android operator app submodule.
- `robot-esp32-platform/`: ESP32 platform firmware submodule.
- `robot-pico-platform/`: Pico firmware and real-time control submodule.

The platform directories are independent Git repositories with separate release
cycles. The parent repository records integrated system snapshots and shared
context; it does not replace the child repositories.

## Read First
Read `docs/overview/project-summary.md`, the relevant architecture sections in
`docs/overview/system-architecture.md`, and
`docs/operations/human-agent-working-contract.md`. Check Git state and the
nearest platform `AGENTS.md`; retain this context rather than re-reading it
unchanged each turn.

Load additional references only when the task depends on them:
- Story work: story/plan, `docs/backlog/workflow.md`, applicable repository skill.
- Device/tooling work: `docs/operations/agentic-toolchain.md` and owning platform docs.
- Protocol changes: relevant `docs/interfaces/` contracts.
- Physical work/purchases: component/tool registries, wiring, relevant questions
  and existing evidence. Unknowns block only dependent actions.
- Delegation/review: `docs/operations/subagent-orchestration.md`.
- Component curation: component documentation contract and registry.
Use `docs/README.md` as the map for other references. Repository capabilities
are not proof of deployed firmware or installed wiring.

## Ownership Boundaries
- Android owns operator UI, app state, and client transport lifecycle.
- Pico owns real-time control, safety behavior, motor authority, encoders, and
  timing-sensitive hardware interaction.
- ESP32 owns telemetry bridging, controller-input transport, controller
  connectivity, normalization, diagnostics, platform support, and target
  wireless gateway responsibilities; it does not own motor control, safety
  control, or timing-sensitive logic.
- Shared docs own architecture, protocol, hardware, verification, and known
  cross-project decisions.

Do not move control or safety ownership between subsystems unless the relevant
architecture docs are intentionally updated in the same change.

## Git and Submodule Rules
- Commit platform code changes inside the relevant submodule.
- Commit parent-level docs, context, and submodule pointer updates in this repo.
- Update the parent submodule pointer only when recording a new integrated
  system state.
- Do not assume all child repositories are released together.
- Preserve unrelated dirty work in child repositories.

## Temporary Workspace
- Use the parent repo `temp/` directory for Work In Progress material and
  short-lived artifacts.
- Put scratch plans, copied logs, investigation notes, one-off temp scripts,
  generated snippets, command output captures, and experiments in `temp/`.
- `temp/` is intentionally excluded from Git. Do not place canonical
  documentation, source code, release artifacts, or durable decisions there.
- When temporary work becomes durable project knowledge, move the relevant
  result into `docs/`, the appropriate child repo docs, or code comments before
  committing.
- Prefer `temp/` over ad hoc scratch files in the repo root or canonical docs
  tree. Build directories are disposable: retain source/configuration identities,
  commands, useful logs and image hashes, not copied build trees. Preserve
  unrelated scratch; honor an explicit task-specific workspace preference.

## Agent Working Rules
- Treat `docs/` as the source of truth for project-wide context.
- Keep parent docs focused on system behavior, subsystem boundaries, protocols,
  hardware, operations, and verification.
- Put platform implementation details in the relevant child repo's `docs/`
  directory.
- Keep `AGENTS.md` files short and navigational; put durable technical detail in
  docs or code comments.
- When changing protocols, wiring, safety behavior, or subsystem boundaries,
  update the shared docs together with the platform change.
- Before proposing physical work or new purchases, consult the component and
  tool registries. Treat unknown availability, condition, identity, accuracy,
  accessories, PPE, or workholding as unresolved rather than assumed.
- Retain physical observations in a new append-only evidence bundle. Do not
  rewrite old evidence to describe a later hardware or software state.
- Before non-trivial edits, state the subsystem boundary being preserved or
  changed, the implementation pattern being used, and the engineering reason.
- Keep the root orchestrator human-facing. Use fresh subagents for required
  independent review and bounded workers only under the repository delegation,
  handoff, and shared-workspace containment contract.
- Use stable story files and the lifecycle in `docs/backlog/workflow.md` for
  backlog work. Refinement produces a decision-complete Draft definition;
  planning produces Ready. Testing and evidence occur during In Progress and
  gate Done.
- Use Mermaid with explicit `layout: elk` when an important structure, flow,
  state, timing sequence, wiring relationship, or dependency is materially
  clearer visually.
- Use repository skills in `.agents/skills/` for story refinement, planning,
  execution, review, component-source curation, and decision-relevant embedded
  mentoring.
