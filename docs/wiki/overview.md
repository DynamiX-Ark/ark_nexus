# DynamiX Ark Centroid Overview

This overview is the high-level architectural synthesis of the DynamiX Ark humanoid control organization, compiled in `ark_nexus` (Ark Nexus) from the active codebases and roadmap tracks (seeded from [the 2026-12-07 organization baseline](sources/org-baseline-2026-12-07.md)). For page-by-page navigation, start at [index.md](index.md).

## End-to-End Humanoid Stack

DynamiX Ark targets whole-body humanoid motion control, interaction, and embodied intelligence—centered on the 29-DoF **Dobot Lumo** platform alongside **Unitree G1** and **RoboParty RP1** reference embodiments:

```text
[Motion Generation & Capture]     Kimodo · MotionBricks · Ego Humanoid / GVHMR
              │
              ▼
[Stage 1: Motion Studio]          UMR · ProtoMotions + PyRoki · hhtools · hiphi2smplx
              │  (retargeted 50 Hz root poses + joint trajectories)
              ▼
[Stage 2: MimicPortal & BFMs]     DobotMimic / SuperMimic · UFO · P-BFM · I-BFM
              │  (ONNX policy bundle + YAML config)
              ▼
[Stage 3: RL Deploy]              Sim-to-Sim Parity -> Separately Authorized Hardware -> Real-to-Sim
              ▲
              │  (shared MJCF / URDF provenance)
       [Menagerie Lite]           lumo (29-DoF & Dex3-1) · unitree_g1 · realsense_d435i
```

## Active Repositories vs. Research Tracks

1. **Core Pipeline & Model Catalog (Local Checkouts)**:
   - [Menagerie Lite](projects/menagerie-lite.md): Canonical MuJoCo `3.11.0` robot and sensor descriptions ([Lumo 29-DoF](embodiments/lumo-29dof.md), [Unitree G1 & RP1](embodiments/unitree-g1-and-rp1.md)).
   - [Motion Studio](projects/motion-studio.md): Adapter-first motion retargeting workbench and Local Studio UI ([Motion Retargeting Methods](concepts/motion-retargeting-methods.md)).
   - [MimicPortal](projects/mimic-portal.md): Differentiable world-model + BPTT whole-body tracker (`137` evaluated Lumo models and `126` paired ablations in [SuperMimic vs PartyMimic vs DobotMimic](comparisons/supermimic-vs-partymimic-vs-dobotmimic.md); corpus pipeline in [Humanoid Motion & Manipulation Corpora](datasets/humanoid-motion-and-manipulation-corpora.md)).
   - [Simulation & Deployment](projects/simulation-and-deployment.md): Immediate priority workstream bridging `MimicPortal -> RL Deploy` via deployment-only sim-to-sim parity before any hardware run.
2. **Broader Organization Tracks**:
   - Synthesized in [Humanoid Research Tracks](projects/humanoid-research-tracks.md): Motion Generation (`Kimodo`, `MotionBricks`, `PredActor`), Skill Primitives & Composition (`UFO`, `GPC`, `SMP`), Perception & Interaction (`P-BFM`, `I-BFM`), Representation & World Models (`INTACT-JEPA`, `SADL`), and Task Intelligence.

## Humanoid Control Know-How (Six-Pillar Handbook)

For first-principles theory, classical-to-BFM algorithm tradeoffs, and Ark Nexus's own measured engineering recipes (`J_arm` PD derivation, `SHAC/BPTT` 126-ablation recipes, ONNX parity), start at:

- [Humanoid Control Know-How (Hub)](concepts/humanoid-control-know-how.md) — Six-pillar guide and two Ark Nexus onboarding paths.
- [Humanoid Control Architectures & Paradigms (Decision Atlas)](comparisons/humanoid-control-architectures-and-paradigms.md) — System roadmaps and controller comparison matrices.
- [Humanoid Control Map (Obsidian Canvas)](humanoid-control-know-how.canvas) — Visual progression from Lumo actuator physics to BPTT, BFMs, and Sim2Real deployment.

## Party OS Ecosystem & 3-System Taxonomy

Alongside the local Ark Nexus pipeline, RoboParty's **Party OS** ecosystem ([Party OS Catalog Card](sources/party-os-catalog-2026.md), [Stage 1.5 Paper Verification Session](sources/session-2026-12-10-stage-1-5-paper-verification.md)) is mapped onto DynamiX Ark's 5-direction roadmap in [Party OS Architectural Taxonomy & Roadmap Map](concepts/party-os-map.md). Because **System 1** remains a capability gap on humanoids (`INTACT-JEPA` and `SADL` cover only 2D/tabletop and fixed-arm tasks, `RP_VLA / SNAP-RL` is article-only, and `GPC`/`SMP` are unshipped), current humanoid flows use a direct **`S2 -> S0` bypass**:

- **[System 0: Physical Control](concepts/system-0-physical-control.md)** — High-rate whole-body tracking, unsupervised BFMs, diffusion, terrain perception, and object interaction ([PartyMimic](sources/party-os-party-mimic.md), [MimicLite](sources/party-os-mimic-lite.md), [UFO & TeCH](sources/party-os-ufo-bfm.md), [PredActor](sources/party-os-predactor.md), [I-BFM](sources/party-os-i-bfm.md), [P-BFM](sources/party-os-p-bfm.md)).
- **[System 1: Reusable Skills](concepts/system-1-reusable-skills.md)** — Representation/alignment world models and unshipped humanoid `VLA / WAM` capability gap ([INTACT-JEPA](sources/party-os-intact-jepa.md), [SADL](sources/party-os-sadl.md)).
- **[System 2: Task Intelligence](concepts/system-2-task-intelligence.md)** — `roadmap-only` `Agentic Humanoid` planning/memory alongside spatial localization and operator scaffolding ([VIStream & RP1/VLA Papers](sources/party-os-vistream.md), [RoboParty Agent & RSI Infra](sources/party-os-roboparty-agent-infra.md)).
- **[Party Infra](concepts/party-infra.md)** — Cross-cutting `Real2Sim2Real`, retargeting, hardware/deploy grounding, `47`/`48`/`12` corpora discrepancy, Know-How, and `Agent RSI` ([hhtools, GMR & GVHMR](sources/party-os-hhtools-and-retargeting.md), [RoboHome & Scene2Sim](sources/party-os-robohome-and-scene2sim.md), [RoboRAS](sources/party-os-roboras.md), [RoboParty Hardware Platforms](sources/party-os-roboparty-hardware-platforms.md), [RoboParty Motion Control Know-How](sources/roboparty-motion-control-know-how-2026.md)).

## Open Cross-Repo Bottlenecks

- **[Motion Studio -> Mimic Portal](handoffs/motion-studio-to-mimic-portal.md)**: Standardize canonical retargeted export fields (`root_pos`, `wxyz` root orientation, MJCF joint order, source FPS, and Dex3-1 / fixed-head handling).
- **[Mimic Portal -> RL Deploy](handoffs/mimic-portal-to-rl-deploy.md)**: Align ONNX input contracts (`DeployBlink` vs `DeploySparse5`), BeyondMimic armature-scaled implicit PD gains (`kp`, `kd`, `DEFAULT_JOINT_POS`, `action_scale`), and sim-to-sim comparison tolerances.
- **Lumo Model Provenance**: Keep `menagerie_lite/lumo/lumo_mjlab.xml` synced into consumers while documenting consumer-side contact and PD overrides in [Lumo 29-DoF](embodiments/lumo-29dof.md).
