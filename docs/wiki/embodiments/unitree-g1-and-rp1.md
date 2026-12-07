---
title: "Embodiment: Unitree G1, RoboParty RP1 & RealSense D435i"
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
  motion_studio: "83fbe0f"
  mimic_portal: "5dfda1d"
sources:
  - "../sources/org-baseline-2026-12-07.md"
related_adrs: []
relations:
  depends_on:
    - "../projects/menagerie-lite.md"
  applies_to:
    - "../projects/motion-studio.md"
    - "../projects/mimic-portal.md"
---

# Embodiment: Unitree G1, RoboParty RP1 & RealSense D435i

Alongside [Dobot Lumo](lumo-29dof.md), DynamiX Loop uses **Unitree G1**, **RoboParty RP1**, and **RealSense D435i** as cross-project reference embodiments and sensor descriptions.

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
