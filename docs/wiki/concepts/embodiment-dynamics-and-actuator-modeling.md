---
title: "Pillar 1: Embodiment Dynamics & Actuator Modeling"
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
    - "../projects/menagerie-lite.md"
  uses:
    - "../concepts/humanoid-control-know-how.md"
---

# Pillar 1: Embodiment Dynamics & Actuator Modeling

Both external lab practice (`literature-claim`: *"Hardware Embodiment > Retarget Continuity > RL Algorithm"*) and DynamiX Ark's own ablation findings converge on the same engineering rule: **policy learning cannot compensate for mis-modeled robot inertia, inconsistent PD bandwidth, or mismatched contact definitions**. This pillar anchors humanoid control in exact floating-base rigid-body and actuator physics verified on [Dobot Lumo](../embodiments/lumo-29dof.md) and [Unitree G1](../embodiments/unitree-g1-and-rp1.md).

---

## 1. Floating-Base Multi-Body Dynamics (`code-inspected` & Standard Mechanics)

An unconstrained $n$-DoF humanoid has configuration $q \in SE(3) \times \mathbb{R}^n$ and generalized velocity $\dot{q} \in \mathbb{R}^{6+n}$ (for 29-DoF Lumo in `lumo_mjlab.xml`: `nq = 36` using a `wxyz` root quaternion, `nv = 35`):

$$(M(q) + I_{\text{arm}})\,\ddot{q} + C(q,\dot{q})\,\dot{q} + g(q) = S^\top \tau + J_c(q)^\top f_c$$

- $M(q) \in \mathbb{R}^{(6+n)\times(6+n)}$: Rigid-body mass matrix (`mj_fullM` in MuJoCo).
- $I_{\text{arm}} = \text{diag}(0_6, J_{\text{arm},1}, \dots, J_{\text{arm},n})$: Diagonal reflected rotor and gearbox inertia.
- $S = [0_{n \times 6} \;\; I_n]$: Underactuation selection matrix—no external actuator directly drives the 6 floating-base coordinates; root acceleration comes strictly through contact wrenches $f_c$ projected via contact Jacobian $J_c(q)^\top$.

Because contact forces must obey unilateral normal force ($f_{c,z} \ge 0$) and Coulomb friction cones ($\|f_{c,xy}\| \le \mu f_{c,z}$), **high bandwidth torque control and accurate reflected inertia in simulation are prerequisites for realistic Sim2Real transfer**.

---

## 2. Actuator Physics: QDD vs. SEA & Two-Stage Reflected Inertia (`code-inspected`)

### Why QDD Changed Humanoid & Legged Control (`literature-claim`)
Early dynamic platforms such as ETH ANYmal used **Series Elastic Actuators (`SEA`)**, introducing compliant spring dynamics that forced dedicated actuator modeling and multi-stage `Teacher-Student` training. The shift to **Quasi-Direct Drive (`QDD`)** low-ratio planetary gearmotors (MIT Cheetah 2, Wensing et al. 2017) provides high torque transparency and impact mitigation, making 1-stage RL and joint-torque contact estimation viable (`DreamWaQ` discussion in [Pillar 4](rl-locomotion-and-imitation.md)).

### Reflected Multi-Stage Gearbox Inertia (`menagerie_lite/scripts/lumo_actuator_model.py`)
Even with QDD/planetary drives, motor rotor inertia reflects by the square of total reduction ratio $N = g_1 g_2$. In Ark Nexus, two-stage gearbox reflected inertia is computed explicitly from CAD/measured part inertias:

$$J_{\text{arm}} = J_r\,(g_1 g_2)^2 + J_1\,g_2^2 + J_2$$

where $J_r$ is rotor inertia, $J_1$ is stage-1 carrier/planet inertia, and $J_2$ is stage-2 output inertia. Verified Lumo Table S3/S4 constants (`menagerie_lite@1ff2506` & `mimicportal/lumo/lumo_constants.py` at `5dfda1d`):

| Motor Family | Ratio $N$ ($g_1, g_2$) | Reflected $J_{\text{arm}}$ (`kg·m²`) | Lumo Joint Assignments & Effort Caps |
| --- | --- | --- | --- |
| **`8513-22`** | `22.318` (`4.615`, `4.836`) | `0.044125913` | `hip_{pitch,roll,yaw}`, `knee`, `waist_yaw` (`130 Nm`, `1×`) |
| **`2×5016-25`** | `24.385` (`3.636`, `6.707`, dual) | `0.01738435` (`2 × 0.008692175`) | `ankle_pitch` (`60 Nm`), `ankle_roll` (`45 Nm`), `waist_pitch` (`60 Nm`), `waist_roll` (`50 Nm`) |
| **`5016-25`** | `24.385` (`3.636`, `6.707`) | `0.008692175` | `shoulder_{pitch,roll,yaw}`, `elbow`, `wrist_roll` (`30 Nm`, `1×`) |
| **`3907-36`** | `36.0` (`6.000`, `6.000`) | `0.0023836834` | `wrist_{pitch,yaw}` (`10 Nm`, `1×`) |

**Key physical insight (`code-inspected`)**: `menagerie_lite/scripts/lumo_actuator_model.py` cross-checks explicit subtree link inertia $I_{\text{subtree}}$ against `M[dof, dof]` from `mujoco.mj_fullM` to `rel_err < 1e-9`. On distal joints (`ankle`, `wrist`, `elbow`), reflected actuator armature $I_{\text{arm}}$ makes up a large fraction of effective joint-axis inertia $I_{\text{eff}} = I_{\text{subtree}} + I_{\text{arm}}$—meaning omitting `armature` in simulation severely under-predicts high-frequency joint impedance and destabilizes Sim2Real.

---

## 3. Principled BeyondMimic Implicit PD & Action Scaling (`code-inspected`)

Rather than hand-tuning per-joint PD gains by trial and error, `MimicPortal` applies the **BeyondMimic constant natural-frequency rule** (`NATURAL_FREQ = 10 Hz`, $\omega_n = 20\pi\text{ rad/s}$, `DAMPING_RATIO` $\zeta = 2.0$) scaled directly by each joint's reflected armature $I_{\text{arm}}$:

$$k_p = I_{\text{arm}}\,\omega_n^2, \qquad k_d = 2\,\zeta\,I_{\text{arm}}\,\omega_n, \qquad \alpha = \frac{0.25\,\tau_{\max}}{k_p}$$

Policy action $a \in [-1, 1]^{29}$ maps to desired joint positions around a bent-knee nominal stance $q_0$ (`DEFAULT_JOINT_POS`: `hip_pitch -0.312`, `knee 0.669`, `ankle_pitch -0.363`, `elbow 0.6`, `shoulder_pitch 0.2`, `left/right shoulder_roll ±0.2`):

```python
# BeyondMimic principled gain & action scale derivation (mimicportal/lumo/lumo_constants.py)
omega = 2.0 * math.pi * 10.0  # 10 Hz natural frequency
zeta = 2.0                    # overdamped response at armature scale

kp = i_arm * (omega ** 2)
kd = 2.0 * zeta * i_arm * omega
action_scale = 0.25 * tau_max / kp
q_target = default_joint_pos + action_scale * action
```

This guarantees that `action = ±1` requests `25%` of peak stall torque at nominal velocity around `q0` uniformly across heavy hip motors (`130 Nm`) and light wrist motors (`10 Nm`), avoiding gradient scale pathology during RL or BPTT optimization.

> [!WARNING] Cross-Repo Mismatch: Gallery Servos vs. Runtime BeyondMimic PD
> `menagerie_lite/lumo/lumo.xml` ships with uniform gallery servos (`kp=500, dampratio=1`) for standalone viewing, whereas `mimic_portal` (`lumo_constants.py`) loads derived unactuated `lumo_mjlab.xml` (`nu=0`) and injects the armature-scaled `10 Hz` BeyondMimic implicit PD gains plus `condim=3, priority=1` foot friction `[0.6, 0.005, 0.0001]` (`condim=1, priority=0` on non-foot geoms). Never compare rollouts across consumers without checking actuator and contact overrides ([Lumo 29-DoF](../embodiments/lumo-29dof.md)).

---

## 4. Single-Source Model Derivation & Collision Discipline (`code-inspected`)

In [Menagerie Lite](../projects/menagerie-lite.md), model variants follow a strict single-source derivation tree enforced by CI (`make all`, `--check` scripts):
1. **Source of Truth**: `lumo/lumo.xml` (29-DoF fixed-head; fuses `head_link`, `lidar_link`, `imu_1_link` onto `torso_link`; fuses `imu_2_link` onto `pelvis`; enforces symmetric `0.037 m` arm collision capsules).
2. **Derived Sim Asset**: `scripts/build-lumo-mjlab.py` -> `lumo/lumo_mjlab.xml` (`nq=36, nv=35, nu=0, nbody=31, ngeom=89`), inlining `<attach>` foot/neck collision sub-models and stripping `<option>`, `<default>`, `<actuator>` so training frameworks (`mjlab`, IsaacLab) own solver and PD definitions cleanly.
3. **Derived Kinematics Asset**: `scripts/build-lumo-urdf.py` -> `lumo/urdf/lumo.urdf` (30 links, 29 revolute joints, barrel-length cylinders, preserved provenance velocity limits) for `Pinocchio` / `PyRoki` / `CASADI` kinematics.
4. **Source-of-Truth Joint Order**: Always read `tuple(m.joint(i).name for i in range(m.njnt) if m.jnt_type[i] != mjJNT_FREE)` directly from MJCF rather than hardcoding lists across repos, and check sagittal-plane `mirror_signs` via `d.xaxis` reflection at `qpos0` (`lumo_constants.py`).

## Bridge to Subsequent Pillars

- Next: **Pillar 2** ([Model-Based Humanoid Control](model-based-humanoid-control.md)) shows how classical controllers approximate or linearize these same floating-base equations.
- Downstream: **Pillar 6** ([Sim2Real & Deployment](sim2real-and-deployment-engineering.md)) covers how armature, damping, and contact `solref` domain randomization bridge hardware variance at runtime.
