# US-008 implementation delivery check

2026-12-01; review round 1; correction passes 1; exceptional trigger: none.
Fresh independent read-only reviewer inspected frozen story/plan, raw child diff,
configuration, host/build logs, SDK close/send semantics and shared protocol docs.
Recommendation: changes recommended. Root accepted all four findings:

- Failed send could leave an untracked socket when close-work admission failed.
  Corrected with immediate socket shutdown before checked close scheduling;
  host test injects failed close scheduling and verifies shutdown.
- Reconnect reader timeout preceded fixture startup. Corrected initial wait.
- Generic drops did not prove saturation. Corrected to require full pool or
  increased send errors, otherwise inconclusive.
- Capacity accepted matching frames before checking deadline. Corrected timeout
  and elapsed checks.

Root inspected corrections and reran all 15 host tests successfully; ordinary
and fixture firmware builds pass. No automatic second review performed.
Root also made probe assertion failures descriptive after failed device runs.
Device evidence EV-2026-007 is incomplete/failed on callback timing; no Done
recommendation or complete acceptance claim. Dispatcher failure and shutdown
concurrency host coverage remain limited. Next action is timing diagnosis and
completion of the fixed device scenarios, preserving the approved thresholds.
