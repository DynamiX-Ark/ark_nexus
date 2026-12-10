---
title: "Source: RoboParty Hardware Platforms & Robot Stacks (RP1, RPO, ROMOMO, RP Hand, robolab, legged_lab)"
type: source
status: active
confidence: high
evidence_tier: literature-claim
created: 2026-12-10
updated: 2026-12-10
last_verified: 2026-12-10
verified_at: 2026-12-10
sources_read:
  - "https://github.com/Roboparty/RP1 (README.md)"
  - "https://roboparty.com/documents/roboto-01?doc=overview%2Fintroduction&lang=en"
  - "https://roboparty.com/documents/roboto-01?doc=training%2Findex&lang=en"
  - "https://roboparty.com/documents/roboto-01?doc=deployment%2Findex&lang=en"
  - "https://github.com/Roboparty/roboto_origin (README.md)"
  - "https://roboparty.com/documents/roboto-origin"
  - "https://roboparty.com/documents/roboto-origin?doc=feishu-article-deployment-and-sdk&lang=en"
  - "https://roboparty.com/documents/party-os?doc=introduction&lang=en"
  - "https://github.com/Roboparty/ROMOMO (master README.md)"
  - "https://github.com/Roboparty/rp_dexhand (README.md, docs/en/models.md, docs/en/sdk.md)"
  - "https://github.com/Roboparty/legged_lab (README.md)"
  - "https://github.com/Roboparty/roboparty_train (README.md)"
  - "https://github.com/Roboparty/roboparty_deploy (README.md)"
  - "https://github.com/Roboparty/rp1_hardware (README.md)"
  - "https://github.com/Roboparty/RP1_firmware (README.md)"
sources_inaccessible:
  - "https://raw.githubusercontent.com/Roboparty/robolab/master/README.md (404 - repository has no root README.md)"
  - "https://raw.githubusercontent.com/Roboparty/RP1_description/main/README.md (404 - repository has no root README.md)"
  - "https://lab.roboparty.com/en/projects/rp1 (404)"
  - "https://lab.roboparty.com/en/projects/romomo (404)"
maturity: "upstream-fork"
supersedes: []
superseded_by: null
repo_refs: {}
sources:
  - "../raw/articles/2026-12-10-party-os-roboparty-hardware-platforms.md"
related_adrs: []
relations:
  applies_to:
    - "../embodiments/unitree-g1-and-rp1.md"
  depends_on: []
  uses: []
  validates: []
  contradicts: []
---

# Source: RoboParty Hardware Platforms & Robot Stacks (RP1, RPO, ROMOMO, RP Hand, robolab, legged_lab)

Strictly factual source card compiled on `2026-12-10` from official documentation and repository READMEs captured in [2026-12-10-party-os-roboparty-hardware-platforms.md](../raw/articles/2026-12-10-party-os-roboparty-hardware-platforms.md). No implementation code (`.py`, `.cpp`, `.cu`, `.rs`) was inspected (`evidence_tier: literature-claim`).

## Provenance

- **Raw Receipt**: [2026-12-10-party-os-roboparty-hardware-platforms.md](../raw/articles/2026-12-10-party-os-roboparty-hardware-platforms.md)
- **Primary Repositories**: `Roboparty/RP1` (`1,310` stars, `GPL-3.0`), `Roboparty/roboto_origin` (`2,986` stars, `GPL-3.0`), `Roboparty/ROMOMO` (`35` stars, `CERN-OHL-W-2.0` / `CC-BY-SA-4.0`, docs/specs/CAD only), `Roboparty/rp_dexhand` (`15` stars), `Roboparty/robolab` (`43` stars, `BSD-3-Clause`, `master` branch, no root README), `Roboparty/legged_lab` (`32` stars, derived from `zitongbai/legged_lab`), `Roboparty/roboparty_train` (`224` stars, `BSD-3-Clause`), `Roboparty/roboparty_deploy` (`102` stars, `GPL-3.0-only`).
- **Missing / 404 Surfaces**: `lab.roboparty.com/en/projects/{rp1,romomo}` (`404`); `Roboparty/robolab` and `Roboparty/RP1_description` lack root `README.md` files.

## Key Takeaways Extracted

1. **Cross-Source Listing Discrepancies**: `RP1`, `ROMOMO`, `rp_dexhand`, `robolab`, and `legged_lab` are public `Roboparty/*` repositories omitted from `Roboparty/Party_OS` and `lab.roboparty.com`. Only `Sim2Real (ROBOTO_ORIGIN)` appears in `roboparty.com/documents/party-os?doc=introduction&lang=en` under `① Deployment`.
2. **RP1 & RP1 Pro Platform Specs**: `1.35 m`, `~39 kg` (`24` DoF) or `~41 kg` (`30` DoF, RP1 Pro), with `24/28/30/42` DoF variants cited in `RP1/README.md`, `<=4 m/s`, `160 N*m` peak module torque, `500 Hz` real-time action decoding + serial-link solving, `RK3588` (+`A733` on Pro, optional `Orin NX 16G`).
3. **RP1 Training & Deployment Coverage Gaps**: Only `24`-DoF `RP1.3-Flat`, `RP1.3-Rough`, and `RP1.3-BeyondMimic` (`126`-dim single-frame obs) are wired end-to-end; `rp1/default` (`28`-DoF, `930`-dim history obs) lacks `models/policy.onnx`, `rp1_24dof/ufo` lacks `FBcprAuxModel.onnx` and `latents/zs_66.npz`, and `30/42`-DoF pipelines are unavailable.
4. **RPO (`ROBOTO_ORIGIN`) Specs**: `1.25 m`, `34 kg`, `23 DoF`, `~3 m/s`, `120 N*m` leg / `27 N*m` arm peak torque, `200 Hz` CAN-FD control across 4 buses on `Orange Pi 5 Plus` or `RDK X5` via ROS 2 Humble + FastDDS + ONNX Runtime.
5. **ROMOMO & RP Hand**: `ROMOMO` documents 8 `48 V` actuator modules (`RMM10062-2E` up to `160 N*m`, test reports for `RMM10062-2E` and `RMM6562-2E`, no code/firmware). `rp_dexhand` (`DH116S`) exposes `11` mechanical DoF (`6` active + `5` mimic), `379 +- 10 g`, CAN-FD `0..10000` travel targets, and a `100 ms` `get_state()` freshness window.

## Wiki Pages Updated

- [RoboParty Hardware Platforms & Robot Stacks](../projects/roboparty-hardware-platforms.md)
