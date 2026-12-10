---
title: "Project: Broader DynamiX Ark Humanoid Research Tracks"
type: project
status: active
confidence: medium
evidence_tier: literature-claim
created: 2026-12-07
updated: 2026-12-10
last_verified: 2026-12-10
verified_at: 2026-12-10
maturity: "roadmap-only"
sources_read:
  - "docs/wiki/sources/party-os-catalog-2026.md"
  - "docs/wiki/overview/party-os-map.md"
  - "docs/wiki/systems/system-0-physical-control.md"
  - "docs/wiki/systems/system-1-reusable-skills.md"
  - "docs/wiki/systems/system-2-task-intelligence.md"
  - "docs/wiki/systems/party-infra.md"
  - "roadmap/README.md"
  - "roadmap/assets/dynamix-ark-control-loop-en.svg"
sources_inaccessible:
  - "https://roboparty.feishu.cn/wiki/GvUxwKVeNiGa7kku6vEcvqfKn87 (302 login gate on GET / 404 on HEAD)"
  - "https://lab.roboparty.com/en/projects/partydojo (404)"
  - "https://lab.roboparty.com/en/projects/vistream (404)"
  - "https://lab.roboparty.com/en/projects/gpc (404)"
  - "https://lab.roboparty.com/en/projects/smp (404)"
  - "https://lab.roboparty.com/en/projects/motionbricks (404)"
  - "https://lab.roboparty.com/en/projects/romomo (404)"
  - "https://lab.roboparty.com/en/projects/rp1 (404)"
  - "https://lab.roboparty.com/en/projects/kimodo (404)"
  - "Public code/weights for RP_VLA / SNAP-RL (roboparty.com/articles/icra-2026-vla) and From Hitter to Player (arXiv:2610.14067)"
supersedes: []
superseded_by: null
repo_refs:
  ark_nexus: "90bdc3a"
sources:
  - "../sources/org-baseline-2026-12-07.md"
  - "../sources/party-os-catalog-2026.md"
related_adrs: []
relations:
  applies_to:
    - "../embodiments/lumo-29dof.md"
    - "../embodiments/unitree-g1-and-rp1.md"
  depends_on:
    - "../projects/mimic-portal.md"
    - "../datasets/humanoid-motion-and-manipulation-corpora.md"
    - "../systems/system-0-physical-control.md"
    - "../systems/system-1-reusable-skills.md"
    - "../systems/system-2-task-intelligence.md"
    - "../systems/party-infra.md"
  uses:
    - "../overview/party-os-map.md"
    - "../projects/party-mimic.md"
    - "../projects/mimic-lite.md"
    - "../projects/ufo-bfm.md"
    - "../projects/predactor.md"
    - "../projects/i-bfm.md"
    - "../projects/p-bfm.md"
    - "../projects/intact-jepa.md"
    - "../projects/sadl.md"
    - "../projects/hhtools-and-retargeting.md"
    - "../projects/robohome-and-scene2sim.md"
    - "../projects/roboras.md"
    - "../projects/roboparty-hardware-platforms.md"
    - "../projects/roboparty-agent-infra.md"
    - "../projects/vistream.md"
  validates: []
  contradicts: []
---

# Project: Broader DynamiX Ark Humanoid Research Tracks

## Role in DynamiX Ark

Beyond the 3-stage core motion-control pipeline ([Motion Studio](motion-studio.md) -> [MimicPortal](mimic-portal.md) -> [RL Deploy](simulation-and-deployment.md)) and [Menagerie Lite](menagerie-lite.md), Ark Nexus coordinates five organization-wide research and capability tracks documented in [roadmap/README.md](../../../roadmap/README.md) and [site/index.html](../../../site/index.html). For the full 3-system Party OS synthesis (`S2 -> S1 -> S0 -> Hardware` and the active `S2 -> S0` bypass), see [Party OS Architectural Taxonomy & Roadmap Map](../overview/party-os-map.md) and the dedicated system pages ([System 0](../systems/system-0-physical-control.md), [System 1](../systems/system-1-reusable-skills.md), [System 2](../systems/system-2-task-intelligence.md), [Party Infra](../systems/party-infra.md)).

## Organization Capability Tracks

| Track | Modules / References | Status in Ark Nexus & Party OS | Role & Cross-Linked Pages |
| --- | --- | --- | --- |
| **Motion Generation & Tracking** | `PartyMimic`, `MimicLite`, [PredActor](predactor.md), [RoboHome & Scene2Sim](robohome-and-scene2sim.md), `Ego Humanoid`, `Kimodo`, `MotionBricks`, `MimicAll` | `PartyMimic` / `MimicLite` / `PredActor` / `RoboHome` **upstream code shipped**; `Ego Humanoid` `roadmap-only`; `Kimodo`/`MotionBricks`/`MimicAll` **Ark Nexus-only** | Tracking & diffusion: [PartyMimic](party-mimic.md), [MimicLite](mimic-lite.md), [PredActor](predactor.md); scene/video gen: [RoboHome & Scene2Sim](robohome-and-scene2sim.md), [hhtools, GMR & GVHMR](hhtools-and-retargeting.md). |
| **Skill Primitives & Composition** | [UFO & TeCH](ufo-bfm.md), `GPC`, `SMP` | **`UFO` (`FB` + `TeCH`) upstream code shipped**; `GPC`/`SMP` **Ark Nexus-only `roadmap-only`** | [UFO & TeCH](ufo-bfm.md) learns unsupervised whole-body primitives via `FB-CPR-Aux` and contrastive `TeCH` (`--agent tech`); `GPC` and `SMP` have no code or Party OS portal presence. |
| **Perception & Interaction Stack** | [P-BFM](p-bfm.md), [I-BFM](i-bfm.md), `From Hitter to Player`, `Perceptive Loco`, `Perceptive Parkour · HSI`, `HOI` | **`P-BFM` & `I-BFM` upstream code shipped** (`literature-claim`); `From Hitter to Player` **paper-only**; `Perceptive Loco`/`HSI`/`HOI` `roadmap-only` | [P-BFM](p-bfm.md) (`D435i` depth locomotion/recovery, no local CLI weights or deploy controller); [I-BFM](i-bfm.md) (whole-body Carry/Push/Kick, G1 Carry deploy only); `arXiv:2610.14067` tracked in [VIStream](vistream.md). |
| **Representation Learning & World Models (System 1)** | [INTACT-JEPA](intact-jepa.md), [SADL](sadl.md), `RP_VLA / SNAP-RL`, `VLA / WAM` | **Capability gap on humanoids**: `INTACT`/`SADL` ship 2D/fixed-arm code only; `RP_VLA / SNAP-RL` **article-only**; humanoid `VLA / WAM` `roadmap-only` | [INTACT-JEPA](intact-jepa.md) (`v1` RoboParty fork vs `v2` `zju3dv` upstream) and [SADL](sadl.md) report zero humanoid embodiments; `RP_VLA / SNAP-RL` (`roboparty.com/articles/icra-2026-vla`) summarized in [VIStream](vistream.md). |
| **Task Intelligence & Agent / RSI Infra (System 2 + Party Infra)** | [VIStream](vistream.md), [RoboParty Agent Infra](roboparty-agent-infra.md), [RoboRAS](roboras.md), [Hardware Platforms](roboparty-hardware-platforms.md), `PartyDojo`, `Agentic Humanoid`, `Agent RSI` | **`VIStream` core-only** (`~1.55` Hz, unlisted); `LabWeft`/`roboparty_mcp`/`roboparty_skills` **shipped operator tools**; `PartyDojo` **Ark Nexus-only**; `Agentic Humanoid`/`Agent RSI` `roadmap-only` | Spatial VIO in [VIStream](vistream.md), MCP/Skills/`LabWeft` in [RoboParty Agent Infra](roboparty-agent-infra.md), calibration/Real2Sim in [RoboRAS](roboras.md), and `RP1`/`RPO`/`ROMOMO`/`DH116S` in [RoboParty Hardware Platforms](roboparty-hardware-platforms.md). |

> [!WARNING] Six Ark Nexus-Referenced Names Absent From Official Party OS Sources
> Per [Party OS Catalog Card (2026-12-10)](../sources/party-os-catalog-2026.md), six module names referenced in Ark Nexus (`roadmap/README.md`, `dynamix-ark-control-loop-en.svg`, and earlier notes here) do **not** appear in `Roboparty/Party_OS@e89f186`, `roboparty.com/documents/party-os`, or `lab.roboparty.com` (and return `404` on `/en/projects/*`):
> 1. **`PartyDojo`** (System 2 `Replanning`)
> 2. **`MotionBricks`** (Motion Generation / Party Infra)
> 3. **`GPC`** (System 1 `Primitives & composition`)
> 4. **`SMP`** (System 1 `Primitives & composition`)
> 5. **`MimicAll`** (System 0 `Motion tracking & BFM`)
> 6. **`Kimodo`** (external NVIDIA `nv-tlabs/kimodo`, mapped onto Party OS's legacy `generate` slot in `roadmap/README.md`)

## Integration Principle for the Centroid Wiki

- Keep all Party OS upstream-repo and paper-derived pages tagged `evidence_tier: literature-claim` (distinguishing `upstream-fork` code from paper/article/spec-only works and `roadmap-only` placeholders) until locally reproduced and verified in simulation (`sim-validated`) or inspected in a local checkout (`code-inspected`).
- Keep third-party dataset catalogs (`47` in `Party_OS` vs `48` in Ark Nexus including `HiPHI` vs `12` in `hhtools`) strictly inside [Humanoid Motion & Manipulation Corpora](../datasets/humanoid-motion-and-manipulation-corpora.md), never presenting corpora as shipped controllers.
