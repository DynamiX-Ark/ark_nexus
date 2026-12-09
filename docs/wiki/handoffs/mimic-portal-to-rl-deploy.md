---
title: "Handoff: Mimic Portal -> RL Deploy"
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
  mimic_portal: "5dfda1d"
  menagerie_lite: "1ff2506"
sources:
  - "../sources/org-baseline-2026-12-07.md"
related_adrs: []
relations:
  depends_on:
    - "../projects/mimic-portal.md"
    - "../projects/simulation-and-deployment.md"
    - "../embodiments/lumo-29dof.md"
---

# Handoff: Mimic Portal -> RL Deploy

Documents the Stage 2 -> Stage 3 policy bundle boundary between [MimicPortal](../projects/mimic-portal.md) and [RL Deploy](../projects/simulation-and-deployment.md), tracking the open deployment decisions in [docs/wiki.md](../../wiki.md#open-decisions).

## Producer Output vs. Consumer Input (Code-Verified)

From `mimic_portal/tools/export_deploy_onnx.py` (`5dfda1d`), `export_deploy_onnx.py` wraps raw sim-to-real inputs inside the ONNX graph (`DeployBlink` or `DeploySparse5`) and emits a companion `.yaml` config:

### 1. `--interface joint` (`DeployBlink`)
- `proprio` (`[H * 93]` for `J=29`): Per history step `[joint_pos - DEFAULT_JOINT_POS (29), joint_vel (29), body root angular vel (3), projected gravity (3), previous action (29)]` (`P = 3*J + 6 = 93`).
- `root_quat_hist` (`[H * 8]`): Robot root quaternion (`wxyz`, motion frame) + reference root quaternion (`wxyz`). Graph computes relative `6D` orientation `mat_to_6d(R_root^T R_ref)` and optional `--obs_err kp` keypoint errors.
- `ref_joint_pos` (`[(K + 2) * 29]`): Reference joint positions at frames `f .. f+K+1` (central differences at `50 Hz`).
- `ref_root` (`[(K + 2) * 7]`): Reference root position + `wxyz` quaternion at frames `f .. f+K+1`.

### 2. `--interface sparse5` (`DeploySparse5`)
- `proprio` (`[H * P]`) and `root_quat_hist` (`[H * 8]`).
- `ref_kp` (`[(W + 1) * 6 * 7]`): World position + `wxyz` quaternion of 6 tracked bodies (`pelvis`, `head/torso`, `left_wrist`, `right_wrist`, `left_ankle`, `right_ankle` via `motion.sparse5_bodies`) at frames `f .. f+W`.

## Coordinate Frames, Joint Order & Scaling

- **Action semantics**: Policy outputs raw normalized actions in `RobotSpec.joint_names` order; actual joint position targets require `q_target = DEFAULT_JOINT_POS + action_scale * action`, with `action_scale = 0.25 * effort_limit / kp` and BeyondMimic implicit PD gains (`kp`, `kd` from reflected armatures in [Lumo 29-DoF](../embodiments/lumo-29dof.md)).
- **Control rate**: Policy goal builder assumes **`50 Hz`** (`CONTROL_DT = 0.02 s`) central differences, while simulation physics runs at **`200 Hz`**.

## Open Standardization Decisions

1. **Deployment-side vs ONNX-bundled settings**: Verify which normalization, `DEFAULT_JOINT_POS`, `action_scale`, `kp`/`kd`, and history buffer settings are read from the exported `.yaml` vs hardcoded in `rl_deploy`.
2. **Deployment-only parity tolerances**: Define explicit tolerances (observation delta, ONNX output delta, joint torque/position command delta, rollout survival) on a repeatable Lumo case before evaluating the refactored stack in [docs/runs/](../../runs/README.md).
3. **Sync `rl_deploy` checkout**: Once `../dobot-ws/rl_deploy` is attached, inspect its actual loader via `ark-wiki` `sync-repo` to verify consumer parity.
