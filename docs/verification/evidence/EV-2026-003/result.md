# Passive Network Observation

Owner requested retaining connected motor power with tracks raised. No motor-isolated qualification is claimed. Only health GETs and WebSocket handshakes were attempted; no controller/drive application messages, flash, or serial resets were sent.

Initial health response was status ok, Wi-Fi online, zero clients and `uart_seen_since_boot=false`. The first pair of websocat processes using `-U` exited with no received bytes, and observed client counts stayed zero. The client invocation itself may have caused the early exit; no firmware defect is established. A retry planned to use open, unwritten stdin, but its health preflight failed with connection reset by peer before launching clients. A final curl request also received connection reset by peer.

Outcome is inconclusive: no two-client readiness or live Pico forwarding was demonstrated. Existing evidence is not superseded. No cleanup occurred. Confirm current gateway availability and Pico logic/UART setup; restore physical motor-power isolation before resets or formal US-006 bench qualification.
