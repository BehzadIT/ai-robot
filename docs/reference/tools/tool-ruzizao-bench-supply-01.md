# RUZIZAO Bench Power Supply

Registry ID: `tool-ruzizao-bench-supply-01`

The historical inventory describes a 0-30 V, 0-10 A adjustable supply. Exact
model, output isolation, transient behavior, display accuracy, lead ratings,
and current-limit operation are unverified.

After qualification it may support current-limited logic bring-up: set limits
before connection, verify output independently, and use a reviewed topology and
polarity. It is not a replacement LiFePO4 charger and is not suitable for
powering an unknown as-built harness.

## Identified commercial variant (2026-12-01)

Black four-knob adjustable switching supply; advertised 0–30 V, 0–10 A,
four-digit display, CV/CC indication and USB 5 V/2 A. 300 W is an arithmetic
maximum, not independently established continuous capacity. Front terminals
are negative, green GND and positive; do not assume negative is floating or
earth bonded. Exact model remains unknown (SPS3010 and SPS-H3010 candidates).
[Matching commercial description](https://bigshopper.de/product/ruzizao-labornetzgeraet-regelbar-labornetzteil-30v-10a-variablen-schaltnetzteil-geregeltes-hochpraezises-4-stelliges-led-display-5v-2a-usb-anschluss-labor-dc-stromversorgungen-schwarz-1830539865.htm).
Exact manual and ASIN unresolved; Amazon listing shown unavailable in the supplied screenshot. Owner-reported workshop availability is separate from retail availability.

Before robot use, disconnect battery, verify supply output and current limit
using suitable test equipment and a rated dummy load, and establish earth
bonding, output isolation and USB behavior. Set voltage/current before
connecting a reviewed circuit. Do not feed Pico GPIO with 5 V or higher,
parallel the supply with the battery, or expose it to regenerative motor
current without a qualified protection path. No direct battery charging.
