# US-008 Focused Root Ready Check — 2026-12-01

Recommendation: **proceed** to implementation after the Ready transition. This is the same-context root check required by review policy v2 `delivery`, not an independent readiness review or delivery approval. No owner decision is needed or remains.

## Binding Basis And Inspection

The refined story definition and v1 plan in this directory, the Definition of Ready in `docs/backlog/workflow.md`, the working contract, shared telemetry/architecture boundaries, and ESP32 platform ownership guide form the basis. US-006 is Done. Current parent HEAD is `fc14107af178c377d206d7d31509d2e9f1fbdb16`; ESP32 HEAD is `608c55773841dd1572d002c7349c2ad36de96f72` with a clean child working tree at inspection. Parent working changes and other Draft stories are preserved.

Code inspected: `components/network/bridge_network.c` (four clients, seven sockets, 512-byte message buffer, broadcast allocation, registry lock, readiness callbacks and server lifecycle); `components/telemetry_bridge/telemetry_bridge.c` (32-line queue); `components/diagnostics/include/bridge_status.h` (384-byte line limit); `tests/test_websocket_lifecycle.py`; and ESP32 `sdkconfig`.

Installed primary source inspected under `/home/behzad/.espressif/v6.1.1/esp-idf/components/esp_http_server/`: `src/httpd_main.c` (`httpd_queue_work` zero-wait behavior when blocking config is disabled), `src/httpd_ws.c` (`httpd_ws_send_frame_async` synchronous header/payload calls and missing positive-short-write check), and `include/esp_http_server.h` (`httpd_sess_set_send_override`, default five-second send wait). Installed source is implementation precedent, not device timing evidence.

## Findings And Disposition

- **Accepted:** Initial plan deferred finite memory/send limits. The plan now fixes eight broadcast slots, a 6 KiB new network allocation ceiling, nonblocking complete-write-or-error sends, counters, and measurable bounded scenarios before implementation. Upstream queue and SDK storage are explicitly separate.
- **Accepted:** A finite socket timeout alone does not establish log-client isolation, and SDK success may hide a short write. The plan installs an override for WebSocket sessions, rejects all incomplete writes, closes only the affected session, and tests header/payload partial-write paths. No retry on an already incomplete frame.
- **Accepted:** Existing automatic LRU socket purge can undermine excess-client protection. The plan preserves registered clients and pre-upgrade rejection with shared route capacity and available health service; fifth-client behavior must be observed on the device.
- **Accepted:** Merely stopping reads may not fill TCP buffers. The flood scenario requires observed saturation/error counters, or remains inconclusive pending a finite production-seam fault stimulus. Test-originated lines never qualify live Pico telemetry.

Definition: outcome, current/target distinction, AC-001–004, dependencies, non-goals, ownership, risk and evidence are explicit. No physical inventory fact is needed to decide the log interface. Exact ESP32 image/setup/authority is an execution gate, not a missing product decision.

Plan: six serial tasks cover every AC, with repositories, test modes, doubles, limitations and evidence levels. The existing ELK task DAG remains applicable. Reuse/extend/replace choices are located. Tests cover production seams rather than a parallel behavioral model; red/green harnesses are planned, not reported as already passing. Fixed normal/reconnect/capacity/flood cases define observable pass/fail/inconclusive outcomes. Device authorization, isolated motor supply, stop conditions and append-only evidence remain at T005. No independent Ready reviewer is required by this profile; independent delivery review remains required at closure.

## Validation And Limits

Fresh validation: backlog schema/dependency/AC coverage check passed for all 14 stories; all 17 canonical Mermaid sources match their SVGs; existing ESP32 WebSocket lifecycle regression passed (one test compiling/executing production callbacks with transport stubs); local links and whitespace checks passed. Diagram checking required a sandbox escalation for Chromium launch and completed successfully. No platform code or firmware was changed, flashed or physically tested in this refinement/planning pass. Host/device timing, pool occupancy and real Wi-Fi behavior remain implementation evidence obligations. This recommendation grants no physical approval and does not advance later stories.

Consumed definition/plan SHA256 identities:

- `README.md`: `1ffafc14e54bafea426f34c8d7954439d936bc047852aedfa8ae0da8564fb831`
- `implementation-plan.md`: `16e1d7e4ef4ab382248cfcc13f47bc699ce8ecab0ea03070e328dfbe2b0184b7`
