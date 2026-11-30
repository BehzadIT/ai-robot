# Agentic Toolchain And Verification CLI

## Purpose

`tools/robot.py` is the parent entry point for US-003 discovery, verification,
and evidence capture. It orchestrates platform-owned adapters; it does not
replace Gradle, ESP-IDF, Pico SDK, or the existing Pico deploy helpers.

## Read-Only Discovery

```bash
python3 tools/robot.py doctor
python3 tools/robot.py doctor --platform pico --json
python3 tools/robot.py inventory --json
```

These commands do not open serial ports, install software, flash or reboot a
board, terminate port holders, or change device configuration. Dynamic
observations never update the canonical hardware registries automatically.

Copy `.robot/local.example.yaml` to the ignored `.robot/local.yaml` only when
stable SDK paths or device identities need local aliases. Do not put
credentials in this file.

## Verification

```bash
python3 tools/robot.py verify android
python3 tools/robot.py verify esp32
python3 tools/robot.py verify pico-host
python3 tools/robot.py verify pico-firmware
```

Defaults are host/build checks. Named device or physical scenarios require a
configured device alias and scoped authorization. Without supplied authorization,
the CLI retains its interactive confirmation. Safe-bench scenarios
also require the scenario-specific physical checklist.

The parent and child adapters exchange result schema version 1. Outcomes are
`pass`, `fail`, `blocked`, `skipped`, or `inconclusive`; every result states the
highest verification level actually reached. Build success is never promoted
to device or physical qualification.

## Evidence

```bash
python3 tools/robot.py evidence run UART-FRAME-001
python3 tools/robot.py evidence promote RUN-YYYYMMDDTHHMMSSZ-uart-frame-001
```

Runs are first written to ignored `temp/us003/runs/`. Promotion is explicit and
creates a new append-only `docs/verification/evidence/EV-YYYY-NNN/` bundle after
schema and secret-marker checks. Pass, fail, blocked, and inconclusive runs may
all be retained when they are useful evidence.

## Safety Boundary

- Gate 0: read-only discovery and host builds/tests.
- Gate 1: app install, flash, reboot, bootloader transition, or active identity
  probe after exact-device confirmation.
- Gate 2: energized hardware after wiring, protection, and disconnect checks.
- Gate 3: constrained actuator output with restrained tracks and verified stop.
- Gate 4: ground motion after prior qualification and clear-area confirmation.

Ordinary supported Gate 1 operations may reuse the owner's implementation
instruction with `--authorization "<existing instruction>"`. The result records
agent-reported existing authorization bound to the action and resolved device,
not a newly observed owner confirmation. This argument cannot bypass hazardous
Gate 2–4 confirmation or unresolved physical preconditions.

The CLI records direct human confirmations as human observations. It never treats
them as instrument measurements. Android and ESP32 remain intent/transport
systems; Pico retains final control and safety authority.

## ESP32 baseline and bounded gateway probe

ESP-IDF 6.1.1 is the sole supported ESP32 project baseline. The platform adapter
uses explicit `IDF_PATH` first; otherwise it resolves EIM's selected finished
installation. Doctor reports the actual activated version. Retaining an old SDK
installation for separately approved cleanup does not enable project fallback.

`robot-esp32-platform/tools/ws_lifecycle_probe.py --host <bridge-ip> --output <capture.json>`
checks gateway readiness/client lifecycle without application control frames.
The older structured adapter entries `ESP32-WS-001` and `BACKPRESSURE-001` remain
placeholders; this direct probe does not qualify live Pico UART/controller paths.

## Establishing Device State

1. Run inventory and resolve a stable local alias to the currently visible port.
   No visible devices means none visible to this process, not proof of physical
   absence. Permission errors or sysfs/device-node inconsistencies require a
   host-level read-only check through the execution environment, not cable blame
   or automatic privilege escalation inside the tool.
2. Check port holders. Disconnect a conflicting monitor; do not terminate its
   editor or another process automatically.
3. Capture bounded console output through `monitor`, using the owning platform's
   serial settings. Identify the observed application before relying on its
   functionality. A banner does not prove an exact flashed image.
4. Check application health and one transport independently before integration.
   Silence is an observation, not permission to enter a REPL, reset or reflash.

```sh
python3 tools/robot.py monitor --device <alias> --duration 10 --output <new-capture-file> --authorization "<existing instruction>"
```

Capture duration must be finite, greater than zero and at most 300 seconds.
The output file must be new and its parent directory must exist.

Serial attachment is not universally non-mutating: DTR/RTS may transition when a
port opens and may trigger reset circuitry. Platform console profiles use explicit
settings and document their limits. Pico SDK USB connection checking can depend
on DTR; avoid reset-triggering baud rates. Do not equate opening a console with
verified reset-free observation. See the [pySerial API](https://pyserial.readthedocs.io/en/stable/pyserial_api.html),
[ESP32 boot selection](https://docs.espressif.com/projects/esptool/en/latest/esp32/advanced-topics/boot-mode-selection.html),
and installed Pico SDK USB stdio configuration.

Keep disposable captures/builds under parent `temp/` unless the owner specifies
another task workspace. Retain useful failed observations and source/configuration
identities, commands and image hashes; do not archive whole build directories.
Before publication, validate the staged index includes all hashed evidence and
excludes scratch. Preserve capture bytes and publish child commits before the
parent submodule snapshot.

`PICO-BOOT-001` cannot use supplied authorization until its flash helper binds
the resolved USB identity to the flash target. This limitation blocks automation
for that scenario; it is not permission to bypass device identity checks.
