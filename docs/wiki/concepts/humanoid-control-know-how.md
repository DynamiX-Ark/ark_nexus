---
title: "Humanoid Control Know-How (DynamiX Ark Guide)"
type: concept
status: active
confidence: high
evidence_tier: code-inspected
created: 2026-12-07
updated: 2026-12-07
last_verified: 2026-12-07
supersedes: []
superseded_by: null
repo_refs:
  menagerie_lite: "1ff2506"
  motion_studio: "83fbe0f"
  mimic_portal: "5dfda1d"
sources:
  - "../sources/org-baseline-2026-12-07.md"
  - "../sources/roboparty-motion-control-know-how-2026.md"
related_adrs: []
relations:
  applies_to:
    - "../embodiments/lumo-29dof.md"
    - "../embodiments/unitree-g1-and-rp1.md"
  depends_on:
    - "../concepts/embodiment-dynamics-and-actuator-modeling.md"
    - "../concepts/model-based-humanoid-control.md"
    - "../concepts/motion-retargeting-methods.md"
    - "../concepts/rl-locomotion-and-imitation.md"
    - "../concepts/world-models-bptt-and-bfm.md"
    - "../concepts/sim2real-and-deployment-engineering.md"
  uses:
    - "../comparisons/humanoid-control-architectures-and-paradigms.md"
    - "../projects/menagerie-lite.md"
    - "../projects/motion-studio.md"
    - "../projects/mimic-portal.md"
---

# Humanoid Control Know-How (DynamiX Ark Guide)

This guide is **DynamiX Ark's living engineering handbook** for humanoid motion control—synthesized in Karpathy LLM Wiki style across **six modular pillars** and a **decision atlas**. It unifies first-principles physics, classical optimal control, model-free RL, retargeting, differentiable world models (`BPTT`), Behavior Foundation Models (`BFMs`), and deployment parity, grounded directly in our verified repositories ([Menagerie Lite](../projects/menagerie-lite.md), [Motion Studio](../projects/motion-studio.md), [MimicPortal](../projects/mimic-portal.md), and [RL Deploy](../projects/simulation-and-deployment.md)) and informed by external community synthesis such as [RoboParty Lab's Know-How (2026)](../sources/roboparty-motion-control-know-how-2026.md).

> [!NOTE] Living Knowledge Base (`evidence_tier` discipline)
> Subsections verified directly against our local codebases and 137-model Lumo benchmark carry `code-inspected` or `sim-validated` provenance. Literature methods and external empirical benchmarks are explicitly labeled `literature-claim`. As the team adds personal notes, ablations, and `rl_deploy` / hardware findings via `ark-wiki`, each pillar evolves cumulatively.

---

## Six-Pillar Curriculum Map

| Pillar / Page | Primary Focus | Dominant Evidence Tier | Core Engineering Takeaway |
| --- | --- | --- | --- |
| **1. [Embodiment Dynamics & Actuator Modeling](embodiment-dynamics-and-actuator-modeling.md)** | Floating-base physics, reflected rotor/gear inertia, BeyondMimic PD, model derivation | `code-inspected` | Control performance starts at the actuator: reflected inertia $J_{\text{arm}}$ governs principled $k_p, k_d, \alpha$ and explains gallery vs. runtime PD divergence on [Dobot Lumo](../embodiments/lumo-29dof.md). |
| **2. [Model-Based Humanoid Control & Estimation](model-based-humanoid-control.md)** | `OCP` (`DDP/iLQR` vs `NLP/SQP/QP`), `LIP+ZMP`, `SLIP+VMC`, `WBD+WBC`, `SRBD+MPC`, `CD+NMPC`, `KF/EKF` | `literature-claim` | Classical control provides the physical vocabulary—friction cones, centroidal momentum, estimation duality—even where online solver ROI pushed the field toward learning. |
| **3. [Motion Retargeting & Corpus Curation](motion-retargeting-methods.md)** | `SMPL/H/X`, `PHC`, `GMR`, `OmniRetarget`, Ark Nexus `UMR`/`PyRoki`/`hhtools`, `154k -> 11.2k` filtering | `code-inspected` | Velocity/acceleration continuity (`Hardware > Retarget Continuity > RL Algorithm`) and strict discontinuity filtering beat blind smoothing. |
| **4. [Model-Free RL Locomotion & Imitation](rl-locomotion-and-imitation.md)** | `PPO-Clip`, `Teacher-Student/DAgger`, `DreamWaQ`, `PIE`, `Attention Foothold`, `DeepMimic`, `AMP` | `literature-claim` | One-stage blind/perceptive RL hinges on implicit state estimation (`v_com`) and QDD actuation; `DeepMimic` & `AMP` expose sample efficiency and multi-motion gradient conflicts. |
| **5. [World Models (BPTT) & BFMs](world-models-bptt-and-bfm.md)** | `SuperMimic`/`DobotMimic` (`SHAC`/`BPTT`), `Multi-Teacher BFM`, `SONIC`, `FB/BFM-Zero`, `UFO`/`P-BFM`/`I-BFM` | `sim-validated` | Differentiable world models + `BPTT` cut Lumo link RMSE to `64.4 mm` (`-45.5%` vs SuperMimic); `SONIC` scales `DeepMimic` (`48×4096`), while `FB` trades aerial agility for compliance. |
| **6. [Sim2Real, Latency & Deployment](sim2real-and-deployment-engineering.md)** | Integrator/contact gaps, `--act_lag 1,4`, ONNX `DeployBlink`/`DeploySparse5`, 3-gate parity | `code-inspected` | Bundle raw frame transforms inside ONNX, train with deployment-matched command lag, and pass deployment-only parity before touching hardware. |
| **Atlas: [Architectures & Paradigms](../comparisons/humanoid-control-architectures-and-paradigms.md)** | 5 system roadmaps (`Nav-Plan-Control`, `Teleop->VLA`, `Upper/Lower`, **Ark Nexus Decoupled Stack**, `Wheeled`) + matrices | `literature-claim` | Decoupling `Human-Data VLM/Gen -> Retarget -> Blind BFM/BPTT` exploits human Mocap scale faster than end-to-end humanoid teleoperation. |

Also browse the visual learning map in [Humanoid Control Map (Canvas)](../humanoid-control-know-how.canvas).

---

## First Principles: Why Humanoid Control Is Uniquely Hard

Every humanoid controller—classical or learned—solves an **Optimal Control Problem (`Modeling + Solving`)**:

$$\min_{u_{0:T-1}} \sum_{t=0}^{T-1} \ell(x_t, u_t) + \ell_T(x_T) \qquad \text{s.t.} \quad x_{t+1} = F(x_t, u_t), \quad g(x_t, u_t) \le 0$$

- **State representation ($x_t \in \mathbb{R}^{7+n} \times \mathbb{R}^{6+n}$ in generalized coordinates/velocities)**: Root orientation MUST use a unit quaternion (avoiding Euler gimbal lock and $SO(3)$ interpolation discontinuities) or a continuous 6D rotation matrix representation. Always pin **`wxyz`** (MuJoCo / `mimicportal.robot.MotionArrays`) vs `xyzw` explicitly at every boundary.
- **Model-Based vs. Learned Solving**: Classical `MPC`/`WBC` writes $F(x_t, u_t)$ analytically from rigid-body equations (its Sim2Real gap is **model simplification & parameter error**). Deep `RL` replaces analytical $F$ with `sim.step()` and learns via sampled policy gradients; `SuperMimic`/`DobotMimic` learns a differentiable surrogate $\hat{F}_\theta(z_t, a_t)$ and backpropagates through imagined rollouts (`SHAC/BPTT`). Here the Sim2Real gap shifts to **simulator contact physics, actuator fidelity, and communication latency**.
- **Kinematic Feasibility $\neq$ Dynamic Feasibility (`literature-claim`)**: Retargeting only solves geometry (joint angles inside limits). Without ground reaction forces inside the friction cone, consistent accelerations, and torque-feasible motor commands, direct playback fails immediately under gravity and contact impulses.

| System | Degrees of Freedom & Coupling | Actuation / Balance Mechanism | Key Difference vs. Real Humanoids |
| --- | --- | --- | --- |
| **Autonomous Vehicle** | Effectively 2D planar (`SE(2)`), parallel steering | Continuous rolling tire contact; passively stable | Humanoids have high-DoF **serial chains** where proximal joint errors compound distally. |
| **Quadrotor** | Full 3D (`SE(3)`), underactuated thrust vector | **Smooth, differentially flat** rotor aerodynamics | Humanoids rely on **discontinuous contact reaction forces**—every foot strike/lift mutates dynamics. |
| **Quadruped** | Floating base (`12 DoF`), non-planar dynamics | 4 legs maintain wide **support polygon** | Bipedal humanoids sacrifice static stability margin and use upper limbs for manipulation. |
| **Fixed-Base Arm** | Fixed world base (`6–7 DoF`) | Direct joint-to-end-effector mapping; always stable | Humanoids have an **unactuated floating base** coupled to ground contact forces. |
| **Simulated Avatar (`橡皮人`)** | Spherical 3-DoF joints, high/unbounded torque | Perfect noiseless state (true $v_{\text{CoM}}$, contacts); zero Sim2Real gap | Real humanoids use serial motors, noisy sensors (`IMU`, encoders), finite torque/power, and suffer contact/latency mismatch. |

---

## Two Ark-Native Fast-Track Onboarding Paths

### Path A — Embodiment Physics, Actuators & Classical Intuition
1. Read **Pillar 1** ([Embodiment Dynamics](embodiment-dynamics-and-actuator-modeling.md)) and run `menagerie_lite/scripts/lumo_actuator_model.py` to inspect how reflected armature inertia $J_{\text{arm}}$, MuJoCo `mj_fullM`, and `10 Hz` implicit PD parameters are derived for [Lumo 29-DoF](../embodiments/lumo-29dof.md).
2. Read **Pillar 2** ([Model-Based Control](model-based-humanoid-control.md)) to build physical intuition on `LIP+ZMP`, `SLIP+VMC`, single-frame `QP-WBC`, `SRBD + Convex MPC`, `Centroidal Dynamics + NMPC`, and `Foot Odometry + IMU` Kalman filtering.
3. Hands-on practice: Load `menagerie_lite/lumo/urdf/lumo.urdf` in **Pinocchio**, pair it with `lumo/lumo.xml` in **MuJoCo**, implement a minimal `QP-WBC` stand/squat controller, then study `qiayuanl/legged_control` or ETH `OCS2` plus Wensing et al. (*IEEE T-RO*, 2023) and MIT *Underactuated Robotics*.

### Path B — Whole-Body Retargeting, Learning & Deployment
1. Read **First Principles** above plus **Pillar 4** ([RL Locomotion & Imitation](rl-locomotion-and-imitation.md)) to grasp `PPO-Clip`, privileged `Teacher-Student/DAgger`, `DreamWaQ` (`v_com` estimation), `DeepMimic`, and `AMP`.
2. Trace Ark Nexus's Stage 1 -> Stage 2 -> Stage 3 pipeline hands-on:
   - **Stage 1**: Inspect [Motion Studio](../projects/motion-studio.md) (`UMR`, `ProtoMotions + PyRoki`, `hhtools`) and **Pillar 3** ([Retargeting Methods](motion-retargeting-methods.md)).
   - **Stage 2**: Read **Pillar 5** ([World Models & BFMs](world-models-bptt-and-bfm.md)) and [SuperMimic vs PartyMimic vs DobotMimic](../comparisons/supermimic-vs-partymimic-vs-dobotmimic.md), then run `mimic_portal` (`scripts/train.sh`, `--robot lumo`) using [Humanoid Corpora](../datasets/humanoid-motion-and-manipulation-corpora.md). Compare against community stacks (`Roboparty/roboto_origin`, `HybridRobotics/whole_body_tracking`, `fan-ziqi/robot_lab`).
   - **Stage 3**: Read **Pillar 6** ([Sim2Real & Deployment](sim2real-and-deployment-engineering.md)) and [Mimic Portal -> RL Deploy](../handoffs/mimic-portal-to-rl-deploy.md) to verify `DeployBlink`/`DeploySparse5` ONNX parity in simulation before any authorized hardware test.

---

## Living Knowledge Base — How We Keep Grinding

1. **Add personal hypotheses or lab notes**: Drop notes in `docs/wiki/raw/sessions/` (or `.scratch/wiki-private/` if confidential) and run `ark-wiki` `crystallize` to weave durable lessons into the matching pillar.
2. **Preserve contradictory findings**: Never overwrite external `literature-claim` benchmarks with Ark Nexus `sim-validated` numbers (or vice versa)—record mismatches explicitly with `> [!WARNING]` blocks and `contradicts` graph edges.
3. **Sync hardware & `rl_deploy` evidence**: When `../dobot-ws/rl_deploy` attaches and `docs/runs/` parity or hardware logs land, update Pillars 1, 5, and 6 via `sync-repo` and `promote`.
