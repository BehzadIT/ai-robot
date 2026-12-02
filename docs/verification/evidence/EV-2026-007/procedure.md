# Initial qualification procedure

Historical failed/incomplete US-008 plan-v1 attempt. Owner confirmed isolated
motor supply and unchanged wiring. Resolve CP2102N stable serial identity,
check no port holder, capture baseline console, build IDF6.1.1 fixture normal
10Hz/300 lines, flash ESP32 only and run the finite gateway log probe. Stop on
setup mismatch, abnormal heat/current, unexpected motion/reset, failed bounds
or inconclusive behavior. Retain every failed report; restore injection-disabled
ordinary image after stopping qualification. No Pico flash or actuator action.

The initial probe asserted a10000us maximum callback wall time; subsequent
health diagnostics observed10184us, leaving qualification incomplete. See
result.md and original reports. Source and observations are historical and
must not be treated as qualification of the later sole-route implementation.
