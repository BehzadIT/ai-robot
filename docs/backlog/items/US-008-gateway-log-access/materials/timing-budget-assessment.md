# Log callback timing budget assessment

Owner requested source/rationale review on 2026-12-02. The 10ms callback
maximum first appears in the original US-008 plan at parent commit2666fe2.
No derivation from operator response, command freshness, control timing or an
Espressif requirement is recorded. It is an application-selected qualification
threshold. The separate10ms dispatcher wake and Pico10ms control target are
different measurements and do not establish this threshold.

The implementation measures esp_timer_get_time() at HTTPD drain callback entry
and near exit, including lock acquisition, framing, one socket send, cleanup,
and any time this task is descheduled. It excludes time queued before callback
entry and peer receipt/display. It is elapsed wall time, not exclusive CPU work,
end-to-end log latency, command latency or Pico control-loop execution time.

Primary sources checked:
- https://docs.espressif.com/projects/esp-idf/en/v6.1.1/esp32/api-reference/protocols/esp_http_server.html
  Describes server-task processing and configurable send timeout; no prescribed
  10ms callback maximum was found.
- https://docs.espressif.com/projects/esp-idf/en/v6.1.1/esp32/api-guides/performance/speed.html
  Choose optimization from actual latency/throughput requirements, measure first;
  esp_timer_get_time is wall-clock measurement affected by scheduling.
- https://docs.espressif.com/projects/esp-idf/en/v6.1.1/esp32/api-reference/system/esp_timer.html
  Timer callbacks should be short/defer substantial work. This is timer-task
  guidance, not a numeric deadline for HTTPD log callbacks.

V5 observations: normal/reconnect/capacity passed; flood reached10290us callback
maximum, with10201us inside one socket call. The fixed pool reached8 and the
slow session was closed; the probe stopped at the timing failure before full
flood acceptance. Console retained60000 lines scheduled over60000075us.
A290us threshold excess alone does not establish a meaningful operator or
control degradation. Earlier memory, partial-frame cleanup and registry-lock
fixes have separate concrete engineering justification.

Recommendation for owner decision: retain bounded memory/work, no retries,
slow-session isolation and explicit external health/healthy-reader acceptance;
record callback duration distribution/max as diagnostics rather than gate on
an un-derived10ms maximum. Derive a gateway service budget when command latency
and freshness requirements are defined, reserving margin across parsing,
queueing, UART and scheduling. Do not substitute an arbitrary20ms/50ms cutoff.
Owner approved this recommendation on 2026-12-02. Plan v6 and the probe now record callback wall time without a numeric pass/fail cutoff; the other acceptance gates remain binding.
