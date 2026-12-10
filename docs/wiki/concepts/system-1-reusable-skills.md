---
title: "System 1: Reusable Skills (Whole-Body Manipulation Infra — Capability Gap)"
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
  - "../sources/party-os-intact-jepa.md"
  - "../sources/party-os-sadl.md"
  - "../sources/party-os-vistream.md"
  - "../sources/org-baseline-2026-12-07.md"
sources_read:
  - "docs/wiki/SCHEMA.md"
  - "roadmap/README.md"
  - "roadmap/assets/dynamix-ark-control-loop-en.svg"
  - "docs/wiki/raw/repos/2026-12-10-party-os-catalog.md"
  - "docs/wiki/projects/intact-jepa.md"
  - "docs/wiki/projects/sadl.md"
  - "docs/wiki/projects/humanoid-research-tracks.md"
  - "docs/wiki/projects/vistream.md"
  - "docs/wiki/projects/ufo-bfm.md"
  - "docs/wiki/projects/party-mimic.md"
  - "docs/wiki/sources/paper-rp1-white-paper.md"
sources_inaccessible:
  - "https://api.github.com/repos/Roboparty/INTACT-JEPA/compare/zju3dv:main...Roboparty:main (HTTP 404: no common ancestor)"
  - "https://lab.roboparty.com/en/projects/gpc (404)"
  - "https://lab.roboparty.com/en/projects/smp (404)"
  - "https://roboparty.com/documents/party-os?doc=sadl&lang=en (200 silent fallback to Introduction)"
  - "https://roboparty.com/documents/party-os?doc=gpc&lang=en (200 silent fallback to Introduction)"
  - "https://roboparty.com/documents/party-os?doc=smp&lang=en (200 silent fallback to Introduction)"
  - "Public code/weights for RP_VLA / SNAP-RL (article-only on roboparty.com/articles/icra-2026-vla)"
related_adrs: []
relations:
  applies_to:
    - "../embodiments/lumo-29dof.md"
    - "../embodiments/unitree-g1-and-rp1.md"
  depends_on:
    - "../projects/humanoid-research-tracks.md"
    - "../projects/intact-jepa.md"
    - "../projects/sadl.md"
  uses:
    - "../concepts/world-models-bptt-and-bfm.md"
    - "../datasets/humanoid-motion-and-manipulation-corpora.md"
    - "../comparisons/humanoid-control-architectures-and-paradigms.md"
  validates: []
  contradicts: []
---

# System 1: Reusable Skills (Whole-Body Manipulation Infra — Capability Gap)

**System 1** is the middle layer in Party OS and DynamiX Ark ([overview map](party-os-map.md)), mapped directly to **Direction 3: Whole-Body Manipulation Infra** ([roadmap/README.md](../../../roadmap/README.md)). Its target role is to bridge low-level [System 0: Physical Control](system-0-physical-control.md) and high-level [System 2: Task Intelligence](system-2-task-intelligence.md) with unified skill representations, goal-conditioned world models, composable motor primitives, and whole-body Vision-Language-Action / World-Action Models (`VLA / WAM`).

> [!WARNING] Capability Gap & Mixed Maturity (`roadmap-only` on Humanoids vs. `upstream-fork` World-Model Code)
> System 1 carries `maturity: roadmap-only` at the humanoid system level because **no integrated humanoid System 1 skill layer exists today**:
> - **Code shipped on non-humanoid benchmarks (`upstream-fork`)**: [INTACT (INTACT-JEPA)](../projects/intact-jepa.md) and [SADL](../projects/sadl.md) ship PyTorch training/evaluation code in external `zju3dv/*` upstreams, but both report **zero humanoid evaluations** (evaluated only on 2D `PushT`/`Cube`/`Reacher`/`TwoRoom` and fixed-base dual-arm AgileX Piper `ClickBell`).
> - **Article-only (`no public code`)**: `RP_VLA / SNAP-RL` (`roboparty.com/articles/icra-2026-vla`) has no released repository or checkpoints.
> - **Unshipped / Missing (`roadmap-only`)**: `VLA / WAM` humanoid controllers, `GPC`, and `SMP` have no public code in any official Party OS source.
> - **Resulting Architecture**: Production and lab demos currently use an **`S2 -> S0` direct bypass** (e.g., [PartyMimic](../projects/party-mimic.md) `sparse5` driven directly by a VLM).

---

## 1. Two Sub-Pillars & Current Artifact Inventory

| Sub-Pillar | Module / Item | Wiki Link | Provenance & Maturity Tier | Humanoid Readiness & Evidence |
| --- | --- | --- | --- | --- |
| **Representation & Alignment** | `INTACT` (`INTACT-JEPA`) | [INTACT (INTACT-JEPA)](../projects/intact-jepa.md) | `Roboparty/INTACT-JEPA` (`fork=True` frozen `v1` preview) vs active **`zju3dv/INTACT-JEPA`** (`upstream-fork` code + HF, MIT) | `literature-claim`; `95.61%` Direct SR (`3.9–4.8 ms`) on 4 LeWM tasks + `24/40` on fixed-arm Piper `ClickBell`; **zero humanoid embodiment runs** |
| **Representation & Alignment** | `SADL` (`Supply And Demand Loss`) | [SADL](../projects/sadl.md) | `Roboparty/SADL` (`fork=True`, `behind=1`) vs active **`zju3dv/SADL`** (`upstream-fork` code + HF, MIT; SSL code unshipped) | `literature-claim`; cuts 10-seed collapse `50% -> 0%` on LeWM/INTACT; **zero humanoid embodiment runs** |
| **VLA / World-Action Models** | `RP_VLA / SNAP-RL` | [VIStream](../projects/vistream.md) *(cross-ref)* | **Article-only** (`roboparty.com/articles/icra-2026-vla`; no public repo or weights) | `literature-claim`; `2nd` overall (`1st` on shelf restocking & sorting) in ICRA 2026 AgiBot World Challenge (`526` teams); bimanual manipulation |
| **VLA / World-Action Models** | `VLA / WAM` | [Research Tracks](../projects/humanoid-research-tracks.md) | **`roadmap-only`** (Party OS `Whole-Body Manipulation Infra` placeholder) | Unshipped; note `roboparty_mcp` embeds an advisory ~`1.7 GB` `Laya` ONNX module (`system1_laya_analyze`), separate from humanoid whole-body `VLA/WAM` |
| **Primitives & Composition** | `GPC`, `SMP` | [Research Tracks](../projects/humanoid-research-tracks.md) | **`roadmap-only`** (**Ark Nexus-only names**, absent from all 3 official Party OS sources) | `lab.roboparty.com/en/projects/{gpc,smp}` return `404`; no code in `Roboparty/*` or Ark Nexus |
| **Datasets** *(reference)* | Manipulation corpora (`19`) | [Humanoid Corpora](../datasets/humanoid-motion-and-manipulation-corpora.md) | `third-party-dataset` (`6` cross-embodiment, `3` humanoid, `7` egocentric hand–object, `3` sim benchmarks) | Exact `19 = 19` parity between `Party_OS` and Ark Nexus; **not** shipped controllers |

---

## 2. How System 1 Connects Upward (`S2`) and Downward (`S0`)

1. **Intent-to-Action & Anti-Collapse Representation (`INTACT-JEPA`, `SADL`)**:
   - `INTACT-JEPA` replaces expensive online `CEM` search (`300x30`, `~1.5 s`) with an isomorphic four-slot conditional action operator (`3.9–4.8 ms` Direct inference) aligning local transitions $z_{s+1}-z_s$ with terminal goal intents $\operatorname{sg}(z_g)-z_s$ through a shared expert action law.
   - `SADL` eliminates the BatchNorm projector null-space blind spot where encoders collapse (`~10^-10` gradient) while projector outputs satisfy demand regularizers. Both represent candidate representation-learning foundations for future System 1 humanoid skill spaces, and `I-BFM` already cites `INTACT` as inspiration for its spherical tangent-plane `LOGO` operator in System 0 ([I-BFM](../projects/i-bfm.md)).
2. **System 0 Precursors vs. True System 1 Skills**:
   - Unsupervised BFMs in System 0 ([UFO & TeCH](../projects/ufo-bfm.md), [I-BFM](../projects/i-bfm.md)) expose latent `z` interfaces (`tracking`, `goal`, `reward`) and phase-chaining (`push-carry-place` in `I-BFM`), while [PartyMimic](../projects/party-mimic.md) and [MimicPortal](../projects/mimic-portal.md) expose `sparse5` 6-keypoint interfaces. However, these remain whole-body tracking/interaction controllers rather than reusable compositional skill libraries or visuomotor `VLA / WAM` policies.
3. **Cross-Source Discrepancies in System 1**:
   - `Roboparty/INTACT-JEPA` (`4da43ff`) and `lab.roboparty.com/en/projects/intact` still report `v1` preview metrics and `Code Coming Soon`, whereas `zju3dv/INTACT-JEPA` (`f090746`), `roboparty.com?doc=intact`, and `arXiv:2607.26056v2` ship full code with the causal previous-action fix (`v1` vs `v2` diverged with no common Git ancestor).
   - `SADL` is listed on `Party_OS` and `lab.roboparty.com` (`System1`), **omitted** on `roboparty.com/documents/party-os`, and `Roboparty/SADL` trails `zju3dv/SADL` by `1` commit.
   - `roboparty_mcp`'s `system1_laya_analyze` tool ([RoboParty Agent Infra](../projects/roboparty-agent-infra.md)) uses the `system1` name for an advisory decision-analysis ONNX model (~`1.7 GB` external download), which is not listed in `Party_OS` or `lab.roboparty.com` under `System1`.
