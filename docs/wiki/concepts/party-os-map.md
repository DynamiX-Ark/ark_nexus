---
title: "Party OS Architectural Taxonomy & DynamiX Ark Roadmap Map"
type: concept
status: active
confidence: high
evidence_tier: literature-claim
created: 2026-12-10
updated: 2026-12-10
last_verified: 2026-12-10
verified_at: 2026-12-10
maturity: "upstream-fork"
supersedes: []
superseded_by: null
repo_refs: {}
sources:
  - "../sources/party-os-catalog-2026.md"
  - "../sources/org-baseline-2026-12-07.md"
  - "../sources/roboparty-motion-control-know-how-2026.md"
sources_read:
  - "docs/wiki/SCHEMA.md"
  - "GLOSSARY.md"
  - "roadmap/README.md"
  - "roadmap/assets/dynamix-ark-control-loop-en.svg"
  - "docs/wiki/overview.md"
  - "docs/wiki/raw/repos/2026-12-10-party-os-catalog.md"
  - "docs/wiki/sources/party-os-catalog-2026.md"
  - "docs/wiki/datasets/humanoid-motion-and-manipulation-corpora.md"
  - "docs/wiki/projects/ (all 19 project pages)"
  - "docs/wiki/sources/paper-hitter-to-player.md"
  - "docs/wiki/sources/paper-gmr.md"
  - "docs/wiki/sources/paper-twist.md"
  - "docs/wiki/sources/paper-rp1-white-paper.md"
  - "docs/wiki/sources/paper-kimodo.md"
  - "docs/wiki/sources/paper-motionbricks.md"
  - "docs/wiki/sources/paper-egohumanoid.md"
sources_inaccessible:
  - "https://roboparty.feishu.cn/wiki/GvUxwKVeNiGa7kku6vEcvqfKn87 (302 login gate on GET / 404 on HEAD; public mirror on roboparty.com)"
  - "https://lab.roboparty.com/en/projects/partydojo (404)"
  - "https://lab.roboparty.com/en/projects/vistream (404)"
  - "https://lab.roboparty.com/en/projects/gpc (404)"
  - "https://lab.roboparty.com/en/projects/smp (404)"
  - "https://lab.roboparty.com/en/projects/motionbricks (404)"
  - "https://lab.roboparty.com/en/projects/romomo (404)"
  - "https://lab.roboparty.com/en/projects/rp1 (404)"
  - "https://lab.roboparty.com/en/projects/kimodo (404)"
  - "../dobot-ws/rl_deploy (unattached at Ark Nexus baseline)"
related_adrs: []
relations:
  applies_to:
    - "../embodiments/lumo-29dof.md"
    - "../embodiments/unitree-g1-and-rp1.md"
  depends_on:
    - "../projects/menagerie-lite.md"
    - "../projects/motion-studio.md"
    - "../projects/mimic-portal.md"
    - "../projects/simulation-and-deployment.md"
    - "../projects/humanoid-research-tracks.md"
  uses:
    - "../concepts/humanoid-control-know-how.md"
    - "../datasets/humanoid-motion-and-manipulation-corpora.md"
    - "../comparisons/humanoid-control-architectures-and-paradigms.md"
  validates: []
  contradicts: []
---

# Party OS Architectural Taxonomy & DynamiX Ark Roadmap Map

This map synthesizes the complete **RoboParty Party OS** ecosystem alongside **DynamiX Ark's** local repositories and 5-direction roadmap ([roadmap/README.md](../../../roadmap/README.md)), organizing every module by **RoboParty's 3-system control division + cross-cutting Party Infra** and separating verified local checkouts, upstream code releases, paper/article-only claims, external datasets, and roadmap-only gaps.

For page-level control synthesis in Ark Nexus, pair this map with [Centroid Overview](../overview.md), [Wiki Schema](../SCHEMA.md), and the four dedicated system pages:

- [System 0: Physical Control](system-0-physical-control.md)
- [System 1: Reusable Skills](system-1-reusable-skills.md)
- [System 2: Task Intelligence](system-2-task-intelligence.md)
- [Party Infra: Shared Data, Real2Sim2Real, Deployment & Agent RSI](party-infra.md)

For the Stage 1.5 paper-verification synthesis and paper-vs-portal discrepancies, see [Session: Stage 1.5 Paper Verification (2026-12-10)](../sources/session-2026-12-10-stage-1-5-paper-verification.md).

> [!NOTE] Mixed Maturity Across This Map
> This overview spans all five maturity tiers defined in [Wiki Schema](../SCHEMA.md): Ark Nexus `shipped-repo` checkouts (`menagerie_lite`, `motion_studio`, `mimic_portal`), RoboParty `upstream-fork` / external code releases, `hardware-target` specifications, `third-party-dataset` catalogs ([Humanoid Motion & Manipulation Corpora](../datasets/humanoid-motion-and-manipulation-corpora.md)), and `roadmap-only` placeholders. Every table below keeps these tiers separated so unshipped concepts are never presented as integrated robot capability.

---

## 1. Control Hierarchy: `S2 -> S1 -> S0 -> Hardware` & the `S2 -> S0` Bypass

Per the DynamiX Ark architecture companion ([control loop diagram](../../../roadmap/assets/dynamix-ark-control-loop-en.svg)) and RoboParty's Party OS division:

1. **System 2 (Task Intelligence)** owns long-horizon embodied memory, multi-task decomposition, replanning, and spatial scene understanding / VLN.
2. **System 1 (Reusable Skills)** is intended to sit between System 2 and System 0, providing aligned skill representations, latent world models, reusable primitive composition, and generalist VLA/WAM visuomotor skills.
3. **System 0 (Physical Control)** owns high-rate whole-body stabilization, motion tracking, Behavior Foundation Models (`BFM`), terrain perception (`P-BFM`), contact/force interaction (`I-BFM`), and dexterous/adaptation extensions (`50 Hz` policy control over `200 Hz` physics or `500 Hz` RP1 serial-link execution).
4. **Hardware Foundation** grounds physical execution via actuators/joint modules (`ROMOMO`, Lumo `8513-22`/`5016-25`/`3907-36`), humanoid bodies (`Dobot Lumo`, `Unitree G1`, `RoboParty RP1`, `ROBOTO_ORIGIN`), dexterous hands (`Dex3-1`, `RP Hand DH116S`), firmware/SDKs, and canonical MuJoCo/URDF descriptions ([Menagerie Lite](../projects/menagerie-lite.md)).
5. **Cross-cutting Party Infra** supports all four layers through `Real2Sim2Real` (`Scene2Sim`, `RoboRAS`, `RoboHome`), `Data & Deployment` (`Motion Studio`, `hhtools`, `GMR`, `GVHMR`, `RL Deploy`, `Motion Control Know-How`), and `Agent RSI System` (`Plan -> Execute -> Verify`).

### Why System 1 Is Currently a Capability Gap (`S2 -> S0` Direct Bypass)

**System 1 is currently a capability gap on humanoid embodiments.** While `INTACT-JEPA` and `SADL` ship PyTorch world-model and anti-collapse code, both are evaluated exclusively on 2D/tabletop visual control (`PushT`, `Cube`, `Reacher`, `TwoRoom`) and a fixed-base AgileX Piper bell-pressing task (`ClickBell`)—with **zero humanoid experiments** (`Lumo`, `G1`, `RP1`, `RPO`). Meanwhile, `RP_VLA / SNAP-RL` is article-only without public code, and `GPC`, `SMP`, and general humanoid `VLA / WAM` remain unshipped.

Consequently, current end-to-end humanoid demonstrations rely on a **`S2 -> S0` direct bypass**: high-level planners, VLMs, or coding agents directly invoke System 0 motion trackers or `rp_server` primitives (for example, `PartyMimic` executing `Qwen3.6` VLM plans via `50 Hz` `sparse5` ZMQ, `RoboHome` translating agent/video plans via `GenHOI` + `GMR` into frozen `PartyMimic`, or `roboparty_mcp` + `roboparty_skills` driving `RP1`/`RPO` policies).

```mermaid
flowchart TD
    S2["System 2: Task Intelligence (Agentic Humanoid - Memory, Replanning, Spatial VLN)"]
    S1["System 1: Reusable Skills (CAPABILITY GAP - Whole-Body Manipulation Infra)"]
    S0["System 0: Physical Control (Motion Control + Interaction and Perception Infra)"]
    HW["Hardware Foundation (Joint Modules, Lumo / G1 / RP1 / RPO, Menagerie Lite, SDK)"]
    INFRA["Party Infra: Shared Cross-Cutting Layer (Real2Sim2Real, Data and Deploy, Know-How, Agent RSI)"]

    S2 -->|"Target: S1 skills"| S1
    S1 -->|"Target: S0 commands"| S0
    S2 -.->|"Current bypass: S2 -> S0 direct call"| S0
    S0 -->|"50-500 Hz motor targets"| HW
    HW -->|"Execution and state feedback"| S0
    S0 -.->|"State and tracking feedback"| S2
    INFRA --- S2
    INFRA --- S1
    INFRA --- S0
    INFRA --- HW
```

---

## 2. Three-System Division Mapped Onto DynamiX Ark's 5-Direction Roadmap

| Party OS Control Division                         | DynamiX Ark 5-Direction Roadmap                                     | Primary Scope & Interfaces                                                                                                                                                                           | Wiki System Page                                                                                                             | Dominant Maturity Mix                                                                                                                         |
| ------------------------------------------------- | ------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------- |
| **Hardware Foundation**                           | Baseline beneath all 5 directions                                   | Canonical MJCF/URDF descriptions, actuators/joint modules, dexterous hands, OS/BSP, CAN-FD/ROS 2 SDKs                                                                                                | [Menagerie Lite](../projects/menagerie-lite.md), [RoboParty Hardware Platforms](../projects/roboparty-hardware-platforms.md) | `shipped-repo` (Ark `menagerie_lite`) + `upstream-fork` (`RP1`, `roboto_origin`, `rp_dexhand`) + spec-only (`ROMOMO`)                         |
| **System 0** *(Physical Control)*                 | **1. Motion Control Infra** + **2. Interaction & Perception Infra** | Whole-body tracking (`BPTT`, `PPO/ROA`), unsupervised BFMs (`FB`, `TeCH`), action diffusion, terrain perception (`P-BFM`), object interaction (`I-BFM`)                                              | [System 0: Physical Control](system-0-physical-control.md)                                                        | `sim-validated` (Ark `MimicPortal`) + `upstream-fork` (Party OS code) + paper-only + `roadmap-only`                                           |
| **System 1** *(Reusable Skills — capability gap)* | **3. Whole-Body Manipulation Infra**                                | Representation & alignment (`INTACT-JEPA`, `SADL`), primitives & composition (`GPC`, `SMP`), humanoid `VLA / WAM` (`RP_VLA / SNAP-RL` article-only)                                                  | [System 1: Reusable Skills](system-1-reusable-skills.md)                                                          | `roadmap-only` on humanoids (`upstream-fork` code only on 2D/fixed-arm `INTACT`/`SADL`)                                                       |
| **System 2** *(Task Intelligence)*                | **4. Agentic Humanoid**                                             | Embodied memory, replanning (`PartyDojo`, `EQA`), spatial understanding (`VIStream`, `Agent VLN`), MCP/Skill hardware scaffolding (`roboparty_mcp`, `roboparty_skills`)                              | [System 2: Task Intelligence](system-2-task-intelligence.md)                                                      | `roadmap-only` vision + `upstream-fork` (`VIStream` non-real-time VIO, `roboparty_mcp`/`skills`)                                              |
| **Party Infra** *(Shared Infrastructure)*         | Cross-cuts **1–4** + **5. Agent RSI System**                        | `Real2Sim2Real` (`Scene2Sim`, `RoboRAS`, `RoboHome`), data/retargeting (`Motion Studio`, `hhtools`, `GMR`, `GVHMR`), deployment (`RL Deploy`, `roboparty_deploy`), Know-How, `Agent RSI` (`LabWeft`) | [Party Infra](party-infra.md)                                                                                     | `shipped-repo` (Ark `Motion Studio`, `Menagerie Lite`, `RL Deploy` boundary) + `upstream-fork` + `roadmap-only` (`Ego Humanoid`, `Agent RSI`); external `Kimodo` & `MotionBricks` |

---

## 3. Complete 19-Project Cross-Reference Index

All 19 compiled project pages in `docs/wiki/projects/` are classified below with strict separation of ownership and maturity (for raw repo metrics across all `86` public `Roboparty/*` repos, see [Party OS Catalog Source Card](../sources/party-os-catalog-2026.md) and [2026-12-10-party-os-catalog.md](../raw/repos/2026-12-10-party-os-catalog.md)).

### 3A. Ark Nexus Core Pipeline & Research Hub (5 Pages)

| Project Page                                                                            | System Division                        | Roadmap Direction                             | Ownership & Maturity                                                                                  | Role & Embodiment Scope                                                                                                              |
| --------------------------------------------------------------------------------------- | -------------------------------------- | --------------------------------------------- | ----------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------ |
| [Menagerie Lite](../projects/menagerie-lite.md)                                         | Hardware Foundation + Party Infra      | Baseline / Motion Control Infra               | Ark Nexus local checkout (`menagerie_lite@1ff2506`, `shipped-repo`, `code-inspected`)                 | Canonical MuJoCo `3.11.0` MJCF/URDF catalog (`lumo`, `unitree_g1`, `realsense_d435i`) and `lumo_mjlab.xml` derivation                |
| [Motion Studio](../projects/motion-studio.md)                                           | Party Infra                            | Motion Control Infra (Retargeting)            | Ark Nexus local checkout (`motion_studio@83fbe0f`, `shipped-repo`, `code-inspected`)                  | Stage 1 adapter-first retargeting workbench pinning `UMR`, `hhtools`, `ProtoMotions`, `pyroki`, `hiphi2smplx`                        |
| [MimicPortal](../projects/mimic-portal.md)                                              | System 0                               | Motion Control Infra (BFM / BPTT)             | Ark Nexus local checkout (`mimic_portal@5dfda1d`, `shipped-repo`, `sim-validated`)                    | Stage 2 whole-body tracker (`DobotMimic` / `Stable DobotMimic`, `137` Lumo models, `126` ablations) synced from `PartyMimic@0897936` |
| [Simulation and Deployment (RL Deploy)](../projects/simulation-and-deployment.md)       | Party Infra + System 0 Boundary        | Motion Control Infra (**Immediate Priority**) | Ark Nexus governance + unattached `../dobot-ws/rl_deploy` (`shipped-repo` boundary, `code-inspected`) | Stage 3 ONNX loading, sim-to-sim parity, end-to-end sim checks, and hardware validation gate                                         |
| [Broader DynamiX Ark Humanoid Research Tracks](../projects/humanoid-research-tracks.md) | Cross-System (S0, S1, S2, Party Infra) | Directions 1–4                                | Ark Nexus roadmap hub (`ark_nexus@a607131`, `roadmap-only` / `literature-claim`)                      | Coordinates Ark Nexus references across Motion Gen, Primitives, Perception/Interaction, World Models, and Task Intelligence          |

### 3B. Party OS System 0, System 1, System 2 & Party Infra Projects (14 Pages)

| Project Page | System Division | Roadmap Direction | Ownership & Code Status | Portal Visibility & Notes |
| --- | --- | --- | --- | --- |
| [PartyMimic](../projects/party-mimic.md) | System 0 | Motion Control Infra (`Supervised learning`) | First-party `Roboparty/PartyMimic` (`fork=False`, MIT, code + checkpoints) | `Party_OS` (`NEW`) & `lab.roboparty.com`; **missing** on `roboparty.com` |
| [MimicLite](../projects/mimic-lite.md) | System 0 | Motion Control Infra (`Supervised learning`) | `Roboparty/MimicLite` (`fork=False`) landing meta-repo wrapping 4 external `EGalahad`/`Agent-3154` repos | Live on all 3 official surfaces; PPO / PPO-ROA baseline (`G1`, `RP1`, `H2`, `A3`) |
| [UFO & TeCH](../projects/ufo-bfm.md) | System 0 | Motion Control Infra (`Unsupervised learning`) | First-party `Roboparty/UFO` (`fork=False`, CC BY-NC 4.0, code + HF G1 policy); `TeCH` inside `UFO` | Live on all 3 surfaces; `roboparty.com` lists `TeCH` separately (`/articles/tech`) |
| [PredActor](../projects/predactor.md) | System 0 | Motion Control Infra (`Action diffusion`) | `Roboparty/PredActor` (`fork=True`, `0/0` mirror of `MasterYip/PredActor`, MIT, code + HF; DAgger unshipped) | Live on all 3 surfaces; G1 `50 Hz` Jetson Orin NX (not tested on RP1) |
| [I-BFM](../projects/i-bfm.md) | System 0 | Interaction & Perception Infra (`Interaction BFM`) | First-party `Roboparty/I-BFM-Code` (`fork=False`, CC BY-NC 4.0, code + G1 Carry deploy; Push/Kick/RP1 deploy unshipped) | Live on all 3 surfaces; built on `LeCAR-Lab/BFM-Zero` |
| [P-BFM](../projects/p-bfm.md) | System 0 | Interaction & Perception Infra (`Perceptive BFM`) | First-party `Roboparty/P-BFM` (`fork=False`, CC BY-NC 4.0, code; no local CLI weights or real-robot controller) | Live on all 3 surfaces; depth-conditioned FB on G1 & RP1 (`24` DoF) |
| [INTACT (INTACT-JEPA)](../projects/intact-jepa.md) | System 1 | Whole-Body Manipulation Infra (`JEPA world model`) | `Roboparty/INTACT-JEPA` (`fork=True` frozen `v1` preview) vs active `zju3dv/INTACT-JEPA` (MIT, code + HF) | Live on all 3 surfaces (`v1` vs `v2` drift); **zero humanoid embodiments** |
| [SADL](../projects/sadl.md) | System 1 | Whole-Body Manipulation Infra (`Representation learning`) | `Roboparty/SADL` (`fork=True`, `behind=1` of `zju3dv/SADL`, MIT, world-model code + HF; SSL code unshipped) | `Party_OS` & `lab.roboparty.com`; **missing** on `roboparty.com`; **zero humanoid embodiments** |
| [hhtools, GMR & GVHMR](../projects/hhtools-and-retargeting.md) | Party Infra | Motion Control Infra (`Retargeting` / capture) | `Roboparty/human-humanoid-tools` (`fork=False`, Apache-2.0), `Roboparty/GMR` (copy of `YanjieZe/GMR`, `arXiv:2510.02252` + `TWIST` `arXiv:2505.02833`), external `zju3dv/GVHMR` | `hhtools` live on all 3 surfaces; `GMR` unlisted; `GVHMR` listed in dataset table |
| [RoboHome & Scene2Sim](../projects/robohome-and-scene2sim.md) | Party Infra | Motion Control Infra (`Data gen`) + `Real2Sim2Real` | First-party `Roboparty/RoboHome` (scene-gen code only; assets/HF/traj-exec unshipped) & `Roboparty/Scene2Sim` (code + HF Space) | `RoboHome` on `Party_OS` & `lab.roboparty.com` (missing on `roboparty.com`); `Scene2Sim` **unlisted** |
| [RoboRAS](../projects/roboras.md) | Party Infra | `Real2Sim2Real` (Calibration & SAEP DR) | First-party `Roboparty/RoboRAS` (`fork=False`, Noncommercial, solver code; captures/RP1 artifacts external) | **Unlisted** on all 3 official Party OS portals (`/en/projects/roboras` `404`) |
| [RoboParty Hardware Platforms](../projects/roboparty-hardware-platforms.md) | Hardware Foundation + Party Infra / S0 | Baseline + Motion Control Infra (`Deployment`) | First-party `RP1` (`58`-pp. `RP1.3 White Paper`), `roboto_origin`, `rp_dexhand`, `robolab`, `roboparty_train`/`deploy`; `Roboparty/legged_lab` copy; `ROMOMO` specs-only | `RP1`/`ROMOMO`/`rp_dexhand` unlisted in `Party_OS`; `roboto_origin` listed only on `roboparty.com`; only `24`-DoF RP1 wired end-to-end |
| [RoboParty Agent & RSI Infrastructure](../projects/roboparty-agent-infra.md) | System 2 + Party Infra | Agentic Humanoid + Agent RSI System | First-party `LabWeft` (MIT), `roboparty_mcp` (GPL-3.0), `roboparty_skills` (GPL-3.0) | **Unlisted** on all 3 official Party OS portals; human-in-the-loop tools, not autonomous RSI |
| [VIStream](../projects/vistream.md) | System 2 + System 0 | Agentic Humanoid (`Spatial VLN`) + Perception | External `CN-MingZheLiu/vistream` (`core/` source-only release; checkpoints/datasets/CUDA bins excluded) | Linked in `RP1/README.md`; **unlisted** in `Party_OS` (`/en/projects/vistream` `404`). Also tracks `From Hitter to Player` & `RP_VLA` |

---

## 4. Paper/Article-Only Works, Third-Party Datasets & Roadmap-Only Gaps

### 4A. Paper, Article & Spec-Only Artifacts (No Released Controller Code)

- **From Hitter to Player** (`arXiv:2610.14067v1`, [paper card](../sources/paper-hitter-to-player.md)): Three-stage table-tennis hierarchy (`50 Hz` `[512, 256, 128]` ELU motor + `[256, 256, 128]` `9`-region strategic PPO; `99.2%` legal / `94.3%` `<=30 cm` sim; `88.9%/81.9%/73.1%` cross-play) on **Unitree G1**, summarized in [VIStream](../projects/vistream.md); **paper-only** (`"Code Soon"`). Note `RP1/README.md` cites it as `*ICRA*` under RP1 papers, whereas `arXiv:2610.14067v1` states no venue, uses G1 (not RP1), and reports `3` 11-point wins (`11–4, 11–6, 11–9`) vs. `4` (`11:4–11:7`) on the website. Maps to System 0 `HOI (High-dynamic: ball sports)`.
- **RP_VLA / SNAP-RL** (`roboparty.com/articles/icra-2026-vla`): ICRA 2026 AgiBot World Challenge bimanual VLA (`2nd` overall, `1st` on shelf restocking & package sorting), summarized in [VIStream](../projects/vistream.md); **article-only** (no public code or weights). Maps to System 1 `VLA / WAM`.
- **Motion Control Know-How** (`roboparty.com/documents/party-os?doc=motion-control-know-how`): 6-chapter, 70-section engineering handbook; **docs-only** (see [RoboParty Motion Control Know-How Card](../sources/roboparty-motion-control-know-how-2026.md) and [Humanoid Control Know-How](../concepts/humanoid-control-know-how.md)). Maps to Party Infra `Know-How`.
- **TeCH Standalone Preview** (`roboparty.com/articles/tech`, `TECH.pdf`): Standalone report/article on `roboparty.com`; actual implementation lives inside [UFO & TeCH](../projects/ufo-bfm.md) (`--agent tech`).
- **ROMOMO** (`Roboparty/ROMOMO`): Actuator specs, STEP CAD, CAN-FD manual, and Pre-DV test reports only; firmware and source code are excluded ([RoboParty Hardware Platforms](../projects/roboparty-hardware-platforms.md)).

### 4B. Third-Party Datasets (`47` Party OS vs. `48` Ark Nexus vs. `12` `hhtools`)

All external motion, manipulation, and agent corpora are cataloged in [Datasets: Humanoid Motion, Manipulation & Agent Corpora](../datasets/humanoid-motion-and-manipulation-corpora.md) (`third-party-dataset`; **never** shipped controllers):

- **Exact `47` vs. `48` Parity**: `Roboparty/Party_OS` lists **47** external entries (`14` Motion Control + `19` Manipulation + `14` Agent), matching `47` of Ark Nexus's **48** entries ([roadmap/README.md](../../../roadmap/README.md)). The single difference (`+1`) is **`HiPHI`** (Noitom optical Mocap consumed by [MimicPortal](../projects/mimic-portal.md) `HIPHI55`/`HIPHI51`), which is present in Ark Nexus and absent from `Party_OS` and `hhtools`.
- **`hhtools` `12`-Entry Subset**: `hhtools/docs/datasets.md` lists **`12`** motion datasets, omitting `Parkour Mocap`, `any4hdmi collection`, and `HiPHI`.
- **Tool-in-Dataset Table Anomaly**: Both `Party_OS` and Ark Nexus list **`GVHMR`** (`zju3dv/GVHMR`, a monocular video reconstruction tool) inside the Motion Control dataset table.
- **Usage Column Divergence**: `Party_OS` marks `LAFAN1`, `BONES-SEED`, `100STYLE`, `MotionDecode` (held-out eval), and `any4hdmi` as used in Party OS; Ark Nexus `roadmap/README.md` marks `MimicPortal` on `LAFAN1`, `BONES-SEED`, and `100STYLE` only, whereas `MimicPortal` actually ingests `BONES-SEED`, `MotionDecode`, `HIPHI55`, `HIPHI51`, and `LAFAN1`.
- **Separate Project-Hosted Hugging Face Releases**: `xuewang/UFO-MotionData`, `HanSj77/I-BFM-166560M-replay-buffer`, `MasterYip/PredActor_Artifacts`, `DavidSunok/SADL`, `INTACT-JEPA/INTACT`, plus `RoboHome` (`Coming soon`).

### 4C. Roadmap-Only / Unshipped Items & The 6 Ark Nexus-Only Names

- **Official Party OS Bucket C (`roadmap-only`)**:
  - *Motion Control Infra / Party Infra*: `Ego Humanoid` (unlinked `roadmap-only` placeholder in Party OS, distinct from external OpenDriveLab [EgoHumanoid & V2](../sources/paper-egohumanoid.md) `arXiv:2602.10106` / `arXiv:2609.37181`), legacy `generate` node, `sim2real & real2sim` umbrella box.
  - *Interaction & Perception Infra*: `Perceptive Loco`, `Perceptive Parkour · HSI`, `Object Interaction · HOI (High-dynamic: ball sports)`.
  - *Whole-Body Manipulation Infra*: `VLA / WAM`, `Real2Sim2Real` banner, `Onboard Inference Infra`.
  - *Agentic Humanoid*: `Multi-task Decomposition`, `EQA & Task Planner`, `Agent VLN`, `Time sync · physical latency`, `Loco / VLA Are Our Skills`.
  - *Agent RSI System*: `Agents Across the Company` (`Agent Tech · Engineering · Ops · Company`) and `Plan -> Execute -> Verify` (`Values · Authorization · Oversight`).
- **6 Ark Nexus-Named Modules Absent From All 3 Official Party OS Sources**:
  - `PartyDojo` (System 2 `Replanning`), `MotionBricks` (Party Infra / Motion Gen; external NVIDIA *ACM TOG* / SIGGRAPH 2026 [paper card](../sources/paper-motionbricks.md), `arXiv:2604.24833`, `NVlabs/motionbricks`), `GPC` (System 1 `Primitives & composition`), `SMP` (System 1 `Primitives & composition`), `MimicAll` (System 0 `Motion tracking & BFM`), and `Kimodo` (external NVIDIA `nv-tlabs/kimodo`, `arXiv:2603.15546`, [paper card](../sources/paper-kimodo.md), mapped to `generate` in [roadmap/README.md](../../../roadmap/README.md)). None appear in `Roboparty/Party_OS`, `roboparty.com/documents/party-os`, or `lab.roboparty.com` (their `/en/projects/*` probes return `404`).

---

## 5. Cross-Source Discrepancies Across the 5 Inspected Surfaces

> [!WARNING] Cross-Source Drift Across `Party_OS`, `roboparty.com`, `lab.roboparty.com`, `Roboparty/*` Org, and `ark_nexus`
> 1. **`roboparty.com/documents/party-os` Stale Snapshot (`2026-10-20`)**: Omits `PartyMimic` (`2026-11-07`), `SADL` (`2026-11-16`), and `RoboHome` (`2026-11-27`) while retaining `generate`; lists `TeCH` and `Sim2Real (ROBOTO_ORIGIN)` as separate rows; silently returns `200` (`Party OS Introduction`) on unknown `?doc=` slugs.
> 2. **Know-How Link Divergence**: `Party_OS/README.md` points Know-How to a login-gated Feishu URL (`302 -> accounts.feishu.cn`), while `roboparty.com` hosts the full public `Motion Control Know-How` (`zh`/`en`), and `lab.roboparty.com` omits Know-How entirely.
> 3. **75 Unlisted `Roboparty/*` Public Repos + `RP1/README.md` Links**: `Scene2Sim`, `RoboRAS`, `LabWeft`, `roboparty_mcp`, `roboparty_skills`, `GMR`, `robolab` (`master` branch), `legged_lab`, `Robo_OS`, `RP1`, `roboto_origin`, `ROMOMO`, `rp_dexhand`, plus external `VIStream` and paper-only `From Hitter to Player` exist publicly without links in `Party_OS` or `lab.roboparty.com`.
> 4. **Repo Fork & Code Drift**: `PredActor` (`0/0` mirror of `MasterYip/PredActor`), `INTACT-JEPA` (frozen `v1` preview with no common ancestor to `zju3dv/INTACT-JEPA` `v2`), and `SADL` (`behind=1` of `zju3dv/SADL`) are academic forks; `MimicLite` (`fork=False`) is a meta-repo over external repos; `GMR` and `legged_lab` (`fork=False`) derive from external repos; `I-BFM` and `PredActor` added deployment code after the `roboparty.com` snapshot; `Scene2Sim` `LICENSE` is MIT while its README badge states Apache-2.0.
> 5. **Ark Nexus Naming & Dataset Drift**: Ark Nexus names 6 modules absent from official Party OS sources (`PartyDojo`, `MotionBricks`, `GPC`, `SMP`, `MimicAll`, `Kimodo`) and catalogs `48` datasets (`+ HiPHI`) vs `47` in `Party_OS` and `12` in `hhtools`.
