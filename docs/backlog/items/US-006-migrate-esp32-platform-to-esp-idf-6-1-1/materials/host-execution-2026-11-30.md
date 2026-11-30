# US-006 Host Execution — 2026-11-30

## Result and boundary

T001–T006 implemented and verified at static/host level. Story remains
`in-progress`; there are no device or physical observations. Passive inventory
reported zero devices in the execution environment. T007 awaits connected
hardware, exact ESP32 identity, owner isolation confirmation and Gate 1 approval.
No flash, motor power, motion, legacy cleanup, commit, or integrated snapshot
was performed. No external installation or EIM registry was modified.

ESP32 remains the gateway/transport owner. Pico retains admission, motor and
safety authority. Android and Pico production files are unchanged. Protected
shared interface files and controller transport C source have identical
SHA-256 values to the pre-change snapshot.

## Implemented

- Explicit `IDF_PATH` takes precedence and fails without fallback if invalid.
  Otherwise parse EIM format 3.0's selected finished v6.1.1 installation and
  use its activation script. Probe the actual version and block other versions
  before build/device operations. Doctor reports the observed version.
- BTstack/controller transport directly declare UART/GPIO split components.
  BTstack's unused ES8388 codec is excluded with audio disabled. Enabled audio
  declares its real legacy I2C provider (`driver`) plus `esp_driver_i2s`; that
  optional configuration is not qualified by this story.
- BTstack declares a public lwIP requirement instead of inserting an SDK-owned
  public include directory manually.
- IDF 6.1.1 regenerated `sdkconfig` and the format-3.0.0 dependency lock.
  Shared requirements and platform docs state the exact SDK baseline.
- The registered current `sdkconfig` source hash was refreshed. Existing
  physical evidence was not edited or promoted to a new claim.
- Added US006-PROC-001 for isolated device qualification.

## Configuration review

Protected target, 4 MB flash, controller-only Bluetooth, custom Bluepad32,
one controller, Wi-Fi, WebSocket, large single-app partition, partition offset,
logging, FreeRTOS tick rate, socket count and TCP/IP task stack are preserved.
Audio remains disabled. UART pins/framing and 100 ms heartbeat remain unchanged
in the unmodified runtime source.

The selected protected-symbol comparison found these differences:

| Symbol | Old | Generated 6.1.1 | Interpretation |
| --- | --- | --- | --- |
| `LWIP_DHCP_OPTIONS_LEN` | 68 | 69 | New SDK Kconfig minimum is 69; device network qualification remains required. |
| `LWIP_DHCPS_ADD_DNS` | y | absent | Old DHCP-server option is absent from the new generated SDK state; this does not qualify network behavior. |
| `APPTRACE_DEST_UART_NONE` | y | absent | IDF 6 trace transport configuration now explicitly selects none. |
| `APPTRACE_UART_TASK_PRIO` | 1 | absent | UART apptrace is disabled; no trace task is enabled. |

The SDK translated old bootloader optimization, ADC calibration/DAC, Wi-Fi NAN,
and secure-element symbol names during initial regeneration. The fresh build
has no remaining symbol-renaming notifications. Generated SDK capability and
default additions/removals are retained in the configuration diff, rather than
restoring obsolete settings. `CONFIG_IDF_INIT_VERSION="5.5.0"` is retained
historical first-generation provenance by definition in the SDK root Kconfig;
it is not an active SDK dependency or version selection.

The clean build retains SDK-origin Kconfig/CMake notifications (including
invisible settings and SDK component include relationships). They are not a
claim of warning-free third-party code. The robot's generated build completes
without a missing component or obsolete project Kconfig value.

## Verification

| Check | Result | Level |
| --- | --- | --- |
| ESP32 selection/migration tests | 12 passed | host |
| Same tests against original HEAD in an isolated temporary tree | 4 failures, 7 errors; detects missing discovery behavior and old SDK/dependencies | retrospective regression check |
| Parent robotlib tests | 8 passed | host |
| Documentation validator tests | 21 passed | host |
| ESP32 adapter doctor | pass, actual SDK 6.1.1 | host activation |
| Parent ESP32 doctor | pass, actual SDK 6.1.1 | host integration |
| Empty `build-qualified` configure/build | pass | host compilation |
| Protected interface/transport hashes | unchanged | static |
| Backlog and US-002 record validation | pass | static |
| Device, Wi-Fi, multi-client, UART, Bluetooth and heartbeat | not run | pending device/bench |
| Legacy cleanup and post-cleanup build | not run | gated on device success and deletion approval |

The first attempted configure hit a sandbox cache-path restriction; the next
used `XDG_CACHE_HOME` under parent `temp/us006/cache`. Initial compilation then
exposed ES8388's direct legacy I2C dependency. After correcting audio source
selection, the build passed. Final qualification used a different, initially
empty directory:

```sh
XDG_CACHE_HOME=/home/behzad/Projects/ai-robot/temp/us006/cache bash -lc \
  'source /home/behzad/.espressif/tools/activate_idf_v6.1.1.sh >/dev/null && cd robot-esp32-platform && idf.py -B /home/behzad/Projects/ai-robot/temp/us006/build-qualified build'
```

App image size: `0x127130`; partition free: `0x4fed0` (21%).

## Identities and retained artifacts

Implementation is uncommitted over ESP32
`42d8b754b53a8986867b52f36e95a47ddacd2d24`.
Pico baseline is `073bad55b56ccb8b8507026bf3e8ad437e8c2807`.
These identify repository bases, not flashed firmware.

Qualified image SHA-256 values:

- App: `0a8a649c6614f339c8b3426503b3a0f28984c11fa73b75047173e315f5adb63f`
- Bootloader: `c643d9ca689b6c271a9188990308f06c9ce61cb5379f23c4340c3d115d367379`
- Partition table: `5295e8c42d6fb5f95e4e8a185932c6191d27cfc5078322475347e40e71af815a`

Ignored working captures are under `temp/us006/`: baseline configs, repository
status/diffs/identities, protected hashes, initial doctor output, build logs,
`tests.log`, `baseline-tests.log`, `parent-tests.log`, `docs-tests.log`,
`adapter-doctor.json`, `parent-doctor.json`, `inventory.json`, and qualified
build artifacts. These working captures are not an append-only physical
evidence bundle. Promote relevant captures with the eventual device bundle.

## Remaining gates

Execute US006-PROC-001 after exact-device and isolated-setup confirmation.
All legacy 5.5 artifacts stay intact until device success, a fresh unique-content
audit, dry-run review, registry backup and explicit exact-manifest approval.
Complete post-cleanup qualification, independent delivery review and integrated
snapshot before marking Done.
