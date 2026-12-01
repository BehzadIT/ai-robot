---
component_id: component-tracked-chassis-01
documentation_status: curated
reviewed_on: "2026-11-20"
reviewed_sources:
  - id: source-suspended-chassis-manual
    sha256: 12b91c0f66c0476213c7613e0494e0f48264786a00e544f413fd3a3ab7b41f3c
coverage:
  identity_and_applicability: covered
  safety_and_limits: covered
  power_and_electrical: not-applicable
  interfaces_and_timing: not-applicable
  configuration_and_calibration: not-applicable
  mechanical_and_environmental: covered
  diagnostics_and_failure_modes: covered
  replacement_and_compatibility: covered
---
# Tracked Chassis

The robot base is documented as a suspension crawler chassis modified for a
Pololu 37D/Cytron drivetrain. The retained source describes the **original
stock package**, including its 520 motors and STM32 controller. Its base
geometry is relevant to the chassis, but its motor and controller data are
legacy and must not be used for the upgraded drivetrain.

## Decision Summary

- The stock product table gives an overall envelope of 27.3 × 19.3 × 9.4 cm,
  1.4 kg weight, 3 m/s maximum speed, 35° climb rating, and 10 kg load rating
  [source-suspended-chassis-manual, PDF p. 1, Suspension crawler chassis table](vendor/suspension-crawler-technical-parameters.pdf#page=1).
- These are vendor nominal stock-package values, not verified properties or
  safe limits of the modified robot. Added decks, the expanded width, current
  drivetrain, payload placement, track condition, and center of mass can
  invalidate the stock speed, slope, and load claims.
- The high-level base-plate drawing gives 270 mm length and 143 mm width
  [source-suspended-chassis-manual, PDF p. 4, dimensional drawing 01](vendor/suspension-crawler-technical-parameters.pdf#page=4).
  It does not establish the current expanded width, hole locations, tolerances,
  or as-built clearances.

## Canonical geometry reference and evidence boundary

| Geometry | Dimensions (mm) | Authority |
| --- | --- | --- |
| Original stock vehicle envelope | 273 × 193 × 94 | Vendor nominal; not current robot |
| Original base plate | 270 × 143 | Vendor drawing; not current robot |
| Proposed expansion | 300 length; 100 to 172 internal width | Historical generated design note; not owner measurement |
| Current assembled robot overall length, width and height | Unknown | Owner has not confirmed exact dimensions |
| Current internal clearances and deck dimensions | Unknown | Physical measurement required |

The owner clarified on 2026-12-01 that no exact current overall chassis dimensions were supplied in this session. Retain the [historical expansion design](../../../mechanical/robot-chassis-expansion-design.txt) as a candidate design reference only. Do not equate its 172 mm internal width with overall vehicle width, or its 300 mm length with a measured assembled envelope. Do not derive current robot dimensions from bracket dimensions. The historical 16-bracket count, 36 mm per-side expansion and 2 mm plate thickness are not confirmed as built. Its proposed 2.5 mm washer bore is not a normal M3 clearance hole and requires verification before use. This section is the common reference for chassis geometry until owner measurements supersede it.

## Safety, Fit, and Inspection

Secure the tracks and chassis before powered motion, fitting, cutting, or
drilling. Cutting or drilling also requires compatible tooling, secure
workholding, debris control, deburring, PPE, and post-work inspection. The
vendor source does not specify chassis material, tolerances, fastener grades,
payload distribution, environmental limits, track tension, or safe modification
practice.

Before fabrication or replacement, photograph and measure the installed
revision, motor brackets, shaft adapters, track alignment, plate thickness,
hole pattern, and working clearances. Inspect for loose fasteners, track
misalignment, insufficient motor clearance, bracket movement, and shaft-adapter
runout. Those checks reflect project failure risks; the vendor source supplies
no diagnostic or maintenance procedure.

## Legacy-versus-current Boundary

The same PDF describes the stock STM32 controller and 520 encoder gearmotor on
pages 2–5. Those pages document the original package only. Current motor and
driver decisions belong in the
[Pololu 37D](../../actuators/pololu-37d-gearmotors/README.md) and
[Cytron MDD10A](../../interfaces/cytron-mdd10a-motor-driver/README.md)
component packs. The stock motor is curated separately in the
[legacy 520 motor pack](../../actuators/legacy-520-gearmotors/README.md).

Project-specific expansion dimensions, hole offsets, bracket placement, and
shaft-adapter changes remain under [`assets/mechanical`](../../../mechanical/).
They are project notes, not proof of the current as-built chassis.

## Open Questions

The source review does not resolve available fabrication/workholding equipment
or material and hardware stock. Those remain `Q-US002-012` and `Q-US002-013`
in the [US-002 question record](../../../../verification/questions/US-002.yaml).
Neither question substitutes for an as-built chassis survey.

## Sources and Coverage

The registered suspension-crawler source was reviewed at the hash above for
base-chassis scope. This README intentionally excludes its legacy motor and
controller values from current chassis decisions. Open PDF pages 4–5 for the
original drawings, then verify all decision-critical geometry on the physical
robot. Curation does not verify identity, modification state, condition, fit,
or load capability; use the
[component registry](../../../../reference/component-registry.yaml) for those
states and provenance.

## Owner update (2026-12-01)

Metal brackets were used to extend the chassis because the original internal
space was insufficient. Existing expansion-note dimensions remain design
values, not measured as-built geometry. A later supplied screenshot identifies the Dayalo commercial product; whether every installed bracket is that exact variant remains unverified.

Magnets are intended for a possible future removable upper cover, not a
confirmed installed feature. Exact magnet identity, quantity, retention
force and attachment method remain unknown. Aluminum requires a suitable
ferromagnetic mating surface or opposing magnets. Evaluate vibration,
secondary retention, clearance to wiring and magnetic interference with
Hall encoders and future magnetometers before installation.

## Dayalo expansion plate identification (2026-12-01)

Owner-supplied listing images identify Dayalo black flat connectors, advertised
as stainless steel (grade 201 in a matching secondary listing). The product
diagram indicates 46 x 15.8 x 1.9 mm, 28 mm hole spacing and 5.6 mm hole
diameter. The historical expansion design gives 36 mm spacing and 5 mm
holes; neither source establishes as-built geometry. Measure the installed
plates before changing CAD, hole patterns or expansion dimensions. The
advertised 12-plate package and 15.1 mm wood screws do not establish installed
quantity or suitable chassis fasteners. Verify load path, joint retention,
material and fit; do not infer structural capacity from furniture marketing.
Exact Amazon ASIN unresolved; screenshot shows unavailable. [Matching commercial reference](https://www.moebel-und-garten.de/Baumarktartikel/Baustoffe/Dayalo-Flachverbinder-%2812%2C-46-x-16-mm%29-4656268553).

## Visual geometry references

Supplemental SVGs for identification only; not verified manufacturing geometry or wiring diagrams.

![dayalo-expansion-bracket.svg](../../geometry/dayalo-expansion-bracket.svg)
