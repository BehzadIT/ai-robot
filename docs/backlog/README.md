# Product Backlog

This is the human and agent front door. Add an idea by copying the
[story definition template](templates/story/README.md) into a new
`items/US-NNN-slug/` directory. Then use `refine-story`, `plan-story`,
`execute-story`, and `review-story` in that order as needed. The precise gates,
examples, and file ownership rules are in [workflow.md](workflow.md).

![Draft to Done lifecycle](diagrams/story-lifecycle.svg)

Common requests: `Refine US-NNN interactively`; `Plan US-NNN`; `Execute
US-NNN`; `Review US-NNN for readiness`.

Only the section between the markers below is generated. Edit the rest normally.

<!-- BEGIN GENERATED STORY INDEX -->
### Draft

| ID | Title | Priority | Dependencies |
| --- | --- | --- | --- |
| `US-009` | [Bounded ESP32–Pico Heartbeat And Status Transport](items/US-009-bounded-esp32-pico-transport/README.md) | high | US-008 (blocks), US-003 (informs) |
| `US-010` | [Pico Command Admission And Source Ownership Without Motor Output](items/US-010-pico-command-admission-source-ownership/README.md) | high | US-009 (blocks), US-003 (informs) |
| `US-011` | [Clean Pico Encoder Feedback](items/US-011-clean-pico-encoder-feedback/README.md) | high | US-003 (informs), US-010 (informs) |
| `US-012` | [Safe Clean Pico Drivetrain Control](items/US-012-safe-clean-pico-drivetrain/README.md) | high | US-010 (blocks), US-011 (blocks), US-013 (blocks), US-003 (informs) |
| `US-013` | [Android Control Through ESP32 With Motor Output Disabled](items/US-013-android-control-through-esp32/README.md) | high | US-010 (blocks), US-008 (informs), US-003 (informs) |
| `US-014` | [Structured Gateway Diagnostics](items/US-014-structured-gateway-diagnostics/README.md) | medium | US-009 (blocks), US-010 (informs), US-013 (informs) |

### Ready

| ID | Title | Priority | Dependencies |
| --- | --- | --- | --- |
| `US-008` | [ESP32 Gateway Log Access](items/US-008-gateway-log-access/README.md) | high | US-006 (blocks) |

### In Progress

| ID | Title | Priority | Dependencies |
| --- | --- | --- | --- |
| `US-003` | [Agentic Toolchain, Devices, And Verification Loop](items/US-003-agentic-toolchain-device-and-verification-loop/README.md) | high | US-001 (blocks), US-002 (informs) |

### Done

| ID | Title | Priority | Dependencies |
| --- | --- | --- | --- |
| `US-001` | [System Roadmap And Human-Agent Workflow](items/US-001-system-roadmap-and-human-agent-workflow/README.md) | high | — |
| `US-002` | [Hardware, Workshop, Manuals, And Evidence](items/US-002-hardware-workshop-manual-and-evidence-system/README.md) | high | US-001 (blocks) |
| `US-004` | [Lightweight Agentic Development Harness](items/US-004-lightweight-agentic-development-harness/README.md) | high | US-001 (blocks), US-002 (informs), US-003 (informs) |
| `US-005` | [Directory-Based Story Dossiers And Deterministic Engineering Plans](items/US-005-directory-story-dossiers/README.md) | high | US-004 (blocks) |
| `US-006` | [Migrate ESP32 Platform To ESP-IDF 6.1.1](items/US-006-migrate-esp32-platform-to-esp-idf-6-1-1/README.md) | high | US-002 (informs), US-003 (informs) |
| `US-007` | [Independent Subagent Orchestration And Review](items/US-007-independent-subagent-orchestration/README.md) | high | US-004 (blocks), US-005 (blocks) |
<!-- END GENERATED STORY INDEX -->
