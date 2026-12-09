---
title: "Comparison: Humanoid Control Architectures & Paradigms (Decision Atlas)"
type: comparison
status: active
confidence: high
evidence_tier: literature-claim
created: 2026-12-07
updated: 2026-12-07
last_verified: 2026-12-07
supersedes: []
superseded_by: null
repo_refs:
  mimic_portal: "5dfda1d"
sources:
  - "../sources/org-baseline-2026-12-07.md"
  - "../sources/roboparty-motion-control-know-how-2026.md"
related_adrs: []
relations:
  applies_to:
    - "../embodiments/lumo-29dof.md"
    - "../embodiments/unitree-g1-and-rp1.md"
  uses:
    - "../concepts/humanoid-control-know-how.md"
    - "../concepts/model-based-humanoid-control.md"
    - "../concepts/rl-locomotion-and-imitation.md"
    - "../concepts/world-models-bptt-and-bfm.md"
    - "../concepts/sim2real-and-deployment-engineering.md"
  depends_on:
    - "../projects/humanoid-research-tracks.md"
---

# Comparison: Humanoid Control Architectures & Paradigms (Decision Atlas)

Companion decision atlas to [Humanoid Control Know-How](../concepts/humanoid-control-know-how.md), comparing system-level robotics roadmaps, classical model fidelity tiers, learning/BPTT/BFM controllers, and data/compute scaling regimes. External roadmap and BFM cells reflect `literature-claim`; [MimicPortal](../projects/mimic-portal.md) / `DobotMimic` metrics reflect `sim-validated` results on [Dobot Lumo](../embodiments/lumo-29dof.md).

---

## 1. System-Level Humanoid Architecture Roadmaps (5 Candidates)

| Architecture | Decomposition | How It Gets Generalization / Data | Bottleneck & Strategic Fit in DynamiX Ark |
| --- | --- | --- | --- |
| **Classical Decoupled** (ETH / BD Atlas `MPC v1–v2`) | `Navigation -> Planning (TO) -> Controller (MPC+WBC) -> Estimator` | Physics model + trajectory optimization | Extreme C++/autodiff/solver engineering cost for whole-body multi-contact; BD itself shifted to RL/teleop + VLA. |
| **End-to-End Whole-Body Teleop -> VLA** | Whole-body teleop (`MPC` or `TWIST`/`SONIC`) collects hardware episodes -> `VLA` | Paired teleoperated robot trajectories + RGB | Whole-body humanoid teleop collection throughput is much slower than even fixed-base arm teleop; aerial/impact clips remain hard. |
| **Upper/Lower Split -> Arm VLA** | Blind lower-body RL locomotion + separate upper-body manipulation `VLA` | Reuses tabletop arm VLA datasets | **Coupled dynamics mismatch**: ignoring lower-body squat/lean coordination either sacrifices workspace (factory-only) or risks instability. |
| **Ark Nexus Decoupled Stack (`VLN + Human VLM/Gen -> Retarget -> Blind BFM/BPTT`)** | `Task/VLN -> Human Motion Gen / VLM (SMPL) -> Stage 1 Retarget -> Stage 2 Blind Universal Tracker -> Stage 3 Deploy` | Exploits **abundant blind human Mocap / video data** rather than paired humanoid teleop | **Matches Ark Nexus's active stack** (`Kimodo/MotionBricks -> Motion Studio -> MimicPortal/UFO -> RL Deploy`); keeps high-rate controller physics-grounded while feeding sparse (`sparse5`) or dense targets from above ([Overview](../overview.md)). |
| **Wheeled Humanoid Hybrid** | Wheeled base (`2×` or `4×` wheel-legs) + humanoid upper torso | Teleop or unsupervised RL | Wins on flat-floor/quasi-rough speed and efficiency, but cannot match bipedal stair/gap reach or leverage massive human bipedal Mocap corpora natively without adaptation. |

---

## 2. Classical Model-Based Fidelity Ladder (`literature-claim`)

| Tier | State Vector | Control Input | Solver & Rate | Dynamic Capability & Breaking Assumption |
| --- | --- | --- | --- | --- |
| **`LIP + ZMP`** | CoM $(x, \dot{x}, y, \dot{y})$ at fixed $z_c$ | ZMP / footstep position | Convex QP / preview | Flat-ground quasi-static walking; breaks on height changes, aerial phases, and angular momentum. |
| **`SLIP + VMC`** | CoM pos/vel, body `roll/pitch` | Virtual wrench -> $\tau = J^\top F$ | Heuristic PD + Jacobian | Dynamic bouncing/running; breaks without full-body unilateral contact/friction constraints. |
| **`WBD + WBC/TSID`** | Full $q, \dot{q}$ (linearized instantaneously) | $[\ddot{q}, f_c, \tau]$ | Single-frame QP (`500–1000 Hz`) | Exact instantaneous torque/friction feasibility; myopic single-frame horizon needs high-level `MPC`. |
| **`SRBD + Convex MPC + WBC`** | Rigid-body CoM pose/twist | Ground reaction wrenches $f_c$ | Multi-step convex QP (`30–100 Hz`) + `WBC` | Dynamic quadruped/humanoid walking; ignores limb inertia & arm manipulation coupling. |
| **`CD + NMPC + WBC`** | Centroidal momentum $h_G$, $p_{\text{com}}$, $q_{\text{joints}}$ | $[f_c, \dot{q}_{\text{joints}}]$ via $A_G(q)\dot{q}$ | Nonlinear SQP/iLQR + `WBC` | Whole-body balance + manipulation + foothold planning; bottlenecked by modeling/solver ROI. |

---

## 3. Learning, World-Model & BFM Paradigm Matrix

| Paradigm | Core Mechanism | Inputs & Training Stages | OOD Behavior & Agility | Compute & Data Sensitivity | Ark Nexus Status & Evidence Tier |
| --- | --- | --- | --- | --- | --- |
| **`Teacher-Student` (`DAgger`)** | Privileged sim teacher -> online student distillation | Privileged state -> proprio history (`2` stages) | Bounded by teacher; safe blind terrain traversal | Moderate compute; double pipeline cost | Studied baseline (`literature-claim`) |
| **`DreamWaQ`** | One-stage PPO + `CENet` predicting $v_{\text{CoM}}$ + next state | Proprio history (`1` stage) | Robust blind walking (`v_com` critical) | Low GPU cost; needs QDD actuators | Studied baseline (`literature-claim`) |
| **`PIE` / `Attention Foothold`** | Warp depth / heightmap MHA + `GRU` | Proprio + depth / heightmap (`1–2` stages) | Parkour & precise stepping; vulnerable to occlusion / 2.5D limits | Higher VRAM / multi-day training | Related to Ark Nexus **`P-BFM`** (`literature-claim`) |
| **`DeepMimic` (`BeyondMimic`)** | Trajectory tracking RL + `RSI` + `ET` + adaptive sampling | Full-body reference clip (`1` stage) | Sharp single/small-set clips; no unguided nav | High env count; clip-bound generalization | Replaced/upgraded by `SuperMimic` BPTT |
| **`AMP`** | Actor-Critic + Discriminator (`Expert +0.9 / Policy -0.9` vs raw Mocap) | Joystick command (`1` stage, Mocap style) | Smooth stylized walking; zero ref at deploy | Needs clean single-style data (mode collapse risk) | Studied baseline (`literature-claim`) |
| **`Multi-Teacher BFM`** (`TWIST`, PHC) | Clustered/hard-mined teachers -> distill -> residual RL | Sparse/full target (`3` stages) | Mitigates 1-stage gradient conflict | Modest GPU (`~1× 4090`), heavy engineering | Studied BFM branch (`literature-claim`) |
| **`SONIC`** | Scaled 1-stage `DeepMimic` + multi-modal encoders + `FSQ` | Reference / teleop / planner (`1` stage) | Universal coverage at scale; harsh `ET` OOD snapping | Very high (`48×4096` envs, `10M–100M` frames) | External scaling benchmark (`literature-claim`) |
| **`FB / FBCPR`** (`BFM-Zero` / **`UFO`**) | Forward-Backward occupancy + GAN style + safety | Goal / motion / reward / latent $z$ (`1` stage + test-time $z$-opt) | Smooth compliant human interaction; struggles on `in-the-air` contact mutations | Unsupervised pretraining + LAFAN regularization | **Active Ark Nexus `UFO`** (`literature-claim`) |
| **World Model + `SHAC/BPTT`** (`SuperMimic` / **`DobotMimic`**) | Learned differentiable WM + analytic survival BPTT (`H=32`) | `--interface joint` or `sparse5` (`1` stage + specialist finetune) | **`64.4 mm` RMSE** (`95/110`), `51/77` flips; **`Stable DobotMimic`** survives **`100–1,000 N` pushes** | Single-node `mjlab` / Warp (`DobotMimic 191.8 min`, `PartyMimic 98.3 min`, `SuperMimic 212.3 min`) | **Core Ark Nexus `MimicPortal`** (`sim-validated`, `5dfda1d`) |

---

## 4. Scaling Regimes: Traditional IL vs. BFM vs. LLM (`literature-claim`, *arXiv:2506.20487*)

| Scaling Axis | Traditional Single-Clip Imitation RL | Behavior Foundation Model (`BFM`) | Large Language Model (`LLM`) |
| --- | --- | --- | --- |
| **Inference Parameters** | `1M – 3M` | `~40M` | `7B+` |
| **Training Corpus Size** | `~0.4M` frames (single LAFAN scale) | `10M – 100M` frames (`AMASS + LAFAN ≈ 10M, 62 h`; Ark Nexus Lumo train subset `11,193 clips / 92.12 h`) | `~100T` tokens |
| **Training Compute** | Single `RTX 4090` | Tens to ~100 GPUs for days *(or single-node BPTT hours in `MimicPortal` for curated libraries)* | Hundreds of GPUs for weeks |
| **Deployment Inference** | Edge `CPU` | Onboard **`Orin GPU` at `50 Hz`** | `A100` cluster |
| **Data Modality** | Clean `MoCap` | `MoCap + SMPL + Multimodal` | Text / web corpora |
| **Human Curation Burden** | High (per-clip tuning & reward shaping) | Retargeting + discontinuity filtering + fine-tuning | Low |
