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
  - "https://roboparty.com/documents/roboto-01?doc=white-paper%2Fintro&lang=en"
  - "https://roboparty.com/documents/roboto-01?doc=tech-report&lang=en"
  - "https://roboparty.com/downloads/rp1/white-paper-20261028-v1/RP1_White_Paper_EN.pdf"
  - "https://roboparty.com/documents/roboto-01?doc=overview%2Fintroduction&lang=en"
  - "https://roboparty.com/documents/roboto-01?doc=hardware%2Fcad&lang=en"
  - "https://roboparty.com/documents/roboto-01?doc=hardware%2Fbom&lang=en"
  - "https://roboparty.com/documents/roboto-01?doc=hardware%2Fbom-7dof&lang=en"
  - "https://roboparty.com/documents/roboto-01?doc=sdk%2Fimu&lang=en"
  - "https://roboparty.com/documents/roboto-01?doc=sdk%2Fmotors&lang=en"
  - "https://roboparty.com/documents/roboto-01?doc=sdk%2Frobot&lang=en"
  - "https://roboparty.com/documents/roboto-01?doc=sdk%2Fros2&lang=en"
  - "https://roboparty.com/documents/roboto-01?doc=sdk%2Fcamera&lang=en"
  - "https://roboparty.com/documents/roboto-01?doc=sdk%2Fhand&lang=en"
  - "https://roboparty.com/documents/roboto-01?doc=training%2Findex&lang=en"
  - "https://roboparty.com/documents/roboto-01?doc=training%2Fexport&lang=en"
  - "https://roboparty.com/documents/roboto-01?doc=deployment%2Findex&lang=en"
  - "https://roboparty.com/documents/roboto-01?doc=examples%2Fcatalog&lang=en"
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
  - "https://roboparty.com/docs/roboto-01/white-paper/intro/ (HTTP 308 -> /docs/roboto-01/white-paper/intro -> HTTP 302 -> https://roboparty.com/; superseded by /documents/roboto-01?doc=white-paper%2Fintro&lang=en and RP1_White_Paper_EN.pdf)"
  - "RoboParty internal unpublished references cited in White Paper Appendix D/G ([8] Zhao 2026 SolidWorks-to-URDF doc, [14] P-BFM/I-BFM materials, [15] INTACT materials, [21] RP1 CAD/BOM/PCB/arm-test/reliability_v1 package)"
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
  - "../sources/paper-rp1-white-paper.md"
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
> **Maturity**: `upstream-fork` (no local Ark Nexus checkout or local parity proof; `evidence_tier: literature-claim` compiled strictly from repository READMEs, official RoboParty documentation, and the 58-page [RP1 White Paper](../sources/paper-rp1-white-paper.md) (`RP1_White_Paper_EN.pdf`, October 2026) without inspecting `.py`, `.cpp`, `.cu`, or `.rs` source files).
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

> [!WARNING] Cross-Source Version, Spec & Readiness Mismatches (`RP1 White Paper` vs. Portal & GitHub)
> 1. **DoF Counts & Pipeline Readiness (`24` vs. `28` vs. `30` vs. `42` DoF)**: The [RP1 White Paper](../sources/paper-rp1-white-paper.md) defines a `24`-DoF body (`39.1093 kg` URDF mass, `5`-DoF arms) and `28`-DoF body (`40.7264 kg`, `7`-DoF arms), plus `+2` head (`30` active DoF) and `+12` dual `6`-axis RP Hands (`42` active DoF, excluding passive finger DoF). `RP1/README.md` lists `24/28/30/42` variants, whereas `roboto-01?doc=overview/introduction` splits them into `RP1` (`24` active DoF, `~39 kg`, `500 mm` arm) and `RP1 Pro` (`30` active DoF, `~41 kg`, `670 mm` arm). White Paper Table 1.7 also leaves **waist yaw/roll ROM as `TBD`**, and while Table 4.4 records `28`-DoF WBI teleoperation, `roboto-01` training/deployment docs confirm only `24`-DoF (`RP1.3-Flat`, `RP1.3-Rough`, `RP1.3-BeyondMimic`, `126`-dim obs) is wired end-to-end: `rp1/default` (`28`-DoF, `930`-dim 10-frame `frame_major` obs) is **missing `models/policy.onnx`**, has no dedicated `28`-DoF training/Sim2Sim tasks, `rp1_24dof/ufo` is **missing `FBcprAuxModel.onnx` and `latents/zs_66.npz`**, and `30/42`-DoF pipelines are unavailable.
> 2. **Control Frequency & CAN-FD Bus Count**: White Paper Sec 3.1.1 states the packaged configuration runs at **`250 Hz` control (`4 ms`) / `50 Hz` policy (`20 ms`)**, whereas Sec 3.1.2 models a **`500 Hz` CAN/USB communication budget**, Sec 2.3 illustrates **`1 kHz` CAN-FD payload rates**, and `RP1/README.md` SVG depicts **`500 Hz` action decoding + serial-link solving**. Similarly, White Paper Sec 2.1/2.3 specify **`4` USB-to-CAN-FD segments (`CAN0–CAN3`: `7/7/7/7` or `7/7/5/5` motors)**, whereas `roboto-01?doc=hardware/cad` (`#数据与控制`) lists **`5 CANFD channels`** on `RBE-MAIN-RK3588S` (and `sdk/imu` references `can4`).
> 3. **Compute, Battery, Limb Geometry & Payload Claims**: White Paper Sec 2.2.2 names only an **`RK3588` (`8 GB RAM`, `32 GB eMMC`)** host + generic extension computers, while `roboto-01` portal docs add a **`480 MHz` real-time MCU** (`6 TOPS NPU`, `RBE-MAIN-RK3588S`), **`RK3588 x1 + A733`** on `RP1 Pro`, and optional **`Jetson Orin NX 16G`** on `BACKHUB`. White Paper Sec 2.4.1 specifies a **`13S2P` `46.8 V` `10 Ah` (`~500 Wh`)** main pack + `30 V` `8S1P` `~450 mAh` backup (`>120 s` swap), whereas `overview/introduction` lists **`6 Ah` dual batteries (`3 h` run, `1.5 h` charge)**. For leg geometry, `overview/introduction` lists `250 mm` thigh / `300 mm` shank (matching RPO), whereas White Paper Fig 1.17 URDF zero-pose sagittal projection gives **`355.038 mm` (hip pitch to knee) and `306.931 mm` (knee to functional ankle pitch)**. For payload, `overview/introduction` advertises **`3 kg`**, whereas White Paper Sec 6 tested 7-DoF single-arm trajectories at **`2.5 kg` (`125.7 min`), `3.5 kg` (`120.0 min`), and `5.5 kg` (`10 min` short-duration)**, explicitly noting `5.5 kg` is **not** a continuous-duty rating.
> 4. **ROMOMO & RP Hand Spec Drift**: White Paper Table 1.6 lists `5552/6562/8463/10062` (`8463` at `80 N*m` peak, `10062` at `156 rpm` no-load, `5552` at `130/160 rpm`), whereas Sec 1.6.1 cites `5757/6562/8462/10062` (`67 N*m` for `8462`, `165 N*m` for `10062`, `75 N*m` doubled parallel ankle for `6562`), and `Roboparty/ROMOMO` README lists `RMM8463-2E` at **`68 N*m` peak**, `RMM10062-2E` at `130 RPM`, and `RMM5552-2C` at `153/189 RPM`. On `RP Hand`, White Paper Appendix C explicitly flags an internal contradiction (**linkage transmission** in prose vs. **worm gear** in Table C.1); `rp_dexhand/docs/en/sdk.md` and `sdk/hand` warn that the 6-channel order uses encoder counts/`0..10000` travel units rather than calibrated URDF radians, `roboparty_dexhand` standalone (`Ubuntu 24.04` / `Python 3.12`) differs from ROS 2 (`Ubuntu 22.04` / `Python 3.10` / Humble), and `/dexhand_{left,right}/cmd` omits state/`/joint_states` feedback and allows homing bypass.
> 5. **Isaac Lab / Python Version Drift**: White Paper Sec 4.2 (`Isaac Lab 3.0` / `3.0.0-EA` Newton/MJWarp benchmarks) aligns with `Roboparty/roboparty_train/README.md` (`Python 3.12`, `Isaac Lab 3.0.0 GA` with `MJWarp` Newton `1.6.1` or `Isaac Sim 6.2`, `RSL-RL 5.5.1`), whereas `roboparty.com/documents/roboto-01?doc=training/index` pins `roboparty_train@613193a725b5` to `Python 3.11`, `Isaac Sim 5.1.0`, `Isaac Lab 2.3.2`, `RoboLab 1.0.0`, and `RSL-RL 3.3.0`.

---

## RP1.3 White Paper Engineering Specifications (`literature-claim`)

Synthesized from the 58-page [RP1 White Paper](../sources/paper-rp1-white-paper.md) (`RP1_White_Paper_EN.pdf`, October 2026) and companion `roboto-01` portal docs:

### 1. Mechanical Structure, Kinematics & CAD-to-URDF

- **Configurations & ROM (Tables 1.1, 1.7)**: `24`-DoF (`39.1093 kg`) and `28`-DoF (`40.7264 kg`) bodies share `2x6`-DoF legs + `2`-DoF waist (`roll`, `yaw`, `TBD` in Table 1.7; no waist pitch). Arm ROM (`J1–J7`): shoulder pitch `+135/-195°`, shoulder roll `+171/-27°`, shoulder yaw `±165°`, elbow `+71/-91°` (`162°`), wrist roll `±147°`, wrist yaw `±85°`, wrist pitch `±70°`. Leg ROM: `hip_pitch ±164°`, `hip_roll +149/-42.5°`, `hip_yaw ±158.5°`, `knee +4/-162.5°`, `ankle_pitch +35/-45°` (Fig 1.18/1.19 captions `+45°` dorsi / `-35°` plantar), `ankle_roll ±15°`.
- **Hip & Ankle Kinematics (Sec 1.5, 4.3.3)**: Uses **`FAR` (`Pitch -> Roll -> Yaw`)** serial hip order with a **`61 mm` lowered roll offset** in CAD Fig 1.14; projected arm spacing is `225.816 mm` (S–E) and `232.488 mm` (E–Wp), and ankle reference heights are `63.92 mm` (pitch) and `45.00 mm` (roll) above `AL7075` foot plates. The `RP1.3.4` closed-loop parallel ankle solves loop constraints $b_i(q) = R_y(p)(a + R_x(r)(b_{i0} - a))$ and $d_i(\vartheta_i)$ analytically (`Eqs. 5–7`), maps velocities/torques via $J_{m\to q} = G_q^{-1} G_m$ and $\tau_m = J_{m\to q}^T \tau_q$ (`Eqs. 8–9`), recovers FK iteratively with $\eta = 0.5$ (`Eq. 10`), and maps joint-space PD to motor torques (`Eq. 11`).
- **Actuation, Materials & URDF Simplification**: Selects inner-rotor + two-stage `NGW` planetary `ROMOMO` modules (`>0.97` single-stage eff, `10–15 arcmin` planetary backlash) with split-clamp mounts (`5-min` unmeasured replacement target) and hollow cable bores (`4.5 mm` / `7.5 mm`). Material tiers: `AL6061-T6` (torso/limbs), `AL7075` (foot plates), `Steel` (stops/u-joints), engineering polymers (shells/insulation). SolidWorks-to-URDF applies two-stage collision simplification (CAD feature suppression + QEM mesh decimation preserving foot edges and joint clearances).

### 2. Electrical Architecture, CAN-FD Layout & Power Protection

- **PCB Stack (Table 2.1, `hardware/cad`)**: `MAIN` (`RBE-MAIN-RK3588S`, `YCL.E000278` `V1.6.1pro`, **6-layer**) and `BACKHUB` (`RBE_PWR_BACKHUB`, `YCL.E000191` `V2.1`, **6-layer**) carry parallel `48 V` power and link via `USB 3.0 FPC` (`V1.0`) + `1000BASE-T` (`ETH1/ETH2`); `HOTSWAP` (`V2.0`) and `HANDPlusPro` (`V1.0`) use **4 layers**; `MCAP` (`V3.1`) uses **2 layers**. Target impedances: `120 Ω` diff (CAN-FD), `90 Ω` diff (USB), `100 Ω` diff (GbE), `50 Ω` single-ended (`~54 Ω` FR4 microstrip calc).
- **Capacitor Buffering & Soft-Start (calculated)**: `5,000 µF` per leg = **`10,000 µF` total** (`11.5 J` @ `48 V`; `~3.5 J` usable down to `40 V`, `~7 ms` for `500 W` transient deficit); MOSFET RC soft-start (`~198 kΩ` × `100 nF`, $\tau \approx 20\text{ ms}$) limits theoretical `960 A` (`48 V / 50 mΩ`) inrush.
- **Battery Hot-Swap & E-Stop**: `13S2P` ternary-Li main pack (`46.8 V` nom, `54.6 V` max, `39 V` cutoff, `10 Ah` typ / `9.8 Ah` min, `~500 Wh`, `30 A` cont / `80 A` 1 s peak, OCP `50 A/3 s`, `80 A/1 s`, `140 A/250 ms`) + `30 V` `8S1P` pouch backup (`30.4 V`, `~450 mAh`, `~15 Wh`, ideal-diode switchover, **`>120 s` test record** vs. `120 s` @ `100 W` budget). Three-path E-stop (`wired`, `433 MHz`, `software`) asserts `Drive Disable` (illustrative `0.35 m` / `0.55 m` stopping distance at `1.0 m/s`, `2.0 m/s^2` for `0.1 s` / `0.3 s` latency).

### 3. Compute, Embedded Software, ROS 2 & Depth Perception Pipeline

- **Embedded Budget & BSP (Sec 3.1–3.3)**: Four layers (`Application -> Drivers -> SocketCAN -> USB-CAN-FD bridge`). At `500 Hz` with `7` motors/bus (`1 × 64 B` batched cmd + `7 × 12 B` fb, `1 Mbit/s` arb / `5 Mbit/s` data), CAN application payload is `74 kB/s` (`236.8 µs / 2,000 µs = 11.84%` payload-only occupancy) and USB HS traffic (`76 B` encapsulated + echo) is `342 kB/s = 2.736 Mbit/s` (`~0.57%` of `480 Mbit/s`). `Armbian` RT BSP (`gs_usb` RX patch, `RoboPi2`/`RDK X5`/`Orange Pi`/`Radxa`/`NanoPi`) + GitHub Actions Debian/APT OTA (`robopi-config`) + `robopi-analyze` (`8` log streams, SHA-256 archives).
- **Device SDKs & ROS 2 (`sdk/imu`, `sdk/motors`, `sdk/robot`, `sdk/ros2`)**: `imu_py` (`HIPNUC`, `wxyz` quat), `motors_py` (`DM/EVO/LRO/RP/XYN`, `NONE/MIT/POS/SPD`, `8`-slot Python `motors_mit_cmd` cap), `robot_py.RobotInterface` (`robot.yaml`, `urdf2motor`, `close_chain_motor_idx`). ROS 2 inference uses `KeepLast(1)` / `best_effort` / `volatile` QoS: subscribes `/joy`, `/cmd_vel`, conditional `perception_obs_topic`, `/joint_ref_states`; publishes `/action`, `/joint_states`, `/imu` (`linear_acceleration` unpopulated); exposes `std_srvs/srv/Trigger` (`init_motors`, `deinit_motors`, `start_inference`, `stop_inference`, `read_joints`, `read_imu`, `refresh_joints`, `reset_joints`, `set_zeros`, `clear_errors`).
- **Depth Perception Pipeline (`sdk/camera`)**: C++ `DepthProvider(rclcpp::Node&, Ort::Env&, std::size_t)` + ROS 2 `depth_node` (`std_msgs/Float32MultiArray`, `clear_depth_history` `Trigger`; **no Python camera SDK yet**). Default config runs at **`50.0 Hz`** (`/camera/camera/depth/image_rect_raw` -> `encoder.onnx` `128`-dim output -> `/depth_obs`, with `D435i` launch files), explicitly scoped to **RPO parkour** and requiring a matching perception policy before RP1 use.
- **Training, Sys-ID & WBI (Sec 4)**: `Isaac Lab 3.0-EA` upstream benchmark notes `Newton/MJWarp` `2.24x` (Direct) and `2.08x` (Manager) throughput over `PhysX` at `8,192` envs; `Eq. 2` enforces a 4-quadrant torque-speed envelope; **PACE** (`Eq. 3`) runs fixed-base `CMA-ES` sys-ID for added inertia, friction, encoder offset, and discrete delay; `WBI` records `1600×1300` stereo ego video + `28`-DoF states/targets + `35` WB values + `6`/hand (`5 kg` bucket curl via VR/Noitom `Pnlink-FB-G`).

### 4. Module-Level Endurance & Upper-Limb Payload Test Data (Section 6)

Reports **`~900 h`** aggregate module-bench runtime (`~205 h` single-arm, `~251 h` upper-body, `~230 h` single-leg, `~217 h` lower-body — non-continuous, excluding parallel runs, cooling, maintenance, and prototype swaps) archived via `reliability_v1` (`SQLite` local staging + chunked upload -> `PostgreSQL` hashes + read-only raw CSVs):

| Validation Item | Test Conditions | Recorded Physical Outcome | Scope / Caveat |
| --- | --- | --- | --- |
| Periodic upper-limb swing | Unloaded; `3 m/s` simulated running poses; `8 h/session` | **`120 h` cumulative**, `0` recorded faults | Inspects harness wear & clearance; not loaded MTBF |
| Repeated leg squatting | **`60 kg` load** (~3× upper-body mass); plus separate `50 kg` trace (Fig 6.3) | **`8 h` continuous**, **`>100 h` cumulative** (`61.94 min` @ `50 kg`) | Module bench with guide frame & fall arrest |
| Single-arm dynamic load (`2.5 kg`) | 7-DoF left arm; CoM `11 cm` from J7; `8` task classes; **`1.5×` speed** (`2.25×` accel) | **`125.7 min` continuous**, `0` joint faults | Sustained dynamic task trajectories |
| Single-arm dynamic load (`3.5 kg`) | 7-DoF left arm; CoM `11 cm` from J7; `4` task classes; **`1.5×` speed** | **`120.0 min` continuous**, `0` joint faults | Sustained dynamic task trajectories |
| Single-arm dynamic load (`5.5 kg`) | 7-DoF left arm; CoM `11 cm` from J7; `4` task classes; **`1.5×` speed** | **`10 min` short-duration**, `0` joint faults | Explicitly **not** a continuous-duty payload rating |

---

## Shipped vs. Unshipped Artifacts & Evidence Summary

- **Shipped Hardware & CAD**: `rp1_hardware` (`RP1.3.4` SolidWorks/Parasolid/drawings/PCB/BOMs for 5-DoF and 7-DoF arm variants), `rpo_hardware`, `ROMOMO` (8 module specs + STEP CAD; Pre-DV test docs + test reports specifically for `RMM10062-2E` and `RMM6562-2E`), `rp_dexhand` (`DH116`/`DH116S` URDF/MJCF/CAD).
- **Shipped Software & Firmware**: `RP1_firmware` (Linux BSP, HPM USB-CANFD bridge, APT repo), `roboparty_deploy` (ROS 2 C++/Python SDK, `rp1_24dof/default` and `rp1_24dof/beyondmimic` config paths), `roboparty_train` + `robolab` + `legged_lab`, `roboparty_dexhand`, plus the 58-page [RP1 White Paper](../sources/paper-rp1-white-paper.md) (`RP1_White_Paper_EN.pdf`).
- **Unshipped / Missing Artifacts**: `ROMOMO` firmware/source code (intentionally excluded from repo); `RP1` `28`-DoF `policy.onnx`, `rp1_24dof/ufo` ONNX/latents, and `30/42`-DoF training/deploy pipelines; `robolab` and `RP1_description` root READMEs; Python camera SDK (`DepthProvider` is C++/ROS 2 RPO-parkour only); internal unpublished White Paper evidence `[8, 14, 15, 21]` (`reliability_v1`, physical SOPs/rollback docs). No standardized whole-robot locomotion benchmark table is published (`Section 6` provides module-bench endurance/payload data only).
