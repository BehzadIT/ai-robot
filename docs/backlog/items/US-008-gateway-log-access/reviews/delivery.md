---
story_id: US-008
review_type: delivery
reviewed_on: '2026-12-02'
reviewed_plan_version: 6
context_source: none
delegation_id: /root/review_v4
review_round: 2
correction_passes: 1
recommendation: proceed
exceptional_rereview_trigger: unresolved-evidence-conflict
review_basis:
- Owner-approved v6 sole log route and diagnostic callback timing; AC001-004 resource/lifecycle/responsiveness
  gates
- Inspect raw implementation, production-function host tests, actual device probe/console/image
  evidence; preserve Pico control ownership
inputs:
- kind: definition
  path: docs/backlog/items/US-008-gateway-log-access/README.md
  sha256: a66d68b767a21c2f9a7cafdc42ae6fdbcd8dab47631a2f52d4bac183a9acd312
- kind: plan
  path: docs/backlog/items/US-008-gateway-log-access/implementation-plan.md
  sha256: af2341848d5cbb56940694bca30518e8f3fd06dcf6b696c4b7e10b05dc7b96ac
- kind: implementation
  path: robot-esp32-platform/components/diagnostics/bridge_status.c
  sha256: e74566c00fff024f45826a3b7722a9796e64b004c5f858f7e7af96b1aabb662c
- kind: implementation
  path: robot-esp32-platform/components/diagnostics/include/bridge_status.h
  sha256: b2cf9325aa0504d54f7918af721ba23eda66e839a736bca4e0cd271e77b6d16f
- kind: implementation
  path: robot-esp32-platform/components/network/Kconfig.projbuild
  sha256: a27bc4d9419b38d6e2fff6c191c9b6751743b791716cf39960c56c1de1e0f5cf
- kind: material
  path: robot-esp32-platform/components/network/README.md
  sha256: 336d28f546f116133f37abe7b00c2feab6ad8d75c6e10f0f38d50c1fcc4bb598
- kind: implementation
  path: robot-esp32-platform/components/network/bridge_network.c
  sha256: 183a35b62b2d8a34e31ca254ae78ce6d0b3a6ee26fcb06cf76effe72e59b53b8
- kind: implementation
  path: robot-esp32-platform/components/network/include/bridge_network_config.h
  sha256: 842b616f1681fad1ec5697656c535d53c85f962c86c724e4aaf34780efc68f34
- kind: implementation
  path: robot-esp32-platform/components/telemetry_bridge/telemetry_bridge.c
  sha256: 38443970ec1de265b1722c3c9a3421c3e7401e127e7a7888ac037e0b47914d26
- kind: material
  path: robot-esp32-platform/docs/platform-overview.md
  sha256: 6eaac6fa4df3f30a0eb5370774332a9c54daf95586b80affae1efe098971b8bd
- kind: material
  path: robot-esp32-platform/docs/telemetry-bridge.md
  sha256: 93dc4e7ff3f3f322cdc158f355db1eff70ca234239a82ecca4fb0162322c7dfc
- kind: implementation
  path: robot-esp32-platform/tests/test_gateway_log_routes.py
  sha256: dd6862cde9f607741a22e2d9c46a0fa6dff69e9e20fec23418067c09253d6d43
- kind: implementation
  path: robot-esp32-platform/tests/test_websocket_lifecycle.py
  sha256: 791cb8d762fd7aec1570c38ce1e837fce07044cbd326bc2b845c40061bdd0e48
- kind: implementation
  path: robot-esp32-platform/tools/gateway_log_probe.py
  sha256: 1409249425ff85dc9dbb034522be7c07038d546a6d5d10f623bdb597a2e020dc
- kind: implementation
  path: robot-esp32-platform/tools/ws_lifecycle_probe.py
  sha256: 2eecc86b04b61b39586dac13e8ea7eada93222059ae476c904cda5127e48ccb8
- kind: evidence
  path: docs/verification/evidence/EV-2026-008/.gitattributes
  sha256: 0951205cf7f942878a46c0e4a42ea5b75010f20224d99de4a00063f34310141c
- kind: evidence
  path: docs/verification/evidence/EV-2026-008/configurations.json
  sha256: 18bd2fa868a482f738cdeeda8a4bff34073d0daa03bfb6f261d7bfdf05f61a87
- kind: evidence
  path: docs/verification/evidence/EV-2026-008/final-host-tests.log
  sha256: 267273e1044aad185bdcb35218b9d21407007f7a53ab7448fc897512608eb17b
- kind: evidence
  path: docs/verification/evidence/EV-2026-008/final-ordinary-health.json
  sha256: 4d0c48b593e4a22af014a7bf2e32819570aac0161a0c3684eb05d591473a2b74
- kind: evidence
  path: docs/verification/evidence/EV-2026-008/metadata.yaml
  sha256: 9c584010528382a28784eefc388831d0d9edb252ee832d1a0dd49df4a596873e
- kind: evidence
  path: docs/verification/evidence/EV-2026-008/procedure.md
  sha256: 75c82354f3af0e83d089a36929f12981d0d4fe107efaeb012d8ed41418775bb4
- kind: evidence
  path: docs/verification/evidence/EV-2026-008/removed-route-status.txt
  sha256: f8bf41177a5f5e808a7ccb648b51080b031f15ca8018d91a576263d6cc626eb6
- kind: evidence
  path: docs/verification/evidence/EV-2026-008/restoration.md
  sha256: f767c142c90b82ac249888a7375e0ef8d84f90b979b05ca2d8efc68745b101b3
- kind: evidence
  path: docs/verification/evidence/EV-2026-008/result.md
  sha256: 8cf96bd968d0d6f26655dfa323f33388cc78d1b51db82fda3d3153f0ee38d60b
- kind: evidence
  path: docs/verification/evidence/EV-2026-008/source-identities.json
  sha256: bf53de4494bb1a4f87b88eaaadde0fdf99a065079cd5b9aedabfa310d9862d6a
- kind: evidence
  path: docs/verification/evidence/EV-2026-008/v2-diagnostic-health.json
  sha256: d217db36c45c40a28a2a0c32838fd4f7f00b9e5c19f09b51af1f1b386b6e7745
- kind: evidence
  path: docs/verification/evidence/EV-2026-008/v3-heap-idle.json
  sha256: e46717a95e2217fd2d55b24560b272148bc4b958e32c23c76847245883979952
- kind: evidence
  path: docs/verification/evidence/EV-2026-008/v3-normal.json
  sha256: 78526916de2ccdebf3f48f1f5a6f6749277e28f47c2fd8a532950baea5430f31
- kind: evidence
  path: docs/verification/evidence/EV-2026-008/v3-reconnect.json
  sha256: 15d7983ec1a5992010f9a5122a6cbc413ff282cd30a0b89712f46c8b2023e570
- kind: evidence
  path: docs/verification/evidence/EV-2026-008/v4-idle-health.json
  sha256: fc488a3a1b97311c397ea568da8864d59413a925097ad5b4c50f9dbd2ddbfc7d
- kind: evidence
  path: docs/verification/evidence/EV-2026-008/v4-normal.json
  sha256: fa68d1b33b5b060f4e96dd81887ce59f636595f6e362efb9e7131caebd40d7b5
- kind: evidence
  path: docs/verification/evidence/EV-2026-008/v5-backpressure-retry.json
  sha256: 86b90a28b7349989bbea39143f5b6fd544bd8d6aae91c33e585f80447ae1a2ac
- kind: evidence
  path: docs/verification/evidence/EV-2026-008/v5-backpressure.json
  sha256: 524e4ebce0df83b66e9126e6d8b836a3aaa451ac2ece7280a50b8cd9dc947160
- kind: evidence
  path: docs/verification/evidence/EV-2026-008/v5-capacity.json
  sha256: 7aab961c69280b93c50eac57b225c5c065b2a83c99656c46b37b2a3c8cfe2bb7
- kind: evidence
  path: docs/verification/evidence/EV-2026-008/v5-flood-build.log
  sha256: b7ff20bdf8688111fad998e321ff856eabff3c4b21b5ea230067ccff5a63971e
- kind: evidence
  path: docs/verification/evidence/EV-2026-008/v5-flood-image.json
  sha256: 4dd8d201094a2a7e955c476255e68f3b50d63f955f536c01771771f54281e7f6
- kind: evidence
  path: docs/verification/evidence/EV-2026-008/v5-normal-build.log
  sha256: a5da512eadd4ca4777c1df91592ecf317d4663739c6ea020f88a833d427ce13b
- kind: evidence
  path: docs/verification/evidence/EV-2026-008/v5-normal-flash.log
  sha256: 64a2cd48b1c5f74d97a4edac77dc6fd52abbb21d00e95b747c98e61bf80958fb
- kind: evidence
  path: docs/verification/evidence/EV-2026-008/v5-normal-image.json
  sha256: 7974a5db376791ad2f6b37df457b2a95a04d7708a87e2cb2d5b5e74dbf792751
- kind: evidence
  path: docs/verification/evidence/EV-2026-008/v5-normal.json
  sha256: 91133e552552f8cd980343cd91ad364ba0bdc162e2d714da51716a23c38fa423
- kind: evidence
  path: docs/verification/evidence/EV-2026-008/v5-ordinary-build.log
  sha256: a85df4aeefe810af32fed063bbeb915bd3779dfcdd8de802f0f81bc6e84ad2f9
- kind: evidence
  path: docs/verification/evidence/EV-2026-008/v5-reconnect.json
  sha256: 75a416424073bec1ec0fd55487e5483f71dcbdba9b3dd37bc0b2ba13a225db41
- kind: evidence
  path: docs/verification/evidence/EV-2026-008/v6-backpressure.json
  sha256: c9a2dda16aac1a37e503c064ccdddfa79d1092457683d5e0d292440e203d912e
- kind: evidence
  path: docs/verification/evidence/EV-2026-008/v6-flood-console.txt
  sha256: ee9e9a6d14100f8d45d0029c490bff7e9903bb895c5f5431b3317782107350d2
- kind: evidence
  path: docs/verification/evidence/EV-2026-008/v6-flood-flash.log
  sha256: a487ff6bd5dd5619d89f897843d104ea56eeb924723dded0067ee6c272c11b89
- kind: evidence
  path: docs/verification/evidence/EV-2026-008/v6-monitor-result.json
  sha256: 234fade529a76f289af709d7dfa2b83af039c86ab36aace3af3b67dc7a621285
- kind: evidence
  path: docs/verification/evidence/EV-2026-008/v6-ordinary-flash.log
  sha256: 36dc06b36f62ffd82efc2aa75bec19b8b9be07a3a3d62cea2f2aa90a7125206f
- kind: material
  path: docs/interfaces/telemetry-protocol.md
  sha256: 99d84660ef079db5842fb01597fc9be2f47fab7c91deced66aad38c3a045fd21
- kind: material
  path: docs/operations/human-agent-working-contract.md
  sha256: e0d6e73ae2c7b1a12a3fa387b7ea22a7c92debb2c8cc73822f89f51463eefffe
- kind: material
  path: docs/overview/system-architecture.md
  sha256: 1a295f38548ade151ad164b9abd7ac2c655bfc9555cedaa2989312ac06586ecf
findings: []
---
# Independent delivery review, round 2

Fresh read-only reviewer /root/review_v4 used context_source:none. Actual device
failures after round1 triggered this exceptional round. No binding blocker in
v4 or the bounded v5 correction; v6 owner-approved timing change is consistent.
Raw normal/reconnect/capacity/flood results and fixture completion were inspected.
Reviewer recommends proceed after root packaging and exact image reconciliation.

Root accepted the documentation observation: failed SDK notification retains a
bounded queued slot rather than releasing it immediately. Plan now matches code.
The correction pass also sliced recipients following measured elapsed-time
conflict; targeted production tests and fresh device results pass. Same reviewer
continued the same round to inspect corrected source and final raw flood evidence;
no third round or automatic reviewer loop was used. Root checked final images,
restoration, artifact hashes and unchanged Pico ownership. Callback maximum is
diagnostic per explicit owner decision, not silently waived.
