---
title: "Project: MimicPortal"
type: project
status: active
confidence: high
evidence_tier: sim-validated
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
  applies_to:
    - "../embodiments/lumo-29dof.md"
    - "../embodiments/unitree-g1-and-rp1.md"
  uses:
    - "../datasets/humanoid-motion-and-manipulation-corpora.md"
  validates:
    - "../comparisons/supermimic-vs-partymimic-vs-dobotmimic.md"
    - "../handoffs/mimic-portal-to-rl-deploy.md"
---

# Project: MimicPortal

## Role in DynamiX Loop

**MimicPortal** (`../mimic_portal`) is **Stage 2** of the DynamiX Loop pipeline: RL / model-based whole-body motion tracking policy training, evaluation, and ONNX policy bundle export targeting **Dobot Lumo**, **Unitree G1**, and **RoboParty RP1**.

It builds on the differentiable world model and backpropagation-through-time (BPTT) recipe introduced by **SuperMimic** via **PartyMimic** (synced at commit `0897936`) and extends it with the **DobotMimic** and **Stable DobotMimic** architectures evaluated across **137 trained models** and **126 paired ablations** on 29-DoF Dobot Lumo (see [SuperMimic vs PartyMimic vs DobotMimic](../comparisons/supermimic-vs-partymimic-vs-dobotmimic.md)).

## Owned Components & Entrypoints

- **Training & robots (`src/mimicportal/`)**:
  - `robot.py`: Defines `RobotSpec` (`get_robot(name)` loading `mimicportal.<name>.<name>_constants.SPEC`) with `--robot` targets `g1mj`, `rp1`, `g1`, and `lumo`.
  - `motion.py`: `MotionLib` resamples retargeted clips to **50 Hz** (`CONTROL_DT = 0.02`), builds future goal vectors, and supports two policy interfaces: `--interface joint` and `--interface sparse5` (plus `--obs_err none|kp`).
  - `lumo/lumo_constants.py`: Consumes `data/lumo_29dof_mjlab/lumo_mjlab.xml` (`menagerie_lite` derived model) with BeyondMimic-style implicit PD and foot contact overrides (see [Lumo 29-DoF](../embodiments/lumo-29dof.md)).
- **CLI scripts**:
  - `scripts/train.sh` / `uv run python -m mimicportal.train`
  - `scripts/eval.sh`
  - `tools/export_deploy_onnx.py`: Exports raw-input `DeployBlink` (`--interface joint`) or `DeploySparse5` (`--interface sparse5`) ONNX graphs alongside deploy YAML configs.
- **Bundled upstream baseline checkpoints**: `checkpoints/g1_mlp.pt` (`g1mj`), `checkpoints/rp1_mlp.pt` (`rp1`), and `checkpoints/rp1_dh116s_g3.{onnx,yaml,pt}` (`RP1 + DH116S` `sparse5` grasping).

## Dependencies & Pinned Revisions

- Requires Linux `x86_64`, NVIDIA GPU with CUDA 12.8 driver, `uv`, `mjlab`, `MuJoCo Warp`, and `torch 2.9.0` (CUDA 12.8).
- Tracks upstream PartyMimic commit `0897936` (see `../mimic_portal/UPSTREAM.md`).
- Consumes Lumo MJCF derived from [Menagerie Lite](menagerie-lite.md) (`data/lumo_29dof_mjlab/lumo_mjlab.xml`).

## Open Questions & Verification Gate

- **Upstream handoff (`Motion Studio -> Mimic Portal`)**: Standardizing retargeted motion export formats and metadata into `MotionLib` ([Motion Studio -> Mimic Portal](../handoffs/motion-studio-to-mimic-portal.md)).
- **Downstream handoff (`Mimic Portal -> RL Deploy`)**: Verifying exact ONNX + YAML input/output layout, action scaling, and observation history parity in deployment simulation ([Mimic Portal -> RL Deploy](../handoffs/mimic-portal-to-rl-deploy.md)).
- Note: Passing MimicPortal simulation evaluations (200 Hz physics / 50 Hz control) is simulation evidence only, not evidence of a hardware run.
