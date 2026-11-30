# Procedure

1. Revalidate exact CP2102N serial identity and prepared image hash; verify no port holder.
2. Flash the fresh build-ws-clean images using esptool and retain write verification.
3. Run tools/ws_lifecycle_probe.py against the gateway without application frames.
4. After the first timeout, capture startup and rerun the probe with concurrent serial logging.
5. Independently connect two ordinary websocat processes with open, unwritten stdin, poll health for ten seconds, terminate A and observe B/count 1, then close B.
6. Retain the failed attempt, successful results, redacted serial output, host tests and image hashes. No Pico or motor test was performed.
