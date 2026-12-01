---
component_id: component-dollatek-tca9548a-01
documentation_status: partial
reviewed_on: null
reviewed_sources: []
coverage:
  identity_and_applicability: pending
  safety_and_limits: pending
  power_and_electrical: pending
  interfaces_and_timing: pending
  configuration_and_calibration: pending
  mechanical_and_environmental: pending
  diagnostics_and_failure_modes: pending
  replacement_and_compatibility: pending
---
# DollaTek TCA9548A I2C Multiplexer

Owner-reported available inventory (2026-12-01). The Amazon listing names
DollaTek TCA9548A eight-channel I2C breakout; its product photograph shows
HW-617 and TCA9548A markings. The actual board, silicon manufacturer, revision,
quantity, installation, wiring and functional condition are not bench-verified.

## Decision Summary

The intended use is to expand the Pico 2 W sensor bus for multiple VL53L0X
laser time-of-flight distance sensors and other compatible I2C peripherals.
Separate downstream branches permit reuse of a sensor address when only one
conflicting branch is enabled. See the [VL53L0X component](../../sensors/vl53l0x/README.md).
The owner reports multiple sensors; exact counts remain to be reconciled.
This is available inventory, not an installed control or safety dependency.

The TI TCA9548A product page describes an eight-channel I2C/SMBus switch with
reset and voltage translation. The published chip supply range is 1.65–5.5 V
and maximum bus clock is 400 kHz. These are candidate IC-level characteristics,
not a verified HW-617 board rating. See the external manufacturer reference
below; formal source registration and review are pending.

## Safety and Limits

- Verify actual carrier circuit, pull-ups and supply before connecting; the
  Pico-side SDA/SCL must not be pulled to 5 V. Use a verified 3.3 V upstream bus.
- Verify each downstream sensor carrier's own supply and logic compatibility.
  Do not infer this from bare VL53L0X ratings or the multiplexer IC rating.
- Do not enable conflicting same-address branches simultaneously. The switch
  does not assign unique sensor addresses or provide galvanic isolation.
- Verify bus capacitance, pull-up resistance, rise time and common ground.
- HC-SR04 trigger/echo and RS485 or PWM sensor variants do not become I2C
  devices through this switch.

## Power, Interfaces, and Configuration

Candidate upstream interface: VIN, GND, SDA, SCL, RST and A0–A2; downstream
pairs SD0/SC0 through SD7/SC7, as shown on the listing. Verify the actual
board labels and address straps. No Pico pins or sensor channel assignments
are committed here.

For future integration, use a single owner of the I2C bus, with channel
selection and sensor transaction serialized together, bounded timeouts and
explicit failure/stale-data handling. Keep potentially blocking sensor
transactions outside the deterministic motor-control loop; Pico retains
final safety and motor authority. ESP32 remains the wireless gateway.
No firmware or wiring change is part of this inventory record.

## Diagnostics and Failure Modes

Address collisions, incorrect channel masks, stuck-low lines, unsuitable
pull-ups, long cables and sensor timeouts can invalidate observations.
Qualify one branch at a time and verify electrical levels before expanding.
A successful address scan alone does not qualify ranging or safety behavior.

## Open Questions

- `Q-US002-021`: confirm board markings, actual quantity, supply and pull-up
  topology, address straps and sensor carrier compatibility before integration.
- `Q-US002-020`: identify actual distance-sensor carriers and counts as needed.

## Sources and Coverage

- Owner-provided Amazon listing and intended use, 2026-12-01 (recorded in
  the [component registry](../../../../reference/component-registry.yaml)).
  The screenshot contains personal order information and is not retained.
- Candidate IC reference: [Texas Instruments TCA9548A product page](https://www.ti.com/product/TCA9548A)
  and [datasheet](https://www.ti.com/lit/ds/symlink/tca9548a.pdf).
  Original vendor PDF acquisition, hash registration and formal curation
  remain pending; these external links are navigation, not a curated source pack.

## Visual geometry references

Supplemental SVGs for identification only; not verified manufacturing geometry or wiring diagrams.

![dollatek-hw617.svg](../../geometry/dollatek-hw617.svg)
