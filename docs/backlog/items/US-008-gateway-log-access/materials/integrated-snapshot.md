# US-008 integrated snapshot — 2026-12-02

ESP32 revision `1aece9aa5bf76aff28efd77379a471abf4a3a038` contains the qualified
sole `/ws/logs` implementation. The parent commit containing this record pins
that revision and retains plan v6, independent review and EV-2026-007/008.
Android remains `0cd44bfceb166eaf2a6dc1844a01e9ae35b62d0b`; Pico remains
`6aeb3ced62a3d563861c57872922335901a570a9`. No push is included.

Ordinary flashed application SHA256:
`982e84fcb8f80602720be7f02366f7417fa5a7b3971c28eababddc601ae2a267`.
Test fixture is disabled. Normal/flood image hashes and sdkconfig identities
are in EV-2026-008; test-only traffic is labeled gateway-generated. Source
hashes bind the tested runtime to the child revision; later docs/probe changes
do not change the app binary. Device results qualify gateway log behavior only,
not Pico UART, controller coexistence, command timing or motor safety.
