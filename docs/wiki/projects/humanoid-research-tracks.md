---
title: "Project: Broader DynamiX Loop Humanoid Research Tracks"
type: project
status: active
confidence: medium
evidence_tier: literature-claim
created: 2026-12-07
updated: 2026-12-07
last_verified: 2026-12-07
supersedes: []
superseded_by: null
repo_refs:
  dynamix_loop_nexus: "a607131"
sources:
  - "../sources/org-baseline-2026-12-07.md"
related_adrs: []
relations:
  applies_to:
    - "../embodiments/lumo-29dof.md"
    - "../embodiments/unitree-g1-and-rp1.md"
  depends_on:
    - "../projects/mimic-portal.md"
    - "../datasets/humanoid-motion-and-manipulation-corpora.md"
---

# Project: Broader DynamiX Loop Humanoid Research Tracks

## Role in DynamiX Loop

Beyond the 3-stage core motion-control pipeline ([Motion Studio](motion-studio.md) -> [MimicPortal](mimic-portal.md) -> [RL Deploy](simulation-and-deployment.md)) and [Menagerie Lite](menagerie-lite.md), DLN coordinates five organization-wide research and capability tracks documented in [roadmap/README.md](../../../roadmap/README.md) and [site/index.html](../../../site/index.html).

## Organization Capability Tracks

| Track | Modules / References | Status in DLN | Role & Upstream References |
| --- | --- | --- | --- |
| **Motion Generation** | NVIDIA `Kimodo`, `MotionBricks`, `PredActor`, `Ego Humanoid` | Referenced / evaluating | Generate reference motions from text prompts (`Kimodo`) or keyframes in Newton simulation (`MotionBricks`) to feed whole-body tracking policies; `PredActor` (`MasterYip/PredActor`) explores action/motion diffusion; `Ego Humanoid` targets robot-free human capture (e.g., `GVHMR`). |
| **Skill Primitives & Composition** | `UFO` (FB & TeCH), `GPC`, `SMP` | **`UFO` In Use**; `GPC`/`SMP` investigating | `UFO` (`Roboparty/UFO`) learns unsupervised reusable humanoid behaviors using Forward-Backward (FB) representations and TeCH; `GPC` composes motor primitives and `SMP` shapes motion during training. |
| **Perception & Interaction Stack** | `P-BFM`, `I-BFM` | **In Use** | `P-BFM` (`Roboparty/P-BFM`) learns terrain-adaptive locomotion and parkour; `I-BFM` (`Roboparty/I-BFM-Code`) learns whole-body object interaction (e.g., box carrying on G1 `deploy/g1_carry_box_166m` and table tennis demos). |
| **Representation Learning & World Models** | `INTACT-JEPA`, `SADL` | Upstream reference forks | `INTACT-JEPA` (`zju3dv/INTACT-JEPA`) explores predictive world modeling from goal/action intent; `SADL` (`zju3dv/SADL`) uses Supply And Demand Loss to prevent representation collapse. |
| **Task Intelligence** | Planning, episodic/semantic memory, EQA/VLN/3D scene reasoning | Reserved / longer-term | Long-horizon task decomposition, memory, and embodied reasoning over agent benchmarks (`ALFRED`, `EgoPlan-Bench`, `RoboVQA`, `OpenEQA`, `VLN-CE`, `ScanQA`, `SQA3D`). |

## Integration Principle for the Centroid Wiki

- As any of these tracks acquires a local checkout or experimental benchmark on **Lumo** or **G1**, create a dedicated `projects/<track>.md` page via `sync-repo` or `ingest` and update [overview.md](../overview.md) and [index.md](../index.md).
- Keep upstream reference claims tagged `evidence_tier: literature-claim` until locally reproduced and verified in simulation (`sim-validated`).
