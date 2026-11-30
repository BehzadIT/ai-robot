# US-006 Final Validation — 2026-11-30

## Scope and evidence

Owner explicitly selected “Rescope to the completed migration.” Current definition
and plan version 2 retain the original versions and defer Pico integration,
extended network/boot/controller qualification and external SDK cleanup.
No device/integration claim was upgraded by editing scope. Immutable bundles
EV-2026-002 through EV-2026-006 retain failed, inconclusive and passing results.

EV-2026-006 records the flashed application hash
`ff9ad52e603e4a5d579bb35695610911c1838ff13a3ee1260fe9d3bffb5850ed`,
28 passing gateway observations, ten reconnect cycles, four-client capacity,
fifth-client rejection and two ordinary websocat clients. One initial timeout
and the actual owner-selected setup remain explicit limitations. No Pico code,
firmware, motor behavior, controller framing/heartbeat or telemetry formatter
was changed. Shared protocol docs received deployment-status annotations only;
message fields and semantics were not modified.

## Fresh closure checks

| Check | Result |
| --- | --- |
| ESP32 host suite | 14 tests passed |
| Parent robotlib suite | 8 tests passed |
| Documentation validator suite | 21 tests passed |
| ESP32 adapter doctor | pass, actual ESP-IDF 6.1.1 |
| Parent ESP32 doctor | pass, actual ESP-IDF 6.1.1 |
| Backlog validator | 7 stories valid |
| US-002 records/evidence validator | 24 components, 14 tools, 29 sources, 20 questions valid |
| Pinned Mermaid diagram freshness check | passed |
| Parent and ESP32 whitespace checks | passed |

A fresh empty-directory build of the final runtime correction already passed
before device flash, under the retained historical capture path
`temp/us006/build-ws-clean`; only docs and generated diagram updates followed.
Final test/doctor/diagram captures are in story-local ignored `local-work/`.
Their paths are working artifacts, not portable release/build instructions.

## Documentation reconciliation

Shared architecture/summary, firmware role notes, command/telemetry deployment
status, ESP32 role, toolchain guidance and known issues now distinguish legacy
implemented capabilities from the actually observed clean Pico skeleton.
ESP32 docs explain exact SDK selection and IDF 6 callbacks/socket ownership.
The original wider procedure is marked as deferred follow-up, and story
acceptance/task diagrams reflect the owner's narrowed completion scope.

## Temporary-artifact containment

Moved this task's entire `temp/us006/` tree and generated `sdkconfig.old` backup
under ignored story `local-work/`. Removed generated Python caches from the
parent tools and ESP32 tools/tests, and ran final checks with bytecode disabled.
Durable source/docs/evidence remain canonical. Evidence-local ignore rules
explicitly retain hashed `.log` artifacts in Git despite the root scratch-log
ignore rule. No task build/cache/log or local SDK registry inventory is to be
staged. Unrelated pre-existing parent `temp/` material was preserved.

## Delivery sequence

Obtain one fresh independent delivery review against current requirements,
raw changes, checks, docs and evidence while the story is In Progress. Root
adjudicates findings and verifies any accepted correction once. Then commit the
ESP32 repository, record that SHA in the parent integrated snapshot, mark the
scoped story Done, validate, and commit/push child before parent. Final commit
identities/publication results are recorded outside the frozen requirement and
plan bodies, avoiding a self-referential commit hash.
