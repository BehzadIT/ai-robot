# US-006 Integrated Snapshot — 2026-11-30

ESP32 revision: `da7cca892d8ccaff4eeaf9e5cb1e88984fe505df` (`da7cca8`), committed and pushed to
`BehzadIT/robot-esp32-platform` main before parent publication.

This parent commit records that exact submodule pointer, the owner-approved
scope, independent delivery review, current-runtime documentation and immutable
EV-2026-002 through EV-2026-006 evidence. The parent snapshot is identified by
the Git commit containing this record; no self-referential parent hash is used.

The flashed corrected image SHA-256 is
`ff9ad52e603e4a5d579bb35695610911c1838ff13a3ee1260fe9d3bffb5850ed`.
The child revision contains the final firmware sources/configuration; subsequent
edits after the clean build were documentation only. Pico remains unchanged at
`073bad55b56ccb8b8507026bf3e8ad437e8c2807`; Android remains unchanged at
`46077315b87ce084198b0491c27378f6c4c4bbf4`.

Only the scoped migration/gateway correction is Done. Pico integration,
extended physical/network/controller qualification and external SDK removal
remain explicitly deferred. No motor-control permission follows from this
snapshot. All task scratch/build/registry material is ignored under this story's
`local-work/`; durable evidence is intentionally committed in its canonical
location. Unrelated existing parent temp material was preserved.

Evidence-local Git attributes preserve hashed log/binary captures byte-for-byte
and exempt capture whitespace from source formatting checks; no historical
artifact was normalized or rewritten to satisfy whitespace tooling.
