---
component_id: component-power-protection-01
documentation_status: partial
reviewed_on: null
reviewed_sources: []
coverage:
  identity_and_applicability: partial
  safety_and_limits: partial
  power_and_electrical: pending
  interfaces_and_timing: not-applicable
  configuration_and_calibration: not-applicable
  mechanical_and_environmental: partial
  diagnostics_and_failure_modes: pending
  replacement_and_compatibility: pending
---
# Power Protection and Distribution

This record represents a documentation gap, not proof that a particular fuse
or disconnect is absent. US-002 needs an as-built map from pack through BMS,
protection, switch/disconnect, connectors, conductors, motor driver, and logic
supplies.

Powered control and motion work remain blocked until a reachable action can
remove motor authority without approaching moving tracks or exposed
conductors. Record markings, conductor gauge, termination, accessibility, and
continuity before a functional emergency-disconnect test.

No exact vendor product source is currently registered. Use the
[component registry](../../../../reference/component-registry.yaml) and
`Q-US002-006` for the unresolved scope.

## Owner-reported distribution (2026-12-01)

The owner reports approximately two distribution sets on the 5 V rail and one
on the 12 V class rail. The exact allocation of ONPIRA W 2x12 and Evemodel
24+2 boards, regulator identity, branch protection, board count and actual
voltage remain unverified. A 4S LiFePO4 pack is not a regulated 12 V supply.

ONPIRA W 2x12: two rows of twelve spring terminals, screw input, advertised
8 A load and mounting accessories. [Vendor family reference](https://onpira.de/ONPIRA-Stromverteiler-Verteiler-8A-belastbar-Modellbau-Gleich-und-Wechselstrom).
Exact Amazon ASIN unresolved; do not interpret 8 A as a per-terminal rating.

Evemodel 24+2: PCB007 family candidate, screw terminals at both ends and
spring outputs. [Vendor family reference](https://www.eve-modeler.com/products/pcb007-1-set-power-distribution-board-for-dc-ac-voltage).
[Candidate Amazon listing](https://www.amazon.de/dp/B0814B5P5M), package match
and availability unconfirmed. Advertised output current does not establish
total PCB or connector capacity.

Before powered testing, map rail polarity and continuity with power removed,
verify regulator voltage and current capacity, identify branch fuses and
wire gauges, and confirm board ratings and mounting isolation. Do not feed
traction current through these boards without qualification. This report does
not close the existing protection questions.

## Visual geometry references

Supplemental SVGs for identification only; not verified manufacturing geometry or wiring diagrams.

![onpira-w2x12.svg](../../geometry/onpira-w2x12.svg)

![evemodel-24plus2.svg](../../geometry/evemodel-24plus2.svg)
