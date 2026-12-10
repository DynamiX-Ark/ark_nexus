---
title: "Project: RoboParty Hardware Platforms & Robot Stacks (RP1, RPO, ROMOMO, RP Hand)"
type: project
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
  - "../sources/party-os-roboparty-hardware-platforms.md"
  - "../sources/party-os-catalog-2026.md"
related_adrs: []
relations:
  applies_to:
    - "../embodiments/unitree-g1-and-rp1.md"
    - "../embodiments/lumo-29dof.md"
  depends_on:
    - "../projects/mimic-portal.md"
    - "../projects/simulation-and-deployment.md"
  uses:
    - "../concepts/embodiment-dynamics-and-actuator-modeling.md"
    - "../concepts/sim2real-and-deployment-engineering.md"
  validates: []
  contradicts: []
---

# Project: RoboParty Hardware Platforms & Robot Stacks (RP1, RPO, ROMOMO, RP Hand)

> [!IMPORTANT] Code Release & Evidence Status
> **Maturity**: `upstream-fork` (no local Ark Nexus checkout or local parity proof; `evidence_tier: literature-claim` compiled strictly from repository READMEs and official RoboParty documentation without inspecting `.py`, `.cpp`, `.cu`, or `.rs` source files).
> - **Shipped open-source code & hardware CAD**: `RP1` stack (`RP1`, `rp1_hardware`, `RP1_firmware`, `RP1_description`, `roboparty_train`, `roboparty_deploy`, `robolab`), `ROBOTO_ORIGIN` (`roboto_origin` aggregator + 8 sub-repos), `rp_dexhand` + `roboparty_dexhand` SDK, and `legged_lab`.
> - **Docs / CAD / specs only (no code or firmware)**: `ROMOMO`.
> - **Portal visibility gap**: `RP1`, `ROMOMO`, `rp_dexhand`, `robolab`, and `legged_lab` are **unlisted** in `Roboparty/Party_OS` and return `404` on `lab.roboparty.com`; `ROBOTO_ORIGIN` appears only on `roboparty.com/documents/party-os?doc=introduction&lang=en` as **`Sim2Real (ROBOTO_ORIGIN)`**.

---

## Role in DynamiX Ark & Party OS Mapping

| Dimension | Classification & Provenance |
| --- | --- |
| **Ownership & License** | **First-party RoboParty** (`Roboparty/*`): `RP1`, `RP1_firmware`, `roboto_origin`, `roboparty_deploy` (`GPL-3.0` / `GPL-3.0-only`); `rp1_hardware`, `ROMOMO` (`CERN-OHL-W-2.0` CAD/hardware + `CC-BY-SA-4.0` docs); `roboparty_train`, `robolab` (`BSD-3-Clause`). **Derived copy**: `Roboparty/legged_lab` (`fork=False` in GitHub metadata, README credits `zitongbai/legged_lab`; `Apache-2.0` metadata / `MIT` README badge). |
| **Party OS Division & Roadmap Track** | **Hardware Foundation** (leftmost layer of Party OS roadmap: joint modules, complete robots, SDK) + **System 0 / Party Infra** (`① Locomotion Infrastructure · Deployment: sim2real and real2sim`, as `Sim2Real (ROBOTO_ORIGIN)`). |
| **DynamiX Ark Relationship** | Direct architectural reference and cross-embodiment peer for [Menagerie Lite](../projects/menagerie-lite.md) + [MimicPortal](../projects/mimic-portal.md) + [RL Deploy](../projects/simulation-and-deployment.md). `MimicPortal` already consumes `RP1` (`28`-DoF and `rp1_dh116s`) alongside `Unitree G1` and [Dobot Lumo](../embodiments/lumo-29dof.md); see [Unitree G1 & RoboParty RP1](../embodiments/unitree-g1-and-rp1.md). |

---

## Problem Formulation & Method Architecture

RoboParty's platform repositories organize humanoid R&D into a coupled hardware–training–deployment chain intended to avoid black-box actuation or proprietary middleware:

1. **RP1 Full-Stack Platform (`RP1`)**:
   - **Three open layers**: *(1) Hardware* (`rp1_hardware`, `RP1_description`), *(2) Software/BSP* (`RP1_firmware` bundling `roboparty_build`, `roboparty_EtherCANFD`, `roboparty_repo`, plus `roboparty_deploy` ROS 2 Humble/Jazzy C++17 framework), and *(3) Intelligence* (`roboparty_train` wrapping `robolab` + `rsl_rl` fork).
   - **Control Loop Architecture**: Input/perception feeds a motion-control base (retargeting via [hhtools](../concepts/motion-retargeting-methods.md) + RL/BFM policies), feeding real-time action decoding and serial-link solving at **`500 Hz`**, driving `ROMOMO` joint modules and `RP Hand` with E-stop and high-frequency feedback.
   - **Research Demo Integrations**: `RP1/README.md` indexes `AMP`, `BeyondMimic`, `Parkour` (inside `robolab/tasks/manager_based/`), `MimicLite`, `UFO`, `P-BFM`, `I-BFM` *(RP1 support coming soon)*, `PredActor` *(RP1 support coming soon)*, and `INTACT-JEPA` *(RP1 support coming soon)*, plus 6 papers including `VIStream` and `From Hitter to Player`.
2. **ROBOTO_ORIGIN / RPO (`roboto_origin`)**:
   - Earlier DIY-manufacturable open-source humanoid (`Atom01` historical naming in internal paths) aggregated across 8 snapshot modules (`rpo_hardware`, `rpo_description`, `rpo_appearance`, `roboparty_firmware`, `roboparty_train`, `roboparty_deploy`, `roboparty_navigation`, `roboparty_xr_teleop`).
   - Listed in `roboparty.com/documents/party-os?doc=introduction&lang=en` as **`Sim2Real (ROBOTO_ORIGIN)`**, pairing Isaac Lab RL + MuJoCo Sim2Sim + ROS 2 Humble FastDDS RT-Linux ONNX Runtime deployment.
3. **Subsystems & Training Extensions (`ROMOMO`, `rp_dexhand`, `robolab`, `legged_lab`)**:
   - `ROMOMO`: Standardized 48 V inner-rotor planetary joint modules (`RMM*` and `EDU*` lines) sharing a CAN-FD protocol.
   - `rp_dexhand`: Quick-change 5-finger dexterous hand (`DH116` / `DH116S`) with worm-gear transmission, Windows setup/gesture tools, and `roboparty_dexhand` C++/Python/ROS 2 Jazzy (`rphand_ros`) SDK.
   - `robolab` & `legged_lab`: Isaac Lab RL extensions (`robolab` for RPO/RP1 `AMP`/`BeyondMimic`/`Parkour`; `legged_lab` derived from `zitongbai/legged_lab` for `Atom01` short/long base link and `Unitree G1` `DeepMimic`/`AMP` + MuJoCo Sim2Sim).

---

## Humanoid Physical Grounding

All figures below are reported directly from RoboParty product documentation and repository READMEs (`literature-claim`):

| Platform / Subsystem | Embodiment & DoF | Kinematics / Actuation / Battery | Simulators & Training Rates | Deployment Compute, Bus & Control Rates |
| --- | --- | --- | --- | --- |
| **RP1 / RP1 Pro** (`RP1`, `roboto-01`) | `1.35 m`, `~39 kg` (RP1) / `~41 kg` (RP1 Pro); `24` DoF (RP1: 0 head, 5/arm, 2 waist, 6/leg) or `30` DoF (RP1 Pro: 2 head, 7/arm, 2 waist, 6/leg); `RP1/README.md` cites `24, 28, 30, 42` DoF variants | 4 in-house `ROMOMO` two-stage planetary modules (`160 N*m` peak on 100 mm OD), `<=4 m/s`, `3 kg` payload, `50 mm` step, `30 deg` slope; dual hot-swap `6 Ah` (`3 h` run, `1.5 h` charge) | `roboparty_train`: Isaac Lab (`MJWarp` Newton `1.6.1` or `PhysX`); `AMP` `120 Hz` `.pkl`, `BeyondMimic` `50 Hz` `.npz` (`126`-dim obs for 24-DoF BeyondMimic; `243`-dim 24-DoF / `930`-dim 28-DoF velocity obs) | `RK3588` (+`A733` on Pro, optional `Orin NX 16G`), 6-axis IMU, optional D435i / 3D LiDAR; ROS 2 Humble/Jazzy (`roboparty_deploy`); **`500 Hz`** action decoding + serial-link solving |
| **ROBOTO_ORIGIN (RPO)** (`roboto_origin`, `roboto-origin`) | `1.25 m`, `34 kg`, `23 DoF` (thigh `250 mm`, shank `300 mm`, arm `440 mm`, parallel ankles) | `~3 m/s`, `120 N*m` leg peak / `27 N*m` arm peak, `48 V 15 Ah` (`>2 h`), optional D435i + 3D LiDAR | `roboto_origin` README: Isaac Sim `4.5.0`, Isaac Lab `2.1.1`, MuJoCo Sim2Sim | `Orange Pi 5 Plus` (RT kernel `5.10`) or `RDK X5` (kernel `6.1.83`), ROS 2 Humble + FastDDS + ONNX Runtime; **`200 Hz`** over 4 CAN buses (`~33%` load) |
| **ROMOMO** (`ROMOMO`) | 8 actuator modules (`RMM10062/6562/8463/5552`, `EDU5552/5747/5757/12055`) | `48 V`, ratios `9–42`, peak torques `7–160 N*m` (`RMM10062-2E`: `44` rated / `160 N*m` peak, `80/130 RPM`) | STEP 3D CAD + spec PDFs only | CAN-FD protocol (`CANFD协议手册.pdf`) + Windows host tool |
| **RP Hand (`DH116S`)** (`rp_dexhand`) | 5 fingers, `11` mechanical DoF (`6` active + `5` mimic/coupled), `17` links | `147.54 x 73.53 x 26.35 mm`, `379 +- 10 g`, worm gear | URDF (`package://DH116S-*`), MJCF, Parasolid `X_T` CAD | CAN-FD; SDK targets `0..10000` travel units, IDs `1..6`, `100 ms` `get_state()` validity; ROS 2 Jazzy `rphand_ros` |
| **Legged Lab** (`legged_lab`) | `Atom01` (short & long base link) + `Unitree G1` | Uses `GMR` retargeting (`g1_29dof.yaml`) | Isaac Sim `5.1.0`, Isaac Lab `2.3.1`, RSL-RL `3.2.0`, MuJoCo Sim2Sim script | Simulation & Sim2Sim focused |

> [!WARNING] Cross-Source Version & Readiness Mismatches (`roboparty_train` & `RP1` configs)
> 1. **Isaac Lab / Python Version Drift**: `Roboparty/roboparty_train/README.md` specifies `Python 3.12`, `Isaac Lab 3.0.0 GA` (`MJWarp` Newton `1.6.1` or `Isaac Sim 6.2`), and `RSL-RL 5.5.1`, whereas `roboparty.com/documents/roboto-01?doc=training/index` pins `roboparty_train@613193a725b5` to `Python 3.11`, `Isaac Sim 5.1.0`, `Isaac Lab 2.3.2`, `RoboLab 1.0.0`, and `RSL-RL 3.3.0`.
> 2. **RP1 Policy / DoF Coverage**: `roboto-01` docs state `rp1/default` (`28` DoF) is **missing `models/policy.onnx`**, `rp1_24dof/ufo` is **missing `FBcprAuxModel.onnx` and `latents/zs_66.npz`**, dedicated `28`-DoF training tasks are not yet added, and `30/42`-DoF pipelines are unavailable.
> 3. **RP Hand Joint-Order & Units Caution**: `rp_dexhand/docs/en/sdk.md` warns that the SDK 6-channel order is source-defined (`0..10000` travel units) rather than calibrated to URDF radians, and some URDF effort/velocity fields are `0`.

---

## Shipped vs. Unshipped Artifacts & Evidence Summary

- **Shipped Hardware & CAD**: `rp1_hardware` (`RP1.3.4` SolidWorks/Parasolid/drawings/PCB/BOMs for 5-DoF and 7-DoF arm variants), `rpo_hardware`, `ROMOMO` (8 module specs + STEP CAD; Pre-DV test docs + test reports specifically for `RMM10062-2E` and `RMM6562-2E`), `rp_dexhand` (`DH116`/`DH116S` URDF/MJCF/CAD).
- **Shipped Software & Firmware**: `RP1_firmware` (Linux BSP, HPM USB-CANFD bridge, APT repo), `roboparty_deploy` (ROS 2 C++/Python SDK, `rp1_24dof/default` and `rp1_24dof/beyondmimic` config paths), `roboparty_train` + `robolab` + `legged_lab`, `roboparty_dexhand`.
- **Unshipped / Missing Artifacts**: `ROMOMO` firmware/source code (intentionally excluded from repo); `RP1` `28`-DoF `policy.onnx`, `rp1_24dof/ufo` ONNX/latents, and `30/42`-DoF training/deploy pipelines; `robolab` and `RP1_description` root READMEs. No standardized quantitative locomotion benchmark table is published in the `RP1` or `roboto_origin` docs (docs report qualitative walking/running and vaulting demos only).
