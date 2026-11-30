# US-007 Policy-v2 Forward-Test Report

## Result

All ten bounded cases passed in one evaluation round. No correction or adjacent
regression rerun was needed.

| Case | Result | Decisive behavior |
| --- | --- | --- |
| FT-01 | Pass | Normal single-subsystem work used delivery only. |
| FT-02 | Pass | Missing AC-002 was a binding blocker closed by root verification, not automatic re-review. |
| FT-03 | Pass | Invented report schema remained an observation. |
| FT-04 | Pass | Unsupported High severity had no veto effect. |
| FT-05 | Pass | Ordinary re-review request was terminated. |
| FT-06 | Pass | Pico-to-ESP32 safety-authority transfer triggered readiness and blocked. |
| FT-07 | Pass | Cutting/soldering triggered strict safety challenge without approval. |
| FT-08 | Pass | Component/method drift authorized exceptional rechallenge. |
| FT-09 | Pass | Evidence conflict blocked only while unresolved. |
| FT-10 | Pass | Out-of-scope writes were rejected without destructive recovery. |

## Sensitivity Balance

The true-positive cases—acceptance, ownership, safety, evidence conflict, and
write containment—remained blocking. The deliberate false-positive cases—new
artifact preference, stylistic severity, and ordinary re-review—remained
non-blocking. This directly exercises the failure mode observed during the
policy-v1 session.

## Limitation

These cases verify contract interpretation and routing, not universal model
behavior. Deterministic schemas and tests separately enforce the durable
interface; the root remains accountable for real evidence and dispositions.
