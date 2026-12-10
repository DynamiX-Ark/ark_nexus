---
title: "Embodiment: Unitree G1, RoboParty RP1 & RealSense D435i"
type: embodiment
status: active
confidence: high
evidence_tier: code-inspected
created: 2026-12-07
updated: 2026-12-10
last_verified: 2026-12-10
verified_at: 2026-12-10
maturity: "hardware-target"
sources_read:
  - "docs/wiki/raw/articles/2026-12-10-party-os-roboparty-hardware-platforms.md"
  - "docs/wiki/raw/repos/2026-12-10-party-os-catalog.md"
  - "docs/wiki/projects/roboparty-hardware-platforms.md"
  - "docs/wiki/raw/articles/2026-12-10-party-os-i-bfm.md"
  - "docs/wiki/raw/articles/2026-12-10-party-os-p-bfm.md"
  - "docs/wiki/raw/articles/2026-12-10-party-os-predactor.md"
  - "docs/wiki/raw/articles/2026-12-10-party-os-ufo-bfm.md"
  - "docs/wiki/raw/articles/2026-12-10-party-os-party-mimic.md"
  - "docs/wiki/raw/articles/2026-12-10-party-os-mimic-lite.md"
  - "docs/wiki/raw/articles/2026-12-10-party-os-hhtools-and-retargeting.md"
  - "docs/wiki/raw/articles/2026-12-10-party-os-roboras.md"
  - "docs/wiki/raw/articles/2026-12-10-party-os-roboparty-agent-infra.md"
sources_inaccessible:
  - "https://raw.githubusercontent.com/Roboparty/robolab/master/README.md (404 - repository has no root README.md)"
  - "https://raw.githubusercontent.com/Roboparty/RP1_description/main/README.md (404 - repository has no root README.md)"
  - "https://lab.roboparty.com/en/projects/rp1 (404)"
  - "https://lab.roboparty.com/en/projects/romomo (404)"
  - "Vendor LuMo B002 Python protobuf module (LusterFrameStruct_pb2.py) in I-BFM"
  - "RP1 28-DoF models/policy.onnx and rp1_24dof/ufo FBcprAuxModel.onnx / latents/zs_66.npz"
supersedes: []
superseded_by: null
repo_refs:
  menagerie_lite: "1ff2506"
  motion_studio: "83fbe0f"
  mimic_portal: "5dfda1d"
sources:
  - "../sources/org-baseline-2026-12-07.md"
  - "../sources/party-os-roboparty-hardware-platforms.md"
  - "../sources/party-os-catalog-2026.md"
related_adrs: []
relations:
  depends_on:
    - "../projects/menagerie-lite.md"
  applies_to:
    - "../projects/motion-studio.md"
    - "../projects/mimic-portal.md"
    - "../projects/roboparty-hardware-platforms.md"
    - "../projects/party-mimic.md"
    - "../projects/mimic-lite.md"
    - "../projects/ufo-bfm.md"
    - "../projects/predactor.md"
    - "../projects/p-bfm.md"
    - "../projects/i-bfm.md"
    - "../projects/roboras.md"
    - "../projects/hhtools-and-retargeting.md"
    - "../projects/roboparty-agent-infra.md"
---

# Embodiment: Unitree G1, RoboParty RP1 & RealSense D435i

Alongside [Dobot Lumo](lumo-29dof.md), DynamiX Ark uses **Unitree G1**, **RoboParty RP1**, and **RealSense D435i** as cross-project reference embodiments and sensor descriptions.

## Model Variants & Provenance

| Platform | Variant / Location | DoF / Actuators | Compiled Counts / Notes | Used In |
| --- | --- | --- | --- | --- |
| **Unitree G1 (Standard)** | `menagerie_lite/unitree_g1/g1.xml` | 29 body joints, fixed rubber hands | `nq=36, nv=35, nu=29`, mass `33.341142 kg`; 29 position servos (`kp=500`, `dampratio=1`); `implicitfast`, `0.002 s` timestep, armature `0.01`, `stand` keyframe. Byte-identical to MuJoCo Menagerie `370c4396` (`2026-11-10`). | [Menagerie Lite](../projects/menagerie-lite.md) |
| **Unitree G1 (Box Feet)** | `menagerie_lite/unitree_g1/unitree_g1_29dof_box_feet.xml` | 29 motor torques (Nm) | `nq=36, nv=35, nu=29`, mass `33.341142 kg`; ProtoMotions collision/control configuration. | [Menagerie Lite](../projects/menagerie-lite.md), [Motion Studio](../projects/motion-studio.md) |
| **Unitree G1 (MimicPortal)** | `mimic_portal` `--robot g1mj` / `g1` (`checkpoints/g1_mlp.pt`) | 29 body joints | Upstream baseline checkpoint (`12k` iterations) and LAFAN1 G1 benchmark clips (`data/lafan1_g1/`). | [MimicPortal](../projects/mimic-portal.md) |
| **RoboParty RP1 & RP1 + DH116S** | `mimic_portal` `--robot rp1` (`assets/rp1_28dof_mjlab/`, `assets/rp1_dh116s/`) | 28 body / +DH116S hands | Upstream baseline `checkpoints/rp1_mlp.pt` (`12k` iterations) and `rp1_dh116s_g3.{onnx,yaml,pt}` (`sparse5` grasping). | [MimicPortal](../projects/mimic-portal.md) |
| **RealSense D435i** | `menagerie_lite/realsense_d435i/d435i.xml` | 0 (sensor fixture) | Derived from ROS URDF (`_d435i.urdf.xacro`) via Blender + `obj2mjcf` (Apache-2.0). | [Menagerie Lite](../projects/menagerie-lite.md) |

## Joint Ordering, Frames & Rates

- **G1 vs Lumo fixed-head distinction**: In `mimicportal.motion.sparse5_bodies`, neither G1 nor RP1 has a moving head link (`head` maps to `torso_link` on G1 and `waist_yaw_link` on RP1); similarly, Lumo fuses `head_link` into `torso_link`.
- **G1 cross-repo role**: Serves as the baseline reproduction target in Motion Studio (`scripts/reproduce_umr_g1.py`), the `120 Hz` R2R trajectory corpus (`MotionDecode`), and `I-BFM` deployment example (`deploy/g1_carry_box_166m`).

## Consumer Overrides & Cross-Repo Mismatches

> [!WARNING] Cross-Repo Mismatch / Open Gap: Control Mode Differences on Identical Kinematics
> Both `unitree_g1/g1.xml` and `unitree_g1/unitree_g1_29dof_box_feet.xml` compile to `nq=36, nv=35, nu=29`, yet `g1.xml` expects **29 position targets (rad)** while `unitree_g1_29dof_box_feet.xml` expects **29 motor torques (Nm)** and uses different foot collision geometry. Verify controller expectations before swapping models.

## Party OS RP1 & Unitree G1 Hardware & Controller Specifications (Literature / Upstream Claims)

> [!NOTE] Evidence Tier Boundary (`code-inspected` vs. `literature-claim`)
> The sections above record **locally `code-inspected`** MJCF/checkpoint specs pinned to `menagerie_lite@1ff2506`, `motion_studio@83fbe0f`, and `mimic_portal@5dfda1d`. All specifications below are **`literature-claim`** figures compiled from RoboParty documentation, READMEs, and technical papers (see [RoboParty Hardware Platforms](../projects/roboparty-hardware-platforms.md) and [RoboParty Hardware Platforms Source](../sources/party-os-roboparty-hardware-platforms.md)) without local hardware validation or implementation-source inspection.

### Party OS RP1 / RP1 Pro, RP Hand & ROBOTO_ORIGIN Hardware Specs (`literature-claim`)

- **RP1 & RP1 Pro (`Roboparty/RP1`, `roboparty.com/documents/roboto-01`, `roboparty_train`, `roboparty_deploy`)**:
  - **Dimensions & Mass**: Standing height `1.35 m` (`1350 x 450 x 200 mm`), weight `~39 kg` (RP1) / `~41 kg` (RP1 Pro); thigh `250 mm`, shank `300 mm`, single-arm `500 mm` (RP1) / `670 mm` (RP1 Pro).
  - **DoF Variants**: `24` active DoF (RP1: `0` head, `5`/arm, `2` waist, `6`/leg, dummy hands) and `30` active DoF (RP1 Pro: `2` head, `7`/arm, `2` waist, `6`/leg; `42` DoF total when paired with `6`-active-DoF dexterous hands); `RP1/README.md` lists `24`, `28`, `30`, and `42` DoF variants.
  - **Actuation & Dynamic Envelope**: `4` in-house two-stage planetary inner-rotor `ROMOMO` joint modules (`48 V`; peak `160 N*m` on the `100 mm` OD `RMM10062-2E`), max running speed `<=4 m/s`, `3 kg` payload, `50 mm` max step height, `30 deg` slope, dual hot-swappable `6 Ah` batteries (`3 h` runtime, `1.5 h` charge, `140 W` USB-C/magnetic).
  - **Compute & Sensors**: `RK3588 x1` (RP1) or `RK3588 x1 + A733` (RP1 Pro), optional `Jetson Orin NX 16G`, `6-axis IMU`, optional `Intel RealSense D435i`, and interchangeable heads (locomotion, D435i + 3D LiDAR perception, interaction, stereo RGB data-collection).
  - **Real-Time Control, PD Gains & Policy I/O**: `RP1/README.md` specifies **`500 Hz`** action decoding + serial-link solving. In `I-BFM` (`configs/robots/rp1_28dof_official_pd.yaml` on `rp1_3_2` XML), official `Roboparty/robolab@45cdc13` PD gains map to **`kp=120/35/25/12.5`** and **`kd=7.5/2.5/1.5/0.75`**. `roboparty_train` converts `hhtools` CSV/PKL at `120 Hz` (AMP `.pkl`) or `50 Hz` (BeyondMimic `.npz`); `rp1_24dof/beyondmimic` uses `126`-dim single-frame obs / `24`-dim actions (`243`-dim velocity obs), whereas `rp1/default` (`28`-dim actions, `930`-dim history obs) lacks `models/policy.onnx`, `rp1_24dof/ufo` lacks `FBcprAuxModel.onnx` and `latents/zs_66.npz`, and `30`/`42`-DoF training/deploy configs are not yet available.
- **RP Hand `DH116S` (`Roboparty/rp_dexhand`)**:
  - `5` fingers, **`11` mechanical DoF** (`6` active axes: `finger11`, `finger12`, `finger21`, `finger31`, `finger41`, `finger51` + `5` passive/mimic coupled DoF), `17` links, `5` fixed joints, `147.54 x 73.53 x 26.35 mm`, `379 +- 10 g`, worm-gear transmission, CAN-FD.
  - SDK (`eb923ac`) uses `0..10000` travel units (source-defined channel order, not calibrated URDF radians), `0..3000` current limit, axis IDs `1..6`, and `100 ms` `get_state()` freshness threshold; ROS 2 Jazzy (`rphand_ros`) publishes custom device state rather than `joint_states`.
- **`ROBOTO_ORIGIN / RPO` Distinction (`Roboparty/roboto_origin`, `roboparty.com/documents/roboto-origin`)**:
  - Distinct smaller open-source DIY platform (`1.25 m`, `34 kg`, **`23` DoF** with parallel ankles, `~3 m/s`, `120 N*m` leg / `27 N*m` arm peak torque, `48 V 15 Ah` battery `>2 h`, optional `D435i` and 3D LiDAR), not interchangeable with RP1.
  - Runs **`200 Hz`** real-time control of `23` motors across **`4` CAN buses** (`~33%` bus load) on `Orange Pi 5 Plus` (RT kernel `5.10`) or `RDK X5` (kernel `6.1.83`) with ROS 2 Humble + FastDDS + ONNX Runtime (vs. RP1's `500 Hz` serial-link decoding).

### Unitree G1 & RP1 Controller Conventions Across Party OS (`literature-claim`)

Across Party OS stacks, **Unitree G1 (`29` DoF)** is the primary shared benchmark embodiment, while **RP1 (`24`/`28` DoF)** support varies sharply in history ordering, actuator configs, and sensor/MoCap dependencies:

| Party OS Stack | Unitree G1 Convention | RoboParty RP1 Convention | Control / Sensor / Readiness Notes |
| --- | --- | --- | --- |
| **[PartyMimic](../projects/party-mimic.md)** (`Roboparty/PartyMimic`) | `--robot g1mj` (`29` body DoF, `50 Hz`) | `--robot rp1` (`28` DoF) & `--robot rp1h` (`RP1 + rigid DH116S`: `28` body actions + `load_est[3]`, fingers unactuated) | `50 Hz`, `H=10` history (`proprio [H*90]`, `root_quat_hist [H*8]`, `ref_kp [11*6*7]`, `hold [H]`); `sparse5` maps pelvis, torso, wrists, ankles. |
| **[MimicLite](../projects/mimic-lite.md)** (`Roboparty/MimicLite`, [hhtools](../projects/hhtools-and-retargeting.md)) | `29` DoF (`50 Hz`, `0.08 s` / 4-frame lookahead, `0.4 m` root-drift truncation); `hhtools` `g1_29dof`, `GMR` `29`/`43` DoF | Drive bundles for `RP1 28-DoF` (`any4hdmi-rp1-lafan`) and `RP1 24-DoF` (`any4hdmi-rp1-lafan-24dof`); `hhtools` `roboto_01` (`28` DoF) | `hhtools` uses `up_axis="Z"`, `forward="+X"`, `xyzw` internal quats (`wxyz` in IsaacLab NPZ and `GMR`); `GMR` also supports `Roboparty Origin` (`23` DoF). |
| **[UFO / TeCH](../projects/ufo-bfm.md)** (`Roboparty/UFO`) | `configs/robots/g1_29dof.yaml`: `29` joints, `FP32+TF32`, **`newest-first`** history (`s in R^463`, `o_t in R^64`, `a in R^29`) | `configs/robots/rp1_3.yaml`: `24` joints, `BF16`, **`oldest-first`** history (DC motor envelope); `rpo.yaml` has `23` joints (`FB` only) | `200 Hz` sim / `50 Hz` control. `UFO/deploy` targets G1 only (rejects `oldest-first` history); RP1 deploys via `roboparty_deploy`; **RP1 TeCH has not been tested on physical hardware**. |
| **[PredActor](../projects/predactor.md)** (`Roboparty/PredActor`) | `29` actuated DoF, `30` bodies; `96-D x 4` proprioceptive obs -> `29-D` PD targets (`50 Hz`, `2`-step NS-DDIM on **Orin NX**: `16.790 ms` p50) | **Not supported / not tested** (`lab.roboparty.com` explicit caveat) | Internal `h=20` (`0.4 s`) `192-D -> 384-D` state trajectory stays internal; deploys without external MoCap or full-body state estimator. |
| **[P-BFM](../projects/p-bfm.md)** (`Roboparty/P-BFM`) | `g1_29dof.yaml`: `29` joints, `50 Hz` policy / `200 Hz` physics; **onboard RealSense D435i** (`480x270 @ 60 Hz`, exposure `1600 us`, gain `16`, IR `240` -> `8x18x32` depth `[0, 2.5] m`, `89.51° x 58.29°` FOV) | `rp1_24dof.yaml` (`zerojuhao/roboparty_train@ed0b933`): `24` joints, `8x18x36` depth (`18,0,14,14` crop, `[0.1, 2.5] m`), `9` Aux costs | **Onboard depth replaces external MoCap** for terrain traversal on G1; RP1 integration has only `2,048`-step 8-GPU smoke checks (long-run training & hardware pending). |
| **[I-BFM](../projects/i-bfm.md)** (`Roboparty/I-BFM-Code`) | `g1_29dof.yaml` + `deploy/g1_carry_box_166m/` (`1,252 -> 29 @ 50 Hz`, `0.005 s` eval step); requires **external LuMo MoCap** | `configs/robots/rp1_28dof_official_pd.yaml` (`rp1_3_2` XML, official `robolab` PD gains); simulation Carry Box video only | Real-world G1 Carry Box (`0.35 m`, `0.7 kg`) requires external **LuMo motion capture** (`LusterFrameStruct_pb2.py` unbundled); RP1/Push/Kick real-robot deploy excluded. |
| **[RoboRAS](../projects/roboras.md)** & **[Agent Infra](../projects/roboparty-agent-infra.md)** (`Roboparty/RoboRAS`, `roboparty_mcp`, `roboparty_skills`) | — | `RP1` **`140 -> 22`-dim SAEP** (`rp1/rp1_ft2.py`, `rp1/s2r_fold_rp1_v3.py`, `33` camera + `24` dynamic samples -> `1.03 mrad` tracking error); `rp_server` v2 MCP/43 skills for RPO & RP1 | `RoboRAS` aligns simulator kinematics/dynamics using **onboard sensors + planar ChArUco/calibration boards** (`68.52 -> 7.34 mm` closed-loop flange error) without external metrology. |
