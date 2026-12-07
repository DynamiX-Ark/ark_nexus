---
title: "Embodiment: Dobot Lumo (29-DoF Fixed-Head & Dex3-1 Variants)"
type: embodiment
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
related_adrs: []
relations:
  depends_on:
    - "../projects/menagerie-lite.md"
  contradicts: []
---

# Embodiment: Dobot Lumo (29-DoF Fixed-Head & Dex3-1 Variants)

**Dobot Lumo** is the primary humanoid robot platform targeted by the DynamiX Loop motion-control stack. Its canonical MuJoCo descriptions live in [Menagerie Lite](../projects/menagerie-lite.md) (`menagerie_lite/lumo/`).

## Model Variants & Provenance

| Variant | File Path (`menagerie_lite`) | DoF | Compiled Counts | Actuators & Collision Structure |
| --- | --- | --- | --- | --- |
| **Gallery Source of Truth** | `lumo/lumo.xml` | 29 | — | 29 position servos (`kp=500`, `dampratio=1`, native effort limits); fused `torso_link`, `pelvis`, `{left,right}_wrist_yaw_link`; symmetric `0.037 m` upper/forearm capsules; `<attach>` `foot_collisions.xml` (`left_`/`right_`) & `neck_handle_collisions.xml`. |
| **Derived mjlab / RL Model** | `lumo/lumo_mjlab.xml` | 29 | `nq=36, nv=35, nu=0, nbody=31, ngeom=89` | Generated via `scripts/build-lumo-mjlab.py`. Inlines `<attach>` sub-models onto `{left,right}_ankle_roll_link` and `torso_link`; strips `<option>`, `<default>`, `<actuator>`, and `<asset><model>`. Consumed by [MimicPortal](../projects/mimic-portal.md) at `data/lumo_29dof_mjlab/lumo_mjlab.xml`. |
| **Derived 29-DoF URDF** | `lumo/urdf/lumo.urdf` | 29 | 30 links, 29 revolute joints | Generated via `scripts/build-lumo-urdf.py`. Reduces 39 capsule colliders to barrel-length cylinders and preserves velocity limits from `lumo/provenance/29dof/astro_p2_29dof.urdf`. |
| **Dexterous-Hand Variant** | `lumo/lumo_with_hands.xml` | 43 (29 + 14) | — | Synchronized with `lumo.xml` non-hand colliders and `0.037 m` symmetric arm radii; adds 14 Dex3-1 finger DoFs, silver visuals, and `fist` keyframe (not selected on default reset). |

## Joint Ordering, Frames & Rates

- **Source-of-truth joint order**: Defined by the MJCF kinematic tree (`m.joint(i)` excluding `mjJNT_FREE`), enforced by `mimicportal.lumo.lumo_constants._joint_names(m)` and required by `MotionArrays` (`(T, 29)` in `joint_names` order).
- **Fused moving bodies**: `torso_link` fuses `waist_roll_link`, `torso_link`, `head_link`, `lidar_link`, and `imu_1_link`; `pelvis` fuses `imu_2_link`; `{left,right}_wrist_yaw_link` fuses `{left,right}_hand_link`.
- **MimicPortal 14 tracked bodies**: `pelvis`, `left_hip_roll_link`, `left_knee_link`, `left_ankle_roll_link`, `right_hip_roll_link`, `right_knee_link`, `right_ankle_roll_link`, `torso_link`, `left_shoulder_roll_link`, `left_elbow_link`, `left_wrist_yaw_link`, `right_shoulder_roll_link`, `right_elbow_link`, `right_wrist_yaw_link`.
- **Spawn & control rates in MimicPortal**: `INIT_POS = (0.0, 0.0, 0.624)`, `wxyz` root quaternion, `50 Hz` control (`CONTROL_DT = 0.02 s`), `200 Hz` physics.

## Consumer Overrides & Cross-Repo Mismatches

> [!WARNING] Cross-Repo Mismatch / Open Gap: Gallery Servos vs. BeyondMimic Armature PD
> `menagerie_lite/lumo/lumo.xml` uses uniform `kp=500, dampratio=1` position servos, whereas `mimic_portal` (`src/mimicportal/lumo/lumo_constants.py`) loads unactuated `lumo_mjlab.xml` (`nu=0`) and injects **BeyondMimic-style implicit PD** (`NATURAL_FREQ = 10 Hz`, `DAMPING_RATIO = 2.0`), `DEFAULT_JOINT_POS` offsets, `action_scale = 0.25 * effort_limit / kp`, and `condim=3, priority=1` foot contact overrides (`friction = [0.6, 0.005, 0.0001]`). Never assume `lumo.xml` and `lumo_mjlab.xml` under MimicPortal/RL Deploy share identical actuator dynamics without checking consumer constants.

From `mimicportal/lumo/lumo_constants.py` (`5dfda1d`):
- **Reflected motor armatures**: `ARMATURE_3907_36 = 0.0023836834`, `ARMATURE_5016_25 = 0.008692175`, `ARMATURE_8513_22 = 0.044125913`.
- **Effort limits & motors**: `hip_{pitch,roll,yaw}`, `knee`, `waist_yaw` (`130 Nm`, `8513-22`); `ankle_pitch`, `waist_pitch` (`60 Nm`, `2×5016-25`); `waist_roll` (`50 Nm`, `2×5016-25`); `ankle_roll` (`45 Nm`, `2×5016-25`); `shoulder_*`, `elbow`, `wrist_roll` (`30 Nm`, `5016-25`); `wrist_{pitch,yaw}` (`10 Nm`, `3907-36`).
- **Default pose offsets (`DEFAULT_JOINT_POS`)**: `.*_hip_pitch_joint: -0.312`, `.*_knee_joint: 0.669`, `.*_ankle_pitch_joint: -0.363`, `.*_elbow_joint: 0.6`, `left_shoulder_roll_joint: 0.2`, `right_shoulder_roll_joint: -0.2`, `.*_shoulder_pitch_joint: 0.2` (remaining joints `0.0`).
