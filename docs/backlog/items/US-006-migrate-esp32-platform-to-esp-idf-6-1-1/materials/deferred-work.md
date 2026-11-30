# Work Explicitly Deferred From US-006

The owner selected “Rescope to the completed migration” on 2026-11-30 and will
create separate Pico stories. These items are not passed, erased or silently
waived by closing the narrower story.

| Work | Why not complete | Reactivation / required evidence |
| --- | --- | --- |
| Pico UART log/status and controller transport | Running clean C++ app is a USB-heartbeat skeleton | A planned Pico integration story with bounded UART DTOs and receiver/log observations; preserve Pico control authority. |
| Controller pairing/reconnect and heartbeat end-to-end | Clean Pico has no receiver; controller pairing was not qualified | Implement receiver/admission in a separate story, then neutral isolated-bench pairing, reconnect and freshness evidence. |
| Repeated cold boots, controlled resets and Wi-Fi loss/recovery | Only initial startup and bounded gateway probes were retained | A dedicated qualification session with controlled network disruption and repetition counts, exact devices and appropriate physical setup. |
| Intermittent timeout/reset and crystal estimate warning | One corrected-build probe timed out before subsequent probes passed; source of resets/clock estimate not established | Reproduce with concurrent logs/uptime and, if needed, suitable qualified measurement. No indefinite stability claim. |
| Remove legacy ESP-IDF/tools/environments and registry entries | External destructive cleanup was never authorized or executed | Fresh unique-content audit, registry backup, tool uninstall dry run, exact manifest approval, then post-cleanup doctor and empty-directory build. Retain all artifacts meanwhile. |
| Broader removal of image-approval workflow | Owner waived the extra interaction for this work; shared workflow edits were not part of this implementation | Separate workflow change that preserves exact-device identity, explicit task authority and applicable physical gates. |

Pico remains the only motor/safety authority. None of these follow-ups is
permission to drive, rewire, change firmware targets or delete external files.

Task-local scratch was relocated from `temp/us006/` to ignored `local-work/`
inside this story at the owner's request. Existing evidence mentions original
capture paths historically. Canonical append-only evidence remains under
`docs/verification/evidence/`; it is durable project evidence, not scratch.
Unrelated pre-existing parent `temp/` material and other repositories were not
purged.
