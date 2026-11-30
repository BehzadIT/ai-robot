# Investigation procedure

1. Enumerate connected USB serial identities without resets.
2. Receive Pico USB serial at 115200 with DTR off, then with terminal-connected DTR on; send no bytes and make no baud/reset/firmware change.
3. Correlate emitted application identity and advancing heartbeats to repository target definitions.
4. Compare installed IDF 5.5 and 6.1.1 HTTP-server handshake control flow against the project URI handler and callback configuration.
5. Retain raw observations, source hashes and limitations; no bench integration pass is claimed.
