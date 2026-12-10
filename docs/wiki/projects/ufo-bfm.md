---
title: "Project: UFO & TeCH"
type: project
status: active
confidence: high
evidence_tier: literature-claim
created: 2026-12-10
updated: 2026-12-10
last_verified: 2026-12-10
verified_at: 2026-12-10
sources_read:
  - "https://github.com/Roboparty/UFO (README.md, LICENSE, docs/ARCHITECTURE.md, docs/TRAIN_INFERENCE.md, docs/ROBOT_ADAPTATION.md)"
  - "https://github.com/Roboparty/UFO/tree/deploy (README.md)"
  - "https://roboparty.github.io/UFO/"
  - "https://roboparty.github.io/UFO/assets/UFO.pdf"
  - "https://roboparty.com/documents/party-os?doc=ufo&lang=en"
  - "https://lab.roboparty.com/en/projects/ufo"
  - "https://roboparty.com/articles/tech"
  - "https://assets.roboparty.com/web/documents/articles/tech/TECH.pdf"
sources_inaccessible:
  - "https://lab.roboparty.com/en/projects/tech (not in lab.roboparty.com sitemap; TeCH folded into UFO)"
  - "https://roboparty.com/documents/party-os?doc=tech&lang=en (silent 200 fallback to Introduction; ?doc=tech absent)"
  - "https://api.github.com/repos/Roboparty/UFO (HTTP 403 unauthenticated API rate limit)"
maturity: "upstream-fork"
supersedes: []
superseded_by: null
repo_refs: {}
sources:
  - "../sources/party-os-ufo-bfm.md"
  - "../sources/party-os-catalog-2026.md"
  - "../sources/paper-ufo.md"
  - "../sources/paper-tech.md"
related_adrs: []
relations:
  applies_to:
    - "../embodiments/unitree-g1-and-rp1.md"
  depends_on:
    - "../concepts/world-models-bptt-and-bfm.md"
    - "../datasets/humanoid-motion-and-manipulation-corpora.md"
  uses:
    - "../projects/humanoid-research-tracks.md"
  validates: []
  contradicts: []
---

# Project: UFO & TeCH

> [!NOTE] Literature-Claim & Code Release Status
> **Maturity**: `upstream-fork` (**first-party RoboParty open-source repo shipped** at `Roboparty/UFO`, `fork=False`, **CC BY-NC 4.0** non-commercial license). **TeCH** (`Temporal Distance Modeling via Contrastive Representation Learning for Humanoid Whole-Body Control`) is shipped inside `Roboparty/UFO` (`--agent tech`), while `roboparty.com/articles/tech` and `TECH.pdf` serve as its standalone technical report/preview. All metrics and claims here are compiled strictly from RoboParty documentation, project pages, and PDF reports (`evidence_tier: literature-claim`; no source code inspected).

## Provenance, Party OS Placement & Relation to DynamiX Ark

- **Paper Receipts**: [Source Paper: UFO (UFO.pdf)](../sources/paper-ufo.md) and [Source Paper: TeCH (TECH.pdf)](../sources/paper-tech.md).

- **Ownership & License**: First-party RoboParty repository (`Roboparty/UFO`, `fork=False`) licensed under **CC BY-NC 4.0**; bundled RPO models and meshes retain **CERN-OHL-W-2.0**. Compiled from [UFO & TeCH Source Card](../sources/party-os-ufo-bfm.md) and [Party OS Catalog](../sources/party-os-catalog-2026.md).
- **Cross-Source Status**: `Party_OS` (`Motion Control Infra -> Unsupervised learning`) and `lab.roboparty.com` (`System0`, dated `2026-07-14`) fold `TeCH` inside `UFO` (no `/projects/tech` route), whereas `roboparty.com/documents/party-os?doc=introduction` lists `TeCH` as a separate `Paper (preview), demos` row linked to `/articles/tech` (`TECH.pdf`). Additionally, `roboparty.com?doc=ufo` still describes the legacy `humanoidverse/` layout and `MJLab 1.4.0`, whereas `UFO/main` (`2026-10-15`) refactored to `ufo/` (`mjlab 1.6.0` / `MuJoCo 3.11.0`).
- **Relation to DynamiX Ark**: Maps to the **Skill Primitives & Composition** track (`UFO` marked `In Use` in [Broader DynamiX Ark Humanoid Research Tracks](../projects/humanoid-research-tracks.md); complements [Differentiable World Models & BFMs](../concepts/world-models-bptt-and-bfm.md)). Unlike MIT-licensed `PartyMimic` (used as the upstream of Ark Nexus's `MimicPortal`), `Roboparty/UFO` carries a **non-commercial** CC BY-NC 4.0 license.

## Problem Formulation & Method Architecture

UFO formulates whole-body humanoid control as an off-policy unsupervised RL POMDP $(S, O, A, P, \gamma)$ (`s in R^463`, `o_t = {q_t - qbar, qdot_t, omega_root_t / 4, g_t} in R^64`, history `o_{t,H} in R^{93·H + 64}` on 29-DoF G1; action `a in R^29` PD targets) trained from unlabeled trajectories $\tau = (o_1, s_1, \dots, o_l, s_l)$ without task-specific rewards. It exposes two algorithms on a shared `mjlab` + `torchrunx` distributed runtime:

1. **`UFO-FB` (`--agent fb`, `FB-CPR-Aux`)**:
   - Reproduces and scales `BFM-Zero` (`Li et al., 2025`): factorizes future state occupancy via Forward-Backward (`FB`) representations, regularized by a latent-conditioned motion discriminator and an auxiliary sim2real penalty critic.
   - Uses `1024`-wide, 6-hidden-layer residual networks with a **shared critic trunk** (`--shared-critic` default; `--no-shared-critic` and `--network-width 2048` optional), `16` updates per trigger, `--update-z-every-step 100`, and `5.12M` transitions/GPU replay.
   - Supports **three zero-shot inference modes**: motion tracking (`tracking_inference`), pose goal reaching (`goal_inference`), and reward optimization (`reward_inference` over 24 predefined rewards via rank-0 replay relabeling).
2. **`UFO-TeCH` (`--agent tech`)**:
   - Adapts contrastive `TLDR` (`Bae et al., 2024`) to eliminate `FB`'s linear-MDP assumption under rich contact dynamics.
   - Maps states and temporally rolled pseudo-goals $g_t = \text{roll}(s_{t+1})$ via shared encoder $\phi_\psi$ under dual contrastive + smoothness loss $L_{TE}(\psi, \lambda) = -J_{dist}(\phi_x, \phi_g) + \lambda C_{step}(\phi_x, \phi_y)$, producing dense goal-progress reward $r_{TeCH}(s_t, s_{t+1}, z) = \|z - \bar{z}(s_t)\|_2 - \|z - \bar{z}(s_{t+1})\|_2$.
   - Optimizes three parallel critics (`Q_REP`, style `Q_D`, auxiliary `Q_R`) with reachability-weighted mixed goal sampling (`random`, `online reachable`, `expert`), `2048`-wide networks, `128` updates/trigger, default latent dim `D = 256`, encoder `lr = 8e-7`, and `--update-z-every-step 10`.
   - Supports **motion tracking** ($z_t = \sum_{t'=t}^{t+H} w_{t'} \phi(s_{t'})$) and **goal reaching** ($z_g = \phi(s_g)$), **not** value-based reward inference.
3. **Extensibility & Skill Injection**:
   - `robot_inspect` / `robot_setup` generates `RobotTrainingSpec` drafts from MuJoCo XML (+ optional URDF) and imports retargeted `RobotState` (`CSV`/`NPZ`/`PKL`) without performing retargeting internally (expects `hhtools` or `GMR` upstream).
   - **Fixed-ratio inter-dataset mixing** (`0.95` LaFAN + `0.05` cartwheel + `--cartwheel-aux-safe`) prevents the `14-28M`-step actor-critic collapse observed when merging rare agile motions under global prioritized sampling, staying stable to `384M` steps.

## Humanoid Physical Grounding

- **Configured Embodiments (`configs/robots/*.yaml`)**:
  - **Unitree G1 (`--robot g1`)**: `29` controlled joints (`g1_29dof.yaml`), `FP32 + TF32`, `192M`-step default budget, `newest-first` history, `40` LaFAN motions (`862` 10s-clipped training clips).
  - **RoboParty RP1 / RP1.3 (`--robot rp1`)**: `24` controlled joints (`rp1_3.yaml`), `BF16` mixed precision (`FP32` params/losses), `384M`-step budget, `oldest-first` history, `55` LaFAN motions (`1,166` clips at `50 Hz`). Uses RoboParty DC motor envelope and per-reset command delay sampling.
  - **RoboParty RPO (`--robot rpo`)**: `23` controlled joints (`rpo.yaml`), `BF16` mixed precision, `768M`-step budget, `56` LaFAN motions (`1,168` clips at `50 Hz`). **`FB` only — `TeCH` is unvalidated on RPO.**
  - Additional sim-only morphology evaluations in `UFO.pdf`: `Unitree H1`, `Booster K1`, `AgiBot X2`. Motion data cannot be shared across robots.
- **Rates & Simulators**: `200 Hz` physics / `50 Hz` control in `UFO.pdf` (`mjlab`) and `TECH.pdf` (`IsaacLab`); current `UFO/main` pins `mjlab 1.6.0` / `MuJoCo 3.11.0` / `PyTorch 2.7.1` (CUDA 12.8).
- **Deploy Stack (`deploy` branch, G1 only)**: Exports `FBcprAuxModel.onnx` + `.meta.json` + `.deploy.yaml` + `backward_encoder.onnx` for CPU ONNX Runtime, communicating via ZMQ (`ports 28701/28702/28703/28711`) and Unitree SDK2 / CycloneDDS (`50 Hz` standing interpolation; explicit `UFO_REAL_ROBOT_OK=1` gate). Because `UFO/deploy` rejects `oldest-first` history, **RP1 UFO deployment lives in `Roboparty/roboparty_deploy`**.
- **Sim vs. Hardware Separation**:
  - **Simulation**: All EMD, Joint `E_mae`, Goal `E_mae`, Reward Return, FPS, and multi-robot demos.
  - **Hardware (`literature-claim`)**: Only the `G1 FB` policy (`xuewang/ufo-g1-policy`, ~`192M` steps) is released and tested on physical Unitree G1 (`tracking`, `goal`, `reward`, PICO/XRoboToolkit teleop under pushes/pulls/kicks, squat/kneel/roll/stand-up, box interaction). `UFO.pdf` explicitly reports backward/sideways walking instability, backward-encoder teleop latency, global root drift, and uncompleted fault-injection/impact-limit tests. `TECH.pdf` reports qualitative G1 hardware tracking/goal-reaching/fall recovery (noting more aggressive/less smooth motion than `BFM-Zero`). **RP1 TeCH has explicitly NOT been tested on physical hardware.**

## Benchmarks & Released vs. Unshipped Artifacts

### Training Efficiency & Policy Performance (Author-Reported Simulation)

1. **`UFO.pdf` Table 1 & Table 2 (G1, LaFAN-40, 21 poses $H=500$, 24 rewards)**:
   - `BFM-Zero` (`1x H200`, `1024` envs): `45 h` (`763.6 FPS`) | `EMD 0.731` | `E_track_mae 0.1510` | `E_goal_mae 0.139` | `Return 207.3`
   - `UFO-FB` (`1x H200`, `1024` envs): `21 h` (`993.4 FPS`) | `EMD 0.668` | `E_track_mae 0.1266` | `E_goal_mae 0.130` | `Return 243.0`
   - `UFO-FB` (`8x H200`, `8x 1024`): **`6 h`** (`4,824.7 FPS`) | **`EMD 0.639`** | **`E_track_mae 0.1178`** | **`E_goal_mae 0.115`** | `Return 240.8`
   - `UFO-FB` (`8x RTX 4090`, `8x 512`): `14 h` (`1,284.0 FPS`) | `EMD 0.693` | `E_track_mae 0.1254` | `E_goal_mae 0.124` | `Return 232.2`
2. **Full-Trajectory Tracking (`UFO.pdf` Table 3 & `TECH.pdf` Table I, LAFAN-40 train & 100-Style `3-4k` test, no early termination)**:
   - `SONIC` (full / `TER.` pre-termination): LAFAN1 `0.2916 ± 0.1887` / `0.1081 ± 0.0213` | 100-Style `0.1522 ± 0.1049` / `0.1355 ± 0.0351`
   - `BFM-Zero` (full): LAFAN1 `0.1510 ± 0.0255` | 100-Style `0.1674 ± 0.0459`
   - `UFO-FB` (`mjlab`): LAFAN1 **`0.1178 ± 0.0575`** | 100-Style **`0.1278 ± 0.0403`**
   - `UFO-TeCH` (`mjlab`): LAFAN1 `0.1272 ± 0.0582` | 100-Style `0.1385 ± 0.0392`
   - `TeCH` (`TECH.pdf`, `IsaacLab`, 1 GPU): LAFAN1 `0.1318 ± 0.0329` | 100-Style `0.1474 ± 0.0405` (with `D = 256`, `lr = 8e-7`, `update-z-every = 10` reaching `EMD ~ 0.70` at 110M steps).
3. **`2026-10-15` `mjlab` BF16 `8x H20` 192M-Step Benchmarks (`UFO/README.md`)**:
   - G1 (original DR/reward): `12,440 FPS`, Last EMD `0.6655`, `4 h 45 min`; G1 (extended DR/updated reward): `12,217 FPS`, EMD `0.7554`, `4 h 55 min`; RP1 baseline: `12,485 FPS`, EMD `0.7139`, `4 h 48 min`.

### Released vs. Unshipped Artifacts

- **Released**: `Roboparty/UFO` (`main` training/eval/export + `deploy` G1 runtime), `UFO.pdf`, `TECH.pdf`, Hugging Face datasets `xuewang/UFO-MotionData` (`G1`/`RP1`/`RPO` LaFAN), and Hugging Face `xuewang/ufo-g1-policy` (~`192M`-step G1 FB checkpoint + ONNX exports + precomputed tracking/goal/`0.7 m/s` walk `z`).
- **Unshipped / Missing**: `xuewang/ufo-g1-policy` omits optimizer state and replay buffers (preventing new `reward_inference` `z` computation without retraining); no pretrained RP1, RPO, or `TeCH` weights are publicly hosted; no standalone `TeCH` GitHub repository or dedicated `?doc=tech` / `/en/projects/tech` page exists.
