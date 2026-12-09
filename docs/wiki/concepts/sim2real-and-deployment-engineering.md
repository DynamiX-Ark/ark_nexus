---
title: "Pillar 6: Sim2Real, Latency & Deployment Parity Engineering"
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
  mimic_portal: "5dfda1d"
  menagerie_lite: "1ff2506"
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
    - "../handoffs/mimic-portal-to-rl-deploy.md"
    - "../projects/simulation-and-deployment.md"
---

# Pillar 6: Sim2Real, Latency & Deployment Parity Engineering

A controller that looks crisp at `50 Hz` inside `MuJoCo Warp` can still oscillate, slip, or trip on physical deployment due to **physics integration approximations, middleware topic latency, actuator/load mismatches, and subtle preprocessing skew**. This pillar turns Sim2Real from guesswork into concrete configuration rules and parity gates anchored in [MimicPortal](../projects/mimic-portal.md), [Mimic Portal -> RL Deploy](../handoffs/mimic-portal-to-rl-deploy.md), and [Simulation & Deployment](../projects/simulation-and-deployment.md).

---

## 1. Anatomy of the Humanoid Sim2Real Gap (`literature-claim` + `code-inspected`)

1. **Contact Solver & Geometry Simplifications**: Parallel GPU engines simplify collision hulls and differ in foot-ground compliance (spring-damper penalty vs. time-stepping complementarity, implicit vs. explicit Euler/RK integration). Always keep foot collision geometries consistent (`condim=3, priority=1, friction=[0.6, 0.005, 0.0001]` on Lumo feet vs. `condim=1` elsewhere in `lumo_constants.py`).
2. **Actuator Impedance & Unmodeled Inertias**: Reflected gearbox inertia (`J_arm`), joint viscous damping, and stator/driver bandwidth caps shift phase lag relative to ideal position servos ([Pillar 1](embodiment-dynamics-and-actuator-modeling.md)).
3. **Middleware & Sensor Latency**: Topic-based robotics middleware introduces `5–20 ms` command lag plus IMU/encoder filtering skew; policies trained with zero delay learn high-gain feedback that amplifies real-world transport delay into instability.
4. **Silent Frame / Convention Bugs**: Mismatched `wxyz` vs `xyzw` quaternions, MJCF vs URDF/DDS joint index permutations, or wrong `DEFAULT_JOINT_POS` / `action_scale` silently break deployment.

---

## 2. Deployment-Matched Domain Randomization (`code-inspected` in `mimic_portal/train.py`)

From `mimicportal/train.py` (`5dfda1d`), Ark Nexus exposes explicit randomization knobs matched directly to deployment hardware budgets—and ablations warn that **DR and latency must be tested under matching perturbed evaluation protocols**, not only clean zero-delay eval:

| CLI Flag (`train.py`) | Default Setting | Physical Quantity Perturbed | Engineering Rationale |
| --- | --- | --- | --- |
| `--act_lag` | `"1,4"` (`5–20 ms` at `200 Hz`) | Command transport delay (physics substeps) | Prevents policies from amplifying topic-based deployment latency into oscillation. |
| `--dr_solref` / `--dr_dampratio` | `"0.01,0.03"` / `"1,1"` | MuJoCo contact `solref` time constant & damping ratio | Covers footpad rubber compliance and floor stiffness variance. |
| `--dr_armature` | `"0.8,1.2"` | Per-joint reflected rotor armature multiplier | Handles effective inertia uncertainty across joints. |
| `--dr_damping` | `"0.8,1.2"` | Per-joint passive viscous damping multiplier | Captures gearbox friction and temperature variation. |
| `--wrist_payload` / `--payload_p0` | `2.0 kg` / `0.25` zero-load | Unmodeled wrist mass (`0–2 kg` per env) | Stabilizes upper-body tracking under held objects or sensor mounts. |
| `--dr_kp` / `--dr_kd` | `""` (optional `lo,hi`) | Per-joint PD stiffness & damping scaling | Available when low-level motor driver tracking bandwidth varies. |

---

## 3. Raw-Input ONNX Export Contracts (`code-inspected`)

To eliminate Python/C++ preprocessing drift between Stage 2 training and Stage 3 C++/Python deployment, `mimicportal/tools/export_deploy_onnx.py` embeds frame transformations and normalization **inside the exported ONNX graph** alongside a companion `.yaml` metadata file ([Mimic Portal -> RL Deploy](../handoffs/mimic-portal-to-rl-deploy.md)):

- **`DeployBlink` (`--interface joint`)**:
  - `proprio` `[H * (3J + 6)]` (`H * 93` for `J = 29`): per-step `[q - DEFAULT_JOINT_POS, dq, body_ang_vel, projected_gravity, prev_action]`.
  - `root_quat_hist` `[H * 8]`: robot root `wxyz` + reference root `wxyz` (ONNX computes relative 6D orientation `mat_to_6d(R_root^T R_ref)` inside the graph).
  - `ref_joint_pos` `[(K + 2) * 29]` & `ref_root` `[(K + 2) * 7]`: reference poses at `50 Hz` (`CONTROL_DT = 0.02 s`) for central finite-difference velocities inside ONNX.
- **`DeploySparse5` (`--interface sparse5`)**:
  - Same `proprio` & `root_quat_hist`, replacing dense joint goals with `ref_kp` `[(W + 1) * 6 * 7]` (world `pos + wxyz` of 6 keypoints: `pelvis`, `head/torso`, left/right `wrist`, left/right `ankle`).
- **Output Contract**: Raw normalized actions `a` in **`RobotSpec.joint_names` (MJCF tree) order**; runtime MUST reconstruct `q_target = DEFAULT_JOINT_POS + action_scale * a` using matching `action_scale = 0.25 * effort_limit / kp` and BeyondMimic PD gains.

---

## 4. Five Silent Deployment Bugs & Ark Nexus's 3-Gate Validation Ladder

### Five Checks Before Any Rollout
1. **Quaternion Order**: Confirm **`wxyz`** (`MuJoCo` / `MotionArrays`) vs `xyzw` (`ROS` / `SciPy`) at every boundary.
2. **Joint Index Order**: Assert exact string match against `MJCF` (`m.joint(i)`) rather than URDF alphabetical or DDS wire order.
3. **Rates**: Distinguish **`50 Hz`** policy control / goal central-difference step from **`200 Hz`** physics substeps (`decimation = 4`).
4. **Action Scale & Offset**: Confirm `DEFAULT_JOINT_POS` and `action_scale` match the exported `.yaml` rather than stale `rl_deploy` defaults.
5. **Model Provenance**: Record exact `menagerie_lite` commit and variant (`lumo_mjlab.xml`, never raw `lumo.xml` gallery gains).

### Ark Nexus's Three-Gate Validation Ladder (`GLOSSARY.md` & `docs/runs/`)
1. **Gate 1 — Deployment-Only Parity Check (Sim-to-Sim)**: Run old and refactored `rl_deploy` paths using the *same* known-good ONNX bundle, robot config, and test motion; assert agreement within tolerance across input preprocessing, ONNX action output, joint commands, and rollout survival.
2. **Gate 2 — End-to-End Simulation Check**: Run `Motion Studio -> MimicPortal -> RL Deploy` in MuJoCo simulation and record provenance under `docs/runs/`.
3. **Gate 3 — Separately Authorized Hardware Run**: Simulation gates NEVER substitute for hardware validation; physical runs require separate authorization and versioned `docs/runs/` logging (including binary checksums outside Git).
