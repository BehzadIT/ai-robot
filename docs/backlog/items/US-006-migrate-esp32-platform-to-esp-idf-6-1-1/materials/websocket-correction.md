# ESP-IDF 6 WebSocket correction

## Scope

Owner requested correcting the migration regression and will create separate
stories for unfinished Pico integration. This slice changes only ESP32 gateway
connection lifecycle, host/device verification tooling and associated docs.
Pico control ownership, controller UART framing/heartbeat and telemetry payload
formatters remain unchanged. No Pico firmware change is included.

## Implementation

- Enable IDF 6 pre/post-handshake callback configuration.
- Check four-client capacity before upgrade; reject excess clients with HTTP
  503 before sending HTTP 101.
- Send the existing readiness text/JSON and register the client in the
  post-handshake callback, on the HTTP-server task.
- Remove the obsolete delayed-work/timer path, which IDF 6 no longer entered.
- Close the underlying socket in the custom close callback as required by the
  SDK. The missing close was a pre-existing leak discovered during this fix;
  it is corrected to establish repeatable disconnect/reconnect behavior.
- Add a host C harness executing production callbacks with SDK stubs and a
  directly runnable receive-only network probe. The latter is not a Pico
  integration test or a claim that the older adapter placeholders are complete.

## Host evidence

The new lifecycle invariant failed against the pre-correction state. The final
14-test ESP32 suite passes, including capacity rejection, successful readiness
and registration, first/second send failures without registration, and removal
plus socket cleanup. SDK transport and client bookkeeping are stubbed in the
host harness; these results alone do not prove on-device behavior.

A fresh build in previously empty `temp/us006/build-ws-clean` passed with IDF
6.1.1. App SHA-256:
`ff9ad52e603e4a5d579bb35695610911c1838ff13a3ee1260fe9d3bffb5850ed`.
Raw host captures: `temp/us006/ws-regression-red.log`, `ws-tests.log`,
`build-ws-clean.log` and `ws-doctor.json`. SDK source hash registration and
shared-record validation were refreshed after configuration regeneration.

## Independent correction review

- Reviewer: fresh read-only `/root/ws_correction_review`, no conversation history.
- Round: 1. Correction passes: 0. Exceptional trigger: none.
- Binding basis: pre-upgrade admission, post-upgrade readiness and registration,
  failure cleanup, preserved payloads/limit/ownership and installed IDF 6 API.
- Recommendation: proceed; no binding source defects found.
- Root disposition: accept the no-blocker recommendation after inspecting the
  SDK callback ordering, synchronous send buffer use, close contract and fresh
  host test output. No second review requested.
- Limitation: review covers this bounded runtime correction, not the complete
  US-006 migration or its pending physical/Pico acceptance criteria.

## Device verification

Initial flash attempt could not open the serial port because VS Code's
`code-insiders` extension process held an exclusive lock on `/dev/ttyUSB0`.
It failed before writing firmware; the editor was not terminated. Owner was
asked to disconnect only the serial monitor, leaving USB and the editor open.
The prepared correction awaits successful flash and receive-only probe results.

The planned probe checks two-client readiness, client counts when either client
closes, ten reconnect cycles, four simultaneous clients, fifth-client HTTP 503,
return to zero clients, and monotonic uptime. It sends HTTP upgrade/control-free
traffic only. No live Pico stream, controller input, Wi-Fi outage, traction
behavior or whole-story completion will be inferred from its result.

## Device completion update

After the serial monitor released the port, the correction flashed and all
three write hashes verified. The full gateway probe passed 28 observations and
a separate two-process websocat check passed both readiness messages, ten
seconds at two clients and survivor count one. The initial post-flash timeout
is retained with its limitation; see
[EV-2026-006](../../../../verification/evidence/EV-2026-006/result.md).
This closes the bounded WebSocket correction; Pico integration, wider stability
qualification, legacy cleanup and whole-story completion are not claimed.
