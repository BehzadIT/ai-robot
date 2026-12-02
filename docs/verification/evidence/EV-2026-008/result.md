# US-008 gateway log qualification

Qualified 2026-12-02 under owner-approved plan v6. ESP32 only; motor supply
isolated and wiring unchanged per owner confirmation. No Pico flash, command
forwarding, actuator output or live Pico UART qualification occurred.

- Normal: both clients received the same 300 ordered lines at 10 Hz; no drops
  or errors; cleanup to zero. Callback maximum 8499 us.
- Reconnect: ten cycles per client, survivor receives throughout; PASS.
- Capacity: four clients receive; fifth gets pre-upgrade HTTP 503; PASS.
- Removed route: `/ws` HTTP 404; only `/ws/logs` serves logs.
- Flood: 60000 labeled 384-byte lines over 60.000205 seconds, production
  FreeRTOS tick remains 100 Hz. Healthy client received 2901 lines with maximum
  gap 92.729401 ms; every tested health request <= 1 s. Pool peak 8, send error 1
  with short-write counter 1 and slow-session closure. Final pool/client counts 0.
  Drop count 57099; gaps are expected best-effort behavior. PASS.
- Flood callback maximum 11173 us; send maximum 11062 us. These are retained
  diagnostics following explicit owner approval removing the unsupported
  10 ms callback-duration gate, not erased failures or a safety guarantee.
- Seventeen host tests and ordinary/fixture ESP-IDF 6.1.1 builds pass.

Idle memory improved from 8948 bytes free to 43836 after removal of inaccessible
history storage; no history replay API existed. Flood minimum free heap 27400,
final free 47332 and server stack spare 2164 bytes. Pool remains fixed and
build-asserted <= 6144 bytes. The upstream 32 x 385-byte queue remains.

Raw pass reports, representative earlier failures, image/config/source hashes
and console fixture completion are retained. Historical failed probes remain
failed under their then-current criteria. Old two-route evidence is not used to
qualify the sole log route. No pre-change TDD chronology is claimed: baseline
failure tests were retrospective. Ordinary injection-disabled restoration is
recorded separately. No long-duration, controller concurrency, command latency
or physical motor safety claim is made.
