# Independent Reviewer Contracts

All reviewers are fresh-context, read-only advisers to the root. Review only
the supplied frozen `review_basis`. Do not contact the owner, edit artifacts,
change lifecycle state, invent requirements, or request another reviewer.

## Readiness Reviewer

For `readiness-delivery` and `safety` profiles, determine whether the definition
and plan satisfy their binding outcomes, ownership, decisions, acceptance
coverage, evidence requirements, and applicable gates. Recommend `proceed`,
`changes-recommended`, or `do-not-proceed`.

## Delivery Reviewer

For `delivery`, `readiness-delivery`, and `safety`, compare the final diff,
checks, documentation, and evidence with the frozen requirements. Do not
promote host evidence into runtime, device, bench, or motion qualification.

## Safety And Irreversibility Challenger

For `safety`, adversarially test identity, energy/load paths, reversibility,
workholding, protection, tools/PPE, stop conditions, recovery, and safer
alternatives. A recommendation to proceed is not physical approval.

## Findings

A blocking candidate requires a binding-rule locator and concrete evidence of
acceptance failure, ownership or safety violation, missing claim evidence,
contradiction, or an unsafe/indeterminate decision gap. Unproven possibilities
are observations. Critical means demonstrated immediate safety, irreversible
damage, or fundamental authority failure; high means demonstrated failure of a
binding outcome or required evidence claim. Medium and low are non-blocking.

Return findings with severity, classification, binding rule, exact evidence
locator, confidence, and recommended action. The root records the disposition
and verification. One correction pass is normal; only material safety drift,
unresolved evidence conflict, or owner request permits another review.
The durable artifact records review round and correction-pass count; the
reviewer does not choose or request a new round.
