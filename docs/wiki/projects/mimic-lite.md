---
title: "Project: MimicLite"
type: project
status: active
confidence: high
evidence_tier: literature-claim
created: 2026-12-10
updated: 2026-12-10
last_verified: 2026-12-10
verified_at: 2026-12-10
sources_read:
  - "https://github.com/Roboparty/MimicLite (README.md, .gitmodules, LICENSE, mimic-lite.pdf)"
  - "https://github.com/EGalahad/mimic-lite (README.md, docs/checkpoints.md)"
  - "https://github.com/EGalahad/sim2real (README.md, docs/artifacts.md, docs/src/data/gpu_hours_provenance.json)"
  - "https://github.com/EGalahad/any4hdmi (README.md, docs/dataset_format.md, docs/pipeline.md)"
  - "https://github.com/Agent-3154/active-adaptation (README.md)"
  - "https://github.com/Roboparty/Party_OS/blob/main/docs/mimiclite-vs-partymimic.md"
  - "https://roboparty.com/documents/party-os?doc=mimiclite&lang=en"
  - "https://roboparty.com/documents/party-os?doc=mimiclite&lang=zh"
  - "https://lab.roboparty.com/en/projects/mimiclite"
  - "https://egalahad.github.io/sim2real/leaderboard/"
sources_inaccessible:
  - "https://api.github.com/repos/Roboparty/MimicLite (HTTP 403 unauthenticated API rate limit)"
  - "https://api.github.com/repos/EGalahad/mimic-lite (HTTP 403 unauthenticated API rate limit)"
  - "Google Drive checkpoint and sim2real artifact bundles (external Drive links not downloaded locally)"
maturity: "upstream-fork"
supersedes: []
superseded_by: null
repo_refs: {}
sources:
  - "../sources/party-os-mimic-lite.md"
  - "../sources/party-os-catalog-2026.md"
  - "../sources/paper-mimic-lite.md"
related_adrs: []
relations:
  applies_to:
    - "../embodiments/unitree-g1-and-rp1.md"
  depends_on:
    - "../concepts/rl-locomotion-and-imitation.md"
    - "../datasets/humanoid-motion-and-manipulation-corpora.md"
  uses:
    - "../concepts/sim2real-and-deployment-engineering.md"
  validates: []
  contradicts: []
---

# Project: MimicLite

> [!NOTE] Literature-Claim & Code Release Status
> **Maturity**: `upstream-fork` (**code shipped across a RoboParty landing meta-repo + 4 external author repositories**, `Roboparty/MimicLite` `fork=False` GPL-3.0-or-later, pinning/linking `EGalahad/mimic-lite`, `Agent-3154/active-adaptation`, `EGalahad/sim2real`, and `EGalahad/any4hdmi`, plus `mimic-lite.pdf` and Google Drive checkpoint bundles). All metrics and behaviors on this page are compiled strictly from documentation, project pages, and `mimic-lite.pdf` (`evidence_tier: literature-claim`; no source code inspected).

## Provenance, Meta-Repo Structure & Relation to DynamiX Ark

- **Paper Receipt**: [Source Paper: MimicLite (mimic-lite.pdf)](../sources/paper-mimic-lite.md).

- **4-Repo Split & Submodule Drift**: Compiled from [MimicLite Source Card](../sources/party-os-mimic-lite.md) and [Party OS Catalog](../sources/party-os-catalog-2026.md). `Roboparty/MimicLite` (`GPL-3.0-or-later`) acts as an umbrella entry point whose `.gitmodules` points via SSH (`git@github.com:...`) to three external repositories while the user guide documents four component repos:
  1. `EGalahad/mimic-lite`: Tracking tasks, rewards, `PPO` / `PPO-ROA` / `SAC` learning code, playback, and ONNX+YAML export (note `EGalahad/mimic-lite` README states `active-adaptation` no longer embeds `mimic-lite` as a submodule, instructing independent cloning under `active-adaptation/projects/mimic-lite`).
  2. `Agent-3154/active-adaptation`: `mjlab` / `IsaacLab` simulation backends, DDP launchers, and project registry (`aa-project enable mimic_lite`).
  3. `EGalahad/any4hdmi`: `qpos`-only `.npz` + `manifest.json` motion format, conversion (`LAFAN`, `BONES-SEED`/`SONIC`, `100STYLE`), `hf://` loading, and persistent FK caching.
  4. `EGalahad/sim2real` (succeeded in C++ by `EGalahad/boltrt`): Modular ONNX inference, MuJoCo sim2sim (`mjviser` + Elastic Band), PICO teleoperation, physical G1 runtime, and the cross-codebase `MotionDecode` leaderboard.
- **Party OS Taxonomy**: Placed under **System 0** (*Physical Control*, dated `2026-07-16` on `lab.roboparty.com`) and **Motion Control Infra -> Supervised learning** (`BFM -> MimicLite` in `roboparty.com` docs). `Party_OS/docs/mimiclite-vs-partymimic.md` defines **MimicLite as the model-free deployment baseline** alongside [PartyMimic](party-mimic.md) as the fast-iteration BPTT engine.
- **Relation to DynamiX Ark**: Represents RoboParty's model-free PPO/ROA baseline on [Unitree G1 & RP1](../embodiments/unitree-g1-and-rp1.md) (contrasting with Ark Nexus's BPTT-based [MimicPortal](mimic-portal.md) in [Model-Free RL Locomotion & Imitation](../concepts/rl-locomotion-and-imitation.md)). Its `sim2real` `MotionDecode` evaluator (`Loco-80`, `Mani-48`, `Ground-60`, `Dance-40`) is the same benchmark protocol referenced by `PartyMimic`.

## Problem Formulation & Method Architecture

MimicLite trains deployable feed-forward MLP whole-body tracking policies (`[128]^3` Small, `[256]^3` Base, `[512]^3` Large/v1.1, `[1024]^3` Huge; plus 5-layer `base-deep` / `large-deep` ablations):

1. **Two Training Routes**:
   - **Single-stage `PPO`** (plus an off-policy `SAC` baseline in `mimic-lite.pdf`, where `PPO` showed stronger long-horizon completion).
   - **Three-stage `PPO-ROA` (`Train -> Adapt -> Finetune`)**: Trains a privileged teacher (`priv` torques/body height/direct tracking errors + `+task/patches=teacher_future_t16` `16` future frames = `0.32 s` lookahead) -> adapts a deployable student (`0.08 s` lookahead; `v1.1` adds student-only reference noise) -> fine-tunes the student with PPO (`4,000 / 1,000 / 2,000` updates in `v1.1`, `A3`, and `RP1`).
2. **System-Level Throughput Optimizations (`mimic-lite.pdf`)**:
   - Uses GPU-native `mjlab` (`82.3 kFPS/GPU` on RTX 4090, `91.8 kFPS/GPU` on H200 — `3.2x` and `3.4x` faster than `IsaacLab` at `8 x 4096` envs).
   - Compiles world/root-yaw/local-body transforms, quaternion math, future-reference slicing, and tracking-error kernels with `torch.compile`.
   - Shards motion libraries into disjoint per-rank FP16 GPU buffers (or windowed prefetching) over `any4hdmi`'s compact `qpos` format (`LAFAN` `2.45 h`, `100STYLE` `18.6 h`, `SONIC`/`BONES-SEED` `288.3 h`, `Real` `946 s`).
3. **Root-Drift Truncation (`0.4 m`)**: Because deployable observations lack global XY position, exceeding `0.4 m` horizontal root drift **truncates** the episode while retaining critic value bootstrapping—avoiding both unconstrained global drift and the tracking-progress collapse caused by hard failure termination.
4. **Modular `sim2real` Interface & Agent Skills**: Separates per-policy observation reconstruction + `.yaml` metadata from shared MuJoCo/G1 I/O and a timestamped teleop buffer (planar + yaw alignment on segment changes; hold-frame + zero-velocity on stream stalls). Integrates `HEFT`, `HoloMotion v1.4.0`, `SONIC`, `GRIT v0.0.1`, `ScaleBFM`, `BFM-Zero`, `TeleopIT`, `Humanoid-GPT`, and `TWIST2`, supported by Codex skills `.agents/skills/adapt-policy-to-sim2real` (~10 min adaptation claimed on `lab.roboparty.com`) and `.agents/skills/configure-g1-sim2real`.

## Humanoid Physical Grounding

- **Configured Embodiments & Released Models**:
  - **Unitree G1 (`task/robot=g1`)**: `MimicLite-PPO` (`[1024]^3`, `16 x 16,384`, `92.3 GPU-h`), `MimicLite-ROA` (`[1024]^3`, `16 x 16,384`, `173.2 GPU-h`), `MimicLite v1.1` (`[512]^3` ROA student, `8 x 8,192`, `50.106 GPU-h`).
  - **RoboParty RP1 (`rp1`, `28 DoF` & `rp1_24dof`, `24 DoF`)**: `8 x 8,192`, `[512]^3`, `4,000 / 1,000 / 2,000` ROA student bundles trained on `any4hdmi-rp1-lafan` and `any4hdmi-rp1-lafan-24dof`.
  - **Unitree H2 (`h2`)**: Historical `1024 x 3` ROA student bundles (`seed-100` & mixture; original mixture revisions unrecorded).
  - **A3 (`a3`)**: `8 x 4,096`, `512 x 3` ROA student (`A3 T3.0` hand inertia) trained on `36,530` filtered motions (`112.802 h`, `LAFAN`/`100style`/`seed` `0.3/0.3/0.4`), completing `67/72` native motions without base failure; long motions show global root drift and **integrated ONNX/sim2real remains unverified**. (`atom` selector listed in README without a checkpoint.)
- **Rates, Interfaces & Simulators**: **50 Hz** shared reference-motion contract with **4 future frames (`0.08 s` lookahead)** (`policy` proprioception: root angular velocity, projected gravity, joint pos/vel, recent actions -> scaled joint targets with randomized delays/interpolation to PD torque controllers). Training uses `mjlab` (pins `mujoco<3.8` for `mujoco_warp`) or `IsaacLab`; deployment uses `sim2real` CPU/GPU ONNX Runtime (`MuJoCo` + `mjviser` for sim2sim; `--robot-io inline | zmq` with `CycloneDDS 0.10.x` on real G1; PICO + `XRoboToolkit` ~`0.1 s` end-to-end teleop latency).
- **Sim vs. Hardware Separation**:
  - **Simulation**: All `mimic-lite.pdf` tables/ablations and `sim2real` `MotionDecode` leaderboard scores (`MuJoCo` CPU ORT).
  - **Hardware (`literature-claim`)**: `mimic-lite.pdf` (Figures 1 & 5) and `lab.roboparty.com` report physical **Unitree G1** demonstrations of PICO teleoperation (walking, turning, side-stepping, shuttle running, squatting, single/double-knee kneeling, hands-down recovery) and dynamic replay (cartwheel, aerial backflip, tiger-jump-to-shoulder-roll, spinning kick). Section 6 explicitly notes hardware evidence is **primarily qualitative** without standardized real-robot disturbance trials or failure benchmarks; no hardware runs are reported for `RP1`, `H2`, or `A3`.

## Benchmarks & Released vs. Unshipped Artifacts

### Training Compute & `sim2real` `MotionDecode` Leaderboard (Author-Reported Sim)

1. **`mimic-lite.pdf` Training Scale (`4,000` updates, RTX 4090)**: `Small` (`[128]^3`, `4 x 8192`) `3 h 00 min` / `11.88 GPU-h`; `Base` (`[256]^3`, `8 x 8192`) `2 h 57 min` / `23.60 GPU-h`; `Huge` (`[1024]^3`, `32 x 8192`) `3 h 30 min` / `111.85 GPU-h` (vs. `SONIC` `21,000 GPU-h`, ~`1/188`; `lab.roboparty.com` cites `~1/500` compute / `8 H200 ~2 h`).
2. **G1 `sim2real` Leaderboard (CPU ORT, `Locomotion-80` + `Manipulation-48` headline, `2026-09-15`)**:

| Rank | Policy | GPU-h | Body Pos (mm) ↓ | Body Ori (rad) ↓ | Global Root (m, Loc) ↓ | Wrist Pos (mm) ↓ | Return ↑ | Progress ↑ |
| ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **1** | `Mimic Lite v1.1` | `50.1` | **`26.68`** (`25.11 / 28.25`) | **`0.088`** | `0.303` | **`22.86`** (`22.15 / 23.57`) | **`1.852`** | `96.5%` (`99.3% / 93.6%`) |
| **2** | `MimicLite-ROA` | `173.2` | `31.98` (`29.22 / 34.74`) | `0.106` | `0.261` | `33.21` (`31.61 / 34.81`) | `1.826` | `96.6%` (`98.7% / 94.5%`) |
| **3** | `MimicLite-PPO` | `92.3` | `32.92` (`31.52 / 34.32`) | `0.109` | **`0.255`** | `35.96` (`33.25 / 38.66`) | `1.836` | **`97.6%`** (`100.0% / 95.2%`) |
| **11** | `SONIC` | `21,000` | `37.10` (`28.73 / 45.47`) | `0.160` | `0.363` | `43.45` (`30.15 / 56.75`) | `1.773` | `100.0%` |

- **Secondary `MotionDecode` Splits (`sim2real/README.md`)**: On `Ground-60` and `Dance-40`, `Mimic Lite v1.1` scores `144.66 mm` (`65.542%` progress) and `43.13 mm` (`55.837%` progress). Note that `PartyMimic` averages all 4 `MotionDecode` splits plus `Extreme-308` (`57.1 mm` 5-set mean for `Mimic Lite v1.1`), whereas `Party_OS/docs/mimiclite-vs-partymimic.md` cites `26.7 mm` (`Loc/Man`).

### Released vs. Unshipped Artifacts

- **Released**: Open-source repositories (`Roboparty/MimicLite`, `EGalahad/mimic-lite`, `Agent-3154/active-adaptation`, `EGalahad/any4hdmi`, `EGalahad/sim2real`), `mimic-lite.pdf`, `elijahgalahad/any4hdmi` HF dataset collection, and Google Drive checkpoint bundles (`G1`, `H2`, `A3`, `RP1 28-DoF`, `RP1 24-DoF`, containing `finetune.pt`, `policy.onnx`, `policy.yaml`, `training-config.yaml`) + `sim2real` `third_party/` wheels/prebuilts.
- **External / Unbundled**: `BONES-SEED` must be fetched directly from `bones-studio/seed` per license; `.pt` files omit optimizer states for exact run resumption; checkpoints and runtime wheels live on external Google Drive / W&B rather than Git.
