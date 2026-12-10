# Raw Audit: RoboParty Hardware Platforms & Robot Stacks (RP1, RPO, ROMOMO, RP Hand, robolab, legged_lab)

Collected on `2026-12-10` from official GitHub READMEs, `gh` repository metadata, and `roboparty.com` documentation portals. No implementation source files (`.py`, `.cpp`, `.cu`, `.rs`) were inspected.

## 1. Repository Metadata & Release Surface

| Repository | Fork Status | Default Branch | License | Stars | Scope |
| --- | --- | --- | --- | ---: | --- |
| `Roboparty/RP1` | First-party (`fork=False`) | `main` | `GPL-3.0` | 1,310 | Full-stack open-source humanoid overview repo; links hardware, firmware, description, train, deploy, and 9 demo/research repos (`AMP`, `BeyondMimic`, `Parkour`, `MimicLite`, `UFO`, `P-BFM`, `I-BFM`, `PredActor`, `INTACT-JEPA`) + 6 papers (`P-BFM`, `I-BFM`, `PredActor`, `From Hitter to Player`, `INTACT`, `VIStream`). |
| `Roboparty/rp1_hardware` | First-party (`fork=False`) | `main` | `CERN-OHL-W-2.0` / `CC-BY-SA-4.0` | 98 | SolidWorks/Parasolid CAD, CNC drawings, PCB layouts/Gerbers, wiring harnesses, and BOMs for `5DOF + MotionHead` and `7DOF + MotionHead` (`RP1.3.4`). |
| `Roboparty/RP1_firmware` | First-party (`fork=False`) | `main` | `GPL-3.0` | — | Submodule entry point bundling `roboparty_build` (Linux BSP), `roboparty_EtherCANFD` (HPM USB-CANFD bridge), and `roboparty_repo` (APT manifest/SDK packaging). |
| `Roboparty/RP1_description` | First-party (`fork=False`) | `main` | — | — | URDF, MJCF, meshes, and `terrain_assets` (no root `README.md`). |
| `Roboparty/roboto_origin` | First-party (`fork=False`) | `main` | `GPL-3.0` | 2,986 | Daily snapshot aggregation repo for RPO (`ROBOTO_ORIGIN` / legacy `Atom01` naming); lists 8 sub-repos (`rpo_hardware`, `roboparty_deploy`, `roboparty_train`, `rpo_description`, `roboparty_firmware`, `rpo_appearance`, `roboparty_navigation`, `roboparty_xr_teleop`). |
| `Roboparty/ROMOMO` | First-party (`fork=False`) | `master` | `CERN-OHL-W-2.0` / `CC-BY-SA-4.0` | 35 | Docs, spec PDFs, Git-LFS STEP CAD, CAN-FD protocol manual, host manual, and Pre-DV test docs only; **no firmware or source code**. |
| `Roboparty/rp_dexhand` | First-party (`fork=False`) | `main` | Per `LICENSES.md` / `NOTICE.md` | 15 | Product docs, hardware dimensions/pinout, companion Windows software, parasolid CAD (`DH116`/`DH116S`), URDF/MJCF, and link to `Roboparty/roboparty_dexhand` C++/Python/ROS 2 SDK. |
| `Roboparty/roboparty_train` | First-party (`fork=False`) | `main` | `BSD-3-Clause` | 224 | Isaac Lab training, evaluation, and export for RPO & RP1 (`robolab` + `rsl_rl` submodules). |
| `Roboparty/roboparty_deploy` | First-party (`fork=False`) | `main` | `GPL-3.0-only` | 102 | Modular ROS 2 Humble/Jazzy C++17 deployment framework (`src/motors`, `src/imu`, `src/inference`, `src/camera`, Python SDK). |
| `Roboparty/robolab` | First-party (`fork=False`) | `master` | `BSD-3-Clause` | 43 | Isaac Lab extension (`amp`, `beyondmimic`, `parkour` tasks); no root `README.md`. |
| `Roboparty/legged_lab` | First-party metadata (`fork=False`; derived from `zitongbai/legged_lab`) | `main` | `Apache-2.0` (repo metadata) / `MIT` badge in README | 32 | Legged RL workspace (`IsaacSim 5.1.0`, `IsaacLab 2.3.1`, `RSL-RL 3.2.0`) supporting `DeepMimic` (G1) and `AMP` (`Atom01` short/long base link, Unitree G1), plus MuJoCo Sim2Sim (`atom01_long_base_link_lab_to_mujoco.py`). |

## 2. Official Portal Coverage & Discrepancies

- `Party_OS/README.md` and `lab.roboparty.com` do **not** list `RP1`, `roboto_origin`, `ROMOMO`, `rp_dexhand`, `roboparty_train`, `roboparty_deploy`, `robolab`, or `legged_lab`.
- `https://lab.roboparty.com/en/projects/rp1` and `https://lab.roboparty.com/en/projects/romomo` both return HTTP `404`.
- `https://roboparty.com/documents/party-os?doc=introduction&lang=en` explicitly lists **`Sim2Real (ROBOTO_ORIGIN)`** under `① Deployment` (`Code, documentation`; validation: "The repository describes reproducible walking and running"), whereas `Party_OS/README.md` omits `roboto_origin`.
- `https://roboparty.com/documents/roboto-01` and `https://roboparty.com/documents/roboto-origin` host full product manuals, training, and deployment documentation (`HTTP 200`).

## 3. Extracted Hardware, Simulator & Control Facts

### RP1 & RP1 Pro (`roboparty.com/documents/roboto-01`, `RP1/README.md`, `roboparty_train`, `roboparty_deploy`)

- **Physical Specs**: Height `1.35 m`, standing `1350 x 450 x 200 mm`, weight `~39 kg` (RP1) / `~41 kg` (RP1 Pro), thigh `250 mm`, shank `300 mm`, single-arm `500 mm` (RP1) / `670 mm` (RP1 Pro).
- **DoF Configurations**: `24` active DoF (RP1: 0 head, 5/arm, 2 waist, 6/leg, dummy hands) and `30` active DoF (RP1 Pro: 2 head, 7/arm, 2 waist, 6/leg, plus 6-DoF dexterous hands yielding `42` DoF total). `RP1/README.md` lists `24, 28, 30, and 42 DoF` variants.
- **Actuation & Performance**: 4 in-house two-stage planetary inner-rotor joint modules (`ROMOMO`), max peak torque `160 N*m` (100 mm OD module), max running speed `<=4 m/s`, payload `3 kg`, max step height `50 mm`, slope `30 deg`, dual hot-swappable `6 Ah` batteries (`3 h` runtime, `1.5 h` charge, 140 W USB-C/magnetic).
- **Compute & Sensors**: `RK3588 x1` (RP1) or `RK3588 x1 + A733` (RP1 Pro), optional `Jetson Orin NX 16G`; `6-axis IMU`, optional `Intel D435i`, interchangeable heads (locomotion / perception with D435i + 3D LiDAR / interaction / stereo RGB data-collection).
- **Real-Time Control & Policy I/O**: `RP1/README.md` architecture SVG states action decoding + serial-link solving at **`500 Hz`**. `roboparty_train` converts `hhtools` CSV/PKL at `120 Hz` (AMP `.pkl`) or `50 Hz` (BeyondMimic `.npz`). `deployment/index` reports:
  - `rp1_24dof/beyondmimic`: `126`-dim single-frame obs, `24`-dim actions (`dance1.npz`), `243`-dim default velocity obs.
  - `rp1/default`: `28`-dim actions, `930`-dim history obs (`models/policy.onnx` **missing** in repo).
  - `rp1_24dof/ufo`: missing `FBcprAuxModel.onnx` and `latents/zs_66.npz`.
  - `30`/`42`-DoF training and deployment configs not yet available.
- **Simulator Version Divergence**: `roboparty_train/README.md` targets `Python 3.12`, `Isaac Lab 3.0.0 GA` with `MJWarp (Newton 1.6.1)` or `Isaac Sim 6.2` (`PhysX`), and `RSL-RL 5.5.1`; whereas `roboto-01?doc=training/index` pins `roboparty_train@613193a725b5` on `Python 3.11`, `Isaac Sim 5.1.0`, `Isaac Lab 2.3.2`, `RoboLab 1.0.0`, `RSL-RL 3.3.0`.

### ROBOTO_ORIGIN / RPO (`roboparty.com/documents/roboto-origin`, `roboto_origin/README.md`)

- **Physical Specs**: Height `1.25 m`, weight `34 kg`, `23 DoF`, thigh `250 mm`, shank `300 mm`, arm `440 mm`, parallel ankles, max speed `~3 m/s`, leg peak torque `120 N*m`, arm peak torque `27 N*m`, `48 V 15 Ah` battery (`>2 h`), optional `D435i` and 3D LiDAR.
- **Training & Deployment**: `roboto_origin/README.md` lists `Isaac Sim 4.5.0`, `Isaac Lab 2.1.1`, `Python 3.10`, `ROS 2 Humble`. Deployment doc (`feishu-article-deployment-and-sdk`) states **200 Hz** real-time control of `23` motors across `4` CAN buses (`~33%` bus load) on `Orange Pi 5 Plus` (Ubuntu 22.04, RT kernel 5.10) or `RDK X5` (Ubuntu 22.04, kernel 6.1.83) with FastDDS + ONNX Runtime (`rpo/default` launch default).

### ROMOMO Joint Modules (`Roboparty/ROMOMO` `master/README.md`)

Eight modules (`48 V`): `RMM10062-2E` (ratio 22, 80/130 RPM, 44/160 N*m; test report + spec + 3D), `RMM6562-2E` (19.5, 60/200 RPM, 10/35 N*m; test report + spec + 3D), `RMM8463-2E` (20, 60/155 RPM, 20/68 N*m), `RMM5552-2C` (36, 153/189 RPM, 9/30 N*m), `EDU5552-2C` (36, 153/189 RPM, 9/30 N*m), `EDU5747-2C` (10, 330/410 RPM, 3/7 N*m), `EDU5757-2C` (42, 60/117 RPM, 9/30 N*m), `EDU12055-2C` (9, 167/200 RPM, 40/120 N*m).

### RP Hand (`Roboparty/rp_dexhand` README & `docs/en/{models,sdk}.md`)

- **Hardware**: `5` fingers, `11` mechanical DoF (`6` active axes + `5` passive/mimic coupled DoF), `147.54 x 73.53 x 26.35 mm`, `379 +- 10 g`, worm-gear transmission, CAN-FD.
- **Model & SDK**: `DH116S` model has `17` links, `11` movable joints (`finger11, finger12, finger21, finger31, finger41, finger51` independent), `5` fixed joints. SDK (`eb923ac`) uses `0..10000` travel units, `0..3000` current limit (thousandths of rated), single-axis IDs `1..6`, and `100 ms` `get_state()` freshness threshold; ROS 2 Jazzy (`rphand_ros`) publishes custom device state rather than `joint_states`.
