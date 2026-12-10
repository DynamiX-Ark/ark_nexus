---
title: "System 2: Task Intelligence (Agentic Humanoid — Bypass & Spatial Foundations)"
type: concept
status: active
confidence: high
evidence_tier: literature-claim
created: 2026-12-10
updated: 2026-12-10
last_verified: 2026-12-10
verified_at: 2026-12-10
maturity: "roadmap-only"
supersedes: []
superseded_by: null
repo_refs: {}
sources:
  - "../sources/party-os-catalog-2026.md"
  - "../sources/party-os-vistream.md"
  - "../sources/party-os-roboparty-agent-infra.md"
  - "../sources/party-os-robohome-and-scene2sim.md"
  - "../sources/org-baseline-2026-12-07.md"
sources_read:
  - "docs/wiki/SCHEMA.md"
  - "roadmap/README.md"
  - "roadmap/assets/dynamix-ark-control-loop-en.svg"
  - "docs/wiki/raw/repos/2026-12-10-party-os-catalog.md"
  - "docs/wiki/datasets/humanoid-motion-and-manipulation-corpora.md"
  - "docs/wiki/projects/vistream.md"
  - "docs/wiki/projects/roboparty-agent-infra.md"
  - "docs/wiki/projects/humanoid-research-tracks.md"
  - "docs/wiki/projects/party-mimic.md"
  - "docs/wiki/projects/robohome-and-scene2sim.md"
  - "docs/wiki/projects/roboparty-hardware-platforms.md"
  - "docs/wiki/sources/paper-hitter-to-player.md"
sources_inaccessible:
  - "https://lab.roboparty.com/en/projects/partydojo (404)"
  - "https://lab.roboparty.com/en/projects/vistream (404)"
  - "https://roboparty.com/documents/party-os?doc=partydojo&lang=en (200 silent fallback to Introduction)"
  - "https://roboparty.com/documents/party-os?doc=vistream&lang=en (200 silent fallback to Introduction)"
related_adrs: []
relations:
  applies_to:
    - "../embodiments/lumo-29dof.md"
    - "../embodiments/unitree-g1-and-rp1.md"
  depends_on:
    - "../projects/humanoid-research-tracks.md"
    - "../concepts/system-0-physical-control.md"
    - "../concepts/system-1-reusable-skills.md"
  uses:
    - "../projects/vistream.md"
    - "../projects/roboparty-agent-infra.md"
    - "../datasets/humanoid-motion-and-manipulation-corpora.md"
  validates: []
  contradicts: []
---

# System 2: Task Intelligence (Agentic Humanoid — Bypass & Spatial Foundations)

**System 2** is the top deliberative layer in Party OS and DynamiX Ark ([overview map](party-os-map.md)), mapped directly to **Direction 4: Agentic Humanoid** ([roadmap/README.md](../../../roadmap/README.md)). It encompasses **Embodied Memory**, **Replanning** (multi-task decomposition, polling, EQA & task planning), and **Spatial Understanding** (scene semantics, navigation, and `Agent VLN`).

> [!WARNING] Maturity Mix (`roadmap-only` Vision + Limited `upstream-fork` Spatial/Operator Tooling)
> System 2 carries `maturity: roadmap-only` overall because autonomous **Agentic Humanoid** memory, task decomposition, `EQA`, `Agent VLN`, and `PartyDojo` remain **unshipped** in both RoboParty and DynamiX Ark (`roadmap/README.md`: *"longer-term directions, with no implementation commitments yet"*). The only shipped code touchpoints are:
> - [VIStream](../projects/vistream.md) (`CN-MingZheLiu/vistream`, `upstream-fork` `core/` source-only release): metric visual–inertial odometry/mapping (`~1.55` Hz on H20, **not real-time**; checkpoints/datasets excluded; linked in `RP1/README.md`, unlisted in `Party_OS`).
> - [RoboParty Agent & RSI Infrastructure](../projects/roboparty-agent-infra.md) (`roboparty_mcp`, `roboparty_skills`, `upstream-fork`): human-in-the-loop MCP/Skill operator scaffolding for `RP1` and `RPO` (`rp_server` v2, read-only default), **not** autonomous embodied intelligence.

---

## 1. Three Sub-Pillars & Artifact Inventory by Maturity

| Sub-Pillar | Module / Item | Wiki Link | Provenance & Maturity Tier | Status & Grounding |
| --- | --- | --- | --- | --- |
| **Embodied Memory** | Long-horizon episodic/semantic memory | [Research Tracks](../projects/humanoid-research-tracks.md) | **`roadmap-only`** | Conceptual block only; no repository or humanoid memory runtime |
| **Replanning** | `Multi-task Decomposition` (`Polling & RL + SFT`, `EQA & Task Planner`) | [Research Tracks](../projects/humanoid-research-tracks.md) | **`roadmap-only`** | Unshipped Party OS Direction 4 nodes |
| **Replanning** | `PartyDojo` | [Research Tracks](../projects/humanoid-research-tracks.md) | **`roadmap-only`** (**Ark Nexus-only name**) | Named in Ark Nexus [control-loop diagram](../../../roadmap/assets/dynamix-ark-control-loop-en.svg); **absent** from all 3 official Party OS sources (`/en/projects/partydojo` `404`) |
| **Spatial Understanding** | `VIStream` | [VIStream](../projects/vistream.md) | **`upstream-fork`** (`CN-MingZheLiu/vistream`, `core/` source-only, no checkpoints) | `literature-claim`; fuses `LingBot-Map` + `ORB-SLAM3` (`0.7274 m` ATE on EuRoC+TUM-VI); **unlisted** in `Party_OS` (`/en/projects/vistream` `404`), linked in `RP1/README.md` |
| **Spatial Understanding** | `Scene Semantics & Navigation` (`Agent VLN`) | [Research Tracks](../projects/humanoid-research-tracks.md) | **`roadmap-only`** | Unshipped Party OS node; note `Roboparty/roboparty_navigation` exists under [RoboParty Hardware Platforms](../projects/roboparty-hardware-platforms.md) for RPO/RP1 stack, separate from `Agent VLN` |
| **Hardware & Skill Plumbing** | `Loco / VLA Are Our Skills` (`roboparty_mcp`, `roboparty_skills`) | [RoboParty Agent Infra](../projects/roboparty-agent-infra.md) | `upstream-fork` (operator MCP/Skills) + `roadmap-only` (`Time sync · physical latency`, VLA skills) | Shipped `43` `SKILL.md` playbooks + stdio MCP (`docs_*`, `control_*`, `system1_laya_analyze`) for `RP1`/`RPO`, unlisted in `Party_OS` |
| **Datasets** *(reference)* | Agent corpora (`14`) | [Humanoid Corpora](../datasets/humanoid-motion-and-manipulation-corpora.md) | `third-party-dataset` (`5` planning, `2` EQA, `4` VLN, `3` 3D scene QA) | Exact `14 = 14` parity between `Party_OS` and Ark Nexus; **not** shipped planners |

---

## 2. How System 2 Currently Operates (`S2 -> S0` Direct Bypass)

Because [System 1: Reusable Skills](system-1-reusable-skills.md) is an active capability gap on humanoids, every observed System 2–to–execution pattern in Party OS bypasses System 1 and targets [System 0: Physical Control](system-0-physical-control.md) directly:

1. **VLM -> `sparse5` Whole-Body Tracker (`PartyMimic` / `MimicPortal`)**:
   - [PartyMimic](../projects/party-mimic.md) reports closed-loop simulation runs (`14/20` box pick-and-place episodes, `17/20` single-shot localization) where `Qwen3.6-27B` / `Qwen3.6-35B-A3B` VLM planners send 6-keypoint targets over `50 Hz` `sparse5` ZMQ directly into the System 0 BPTT tracker (matching [MimicPortal](../projects/mimic-portal.md)'s `DeploySparse5` ONNX interface).
2. **Coding Agent + Video Gen -> Retargeted `PartyMimic` (`RoboHome`)**:
   - In the [RoboHome](../projects/robohome-and-scene2sim.md) paper pipeline (`arXiv:2611.37700`; execution code not bundled), a coding agent writes goal predicates and programs, a video model synthesizes task footage, `GenHOI` + `GMR` extract whole-body trajectories, and a frozen System 0 `PartyMimic` policy executes them at `50 Hz` in MuJoCo.
3. **Agent MCP / Skills -> `rp_server` Control (`roboparty_mcp`, `roboparty_skills`)**:
   - Coding/operator agents call `roboparty_mcp` (`control_policy_start`, `control_stop`, `system1_laya_analyze`) governed by `roboparty_skills` safety playbooks to start/stop System 0 policies on `RP1` / `RPO` under human authorization.
4. **Spatial Metric Grounding (`VIStream`)**:
   - [VIStream](../projects/vistream.md) addresses drift and scale loss in streaming geometric foundation models (`LingBot-Map` + `ORB-SLAM3`), a prerequisite for future `Agent VLN` and `Scene Semantics` on humanoid perception heads (`D435i` + IMU), though its current `~1.55 Hz` H20 throughput requires optimization before real-time closed-loop control.

---

## 3. Cross-Source Discrepancies

- **Portal Omissions**: `VIStream`, `roboparty_mcp`, and `roboparty_skills` are completely absent from `Roboparty/Party_OS`, `roboparty.com/documents/party-os`, and `lab.roboparty.com` (where `/en/projects/vistream` returns `404`), even though `RP1/README.md` cites `VIStream` explicitly.
- **Ark Nexus-Only Name (`PartyDojo`)**: Appears in Ark Nexus's [control-loop diagram](../../../roadmap/assets/dynamix-ark-control-loop-en.svg) under System 2 `Replanning`, but is absent from all three official RoboParty Party OS sources and returns `404` at `lab.roboparty.com/en/projects/partydojo`.
- **Dataset Parity**: All `14` Agent datasets (`ALFRED`, `EgoPlan-Bench`, `RoboVQA`, `ShareRobot`, `EmbodiedBench`, `EQA`, `OpenEQA`, `R2R`, `RxR`, `VLN-CE`, `HM3D`, `ScanNet`, `ScanQA`, `SQA3D`) match 1-to-1 between `Party_OS` and [Humanoid Corpora](../datasets/humanoid-motion-and-manipulation-corpora.md), and remain external evaluation benchmarks rather than trained System 2 agents.
