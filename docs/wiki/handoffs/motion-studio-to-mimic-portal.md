---
title: "Handoff: Motion Studio -> Mimic Portal"
type: handoff
status: active
confidence: high
evidence_tier: code-inspected
created: 2026-12-07
updated: 2026-12-07
last_verified: 2026-12-07
supersedes: []
superseded_by: null
repo_refs:
  motion_studio: "83fbe0f"
  mimic_portal: "5dfda1d"
  menagerie_lite: "1ff2506"
sources:
  - "../sources/org-baseline-2026-12-07.md"
related_adrs: []
relations:
  depends_on:
    - "../projects/motion-studio.md"
    - "../projects/mimic-portal.md"
    - "../embodiments/lumo-29dof.md"
  uses:
    - "../concepts/motion-retargeting-methods.md"
---

# Handoff: Motion Studio -> Mimic Portal

Documents the Stage 1 -> Stage 2 boundary between [Motion Studio](../projects/motion-studio.md) (retargeted dataset producer) and [MimicPortal](../projects/mimic-portal.md) (policy trainer/consumer), linked to the open decision in [docs/wiki.md](../../wiki.md#open-decisions).

## Producer Output vs. Consumer Input (Code-Verified)

- **Consumer (`mimic_portal/src/mimicportal/robot.py` & `motion.py`)**:
  - `RobotSpec.load_motion(path)` must return `MotionArrays`:
    - `root_pos`: `np.ndarray` shape `(T, 3)` (meters, world frame)
    - `root_quat`: `np.ndarray` shape `(T, 4)` in **`wxyz` order**
    - `joint_pos`: `np.ndarray` shape `(T, J)` in **exact `RobotSpec.joint_names` (MJCF) order** (`J = 29` for Lumo/G1)
    - `src_fps`: `float`
  - `MotionLib` resamples every input clip to **50 Hz** (`CONTROL_DT = 0.02 s`) using linear interpolation on `root_pos` / `joint_pos` and `quat_slerp` on `root_quat`, then computes velocities (`v`, `w`, `qd`) by central differences and builds tracked-body FK from the MJCF (`lumo_mjlab.xml`).
- **Producer (`motion_studio`)**:
  - Hosts independent retargeting backends (`UMR`, `ProtoMotions/PyRoki`, `hhtools`, `hiphi2smplx`).
  - As noted in [docs/pipeline.md](../../pipeline.md), Motion Studio's actual serialized export schema must be verified directly against MimicPortal's loader (`load_npz` / CSV loaders) before freezing a canonical cross-repo contract.

## Coordinate Frames, Joint Order & Scaling

- **Joint ordering**: `mimicportal.lumo.lumo_constants` reads `joint_names` directly from `data/lumo_29dof_mjlab/lumo_mjlab.xml`. Any retargeting backend exporting in URDF or custom order must remap to MJCF joint order or fail loudly with explicit metadata.
- **Quaternion convention**: MimicPortal expects **`wxyz`**; exports using `xyzw` must convert explicitly at the handoff adapter.
- **Fixed-head & Dex3-1 variants**: Stage 1 exports must record whether the target is fixed-head 29-DoF Lumo (`lumo_mjlab.xml`) or 43-DoF `lumo_with_hands.xml` ([Lumo 29-DoF](../embodiments/lumo-29dof.md)).

## Open Standardization Decisions

1. Which Motion Studio export format (`.npz` keys, metadata sidecar, units, `src_fps`, `joint_names`, quaternion tag) will become canonical for Lumo training?
2. Which quality/jump-rejection filters (such as MimicPortal's `~30°` jump removal in [Humanoid Motion Corpora](../datasets/humanoid-motion-and-manipulation-corpora.md)) belong in Stage 1 export vs Stage 2 ingestion?
3. When verified end-to-end, promote the contract into `docs/adr/` via `ark-wiki` `promote`.
