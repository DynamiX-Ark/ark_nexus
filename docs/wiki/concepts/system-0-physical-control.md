---
title: "System 0: Physical Control (Motion Control, Perception & Interaction Infra)"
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
  - "../sources/party-os-party-mimic.md"
  - "../sources/party-os-mimic-lite.md"
  - "../sources/party-os-ufo-bfm.md"
  - "../sources/party-os-predactor.md"
  - "../sources/party-os-i-bfm.md"
  - "../sources/party-os-p-bfm.md"
  - "../sources/party-os-roboparty-hardware-platforms.md"
  - "../sources/party-os-vistream.md"
sources_read:
  - "docs/wiki/SCHEMA.md"
  - "docs/wiki/overview.md"
  - "roadmap/assets/dynamix-ark-control-loop-en.svg"
  - "docs/wiki/raw/repos/2026-12-10-party-os-catalog.md"
  - "docs/wiki/projects/mimic-portal.md"
  - "docs/wiki/projects/simulation-and-deployment.md"
  - "docs/wiki/projects/humanoid-research-tracks.md"
  - "docs/wiki/projects/party-mimic.md"
  - "docs/wiki/projects/mimic-lite.md"
  - "docs/wiki/projects/ufo-bfm.md"
  - "docs/wiki/projects/predactor.md"
  - "docs/wiki/projects/i-bfm.md"
  - "docs/wiki/projects/p-bfm.md"
  - "docs/wiki/projects/roboparty-hardware-platforms.md"
  - "docs/wiki/projects/vistream.md"
  - "docs/wiki/sources/paper-hitter-to-player.md"
  - "docs/wiki/sources/paper-rp1-white-paper.md"
sources_inaccessible:
  - "https://lab.roboparty.com/en/projects/rp1 (404)"
  - "https://lab.roboparty.com/en/projects/vistream (404)"
  - "https://roboparty.com/documents/party-os?doc=partymimic&lang=en (200 silent fallback to Introduction)"
  - "../dobot-ws/rl_deploy (unattached at Ark Nexus baseline)"
related_adrs: []
relations:
  applies_to:
    - "../embodiments/lumo-29dof.md"
    - "../embodiments/unitree-g1-and-rp1.md"
  depends_on:
    - "../projects/mimic-portal.md"
    - "../projects/menagerie-lite.md"
    - "../concepts/world-models-bptt-and-bfm.md"
  uses:
    - "../concepts/rl-locomotion-and-imitation.md"
    - "../concepts/sim2real-and-deployment-engineering.md"
    - "../datasets/humanoid-motion-and-manipulation-corpora.md"
  validates:
    - "../comparisons/supermimic-vs-partymimic-vs-dobotmimic.md"
  contradicts: []
---

# System 0: Physical Control (Motion Control, Perception & Interaction Infra)

**System 0** is the high-rate physical control layer ("motion cerebellum") in Party OS and DynamiX Ark ([overview map](party-os-map.md)). It stabilizes the floating-base humanoid (`50 Hz` policy control over `200 Hz` physics in MuJoCo/mjlab, or `250 Hz` packaged / `500 Hz` CAN-USB budget on RP1), tracks full-body or sparse keypoint references, adapts to terrain from onboard depth, and executes contact-rich object interaction.

> [!NOTE] Maturity & Evidence Scope
> System 0 contains DynamiX Ark's most mature runtime code—including locally `sim-validated` [MimicPortal](../projects/mimic-portal.md) (`DobotMimic` / `Stable DobotMimic` on [Dobot Lumo](../embodiments/lumo-29dof.md))—alongside `upstream-fork` RoboParty controllers (`PartyMimic`, `MimicLite`, `UFO`, `PredActor`, `I-BFM`, `P-BFM`), paper-only systems (`From Hitter to Player`), and `roadmap-only` directions (`Perceptive Loco`, `Perceptive Parkour · HSI`, `HOI ball sports`, `MimicAll`). Simulation validation is never hardware validation.

---

## 1. Roadmap Mapping & Control Interfaces

System 0 spans **two DynamiX Ark roadmap directions** ([roadmap/README.md](../../../roadmap/README.md)) and sits directly above the **Hardware Foundation** (`Lumo`, `Unitree G1`, `RP1`, `RPO`, `Menagerie Lite`):

1. **Motion Control Infra** (*Motion tracking and BFM*):
   - Whole-body imitation and Behavioral Foundation Models (`BFMs`): supervised `BPTT` world models ([MimicPortal](../projects/mimic-portal.md), [PartyMimic](../projects/party-mimic.md)), model-free `PPO` / `PPO-ROA` ([MimicLite](../projects/mimic-lite.md)), unsupervised `FB` and contrastive `TeCH` ([UFO & TeCH](../projects/ufo-bfm.md)), and joint state–action diffusion ([PredActor](../projects/predactor.md)).
2. **Interaction & Perception Infra** (*Contact, force and terrain*):
   - Depth-conditioned terrain locomotion and fall recovery ([P-BFM](../projects/p-bfm.md)), interactive object carrying/pushing/kicking ([I-BFM](../projects/i-bfm.md)), and metric visual–inertial localization support ([VIStream](../projects/vistream.md)).
3. **S2 -> S0 Direct Bypass Interface**:
   - While [System 1: Reusable Skills](system-1-reusable-skills.md) remains a capability gap, higher-level planners call System 0 directly via `--interface sparse5` (`DeploySparse5` 6-keypoint ZMQ in `PartyMimic` / `MimicPortal`), latent `z` switching (`UFO` / `I-BFM` / `P-BFM`), or text/CG guidance (`PredActor`).

---

## 2. System 0 Inventory by Maturity Tier

### 2A. Shipped & Upstream Code Repositories

| Module | Wiki Page | Provenance & Ownership | Maturity / Evidence Tier | Embodied Scope & Key Contract |
| --- | --- | --- | --- | --- |
| **MimicPortal** (`DobotMimic` / `Stable DobotMimic`) | [MimicPortal](../projects/mimic-portal.md) | **Ark Nexus local checkout** (`mimic_portal@5dfda1d`, derived from `PartyMimic@0897936`) | `shipped-repo` / `sim-validated` | **Dobot Lumo** (`lumo_mjlab.xml`, `29` DoF), `G1`, `RP1`; `137` Lumo models, `64.4 mm` link RMSE (`-60.5%` vs `PartyMimic`), `100–1,000 N` push recovery; `DeployBlink` & `DeploySparse5` ONNX |
| **PartyMimic** | [PartyMimic](../projects/party-mimic.md) | **First-party RoboParty** (`Roboparty/PartyMimic`, `fork=False`, MIT) | `upstream-fork` / `literature-claim` | `G1` (`29` DoF), `RP1` (`28` DoF), `RP1+DH116S`; `BPTT` (`28–43 min` 1x4090), `38.4 / 37.4 mm` G1 mean, `sparse5` + `load_est` ONNX |
| **MimicLite** | [MimicLite](../projects/mimic-lite.md) | **RoboParty landing meta-repo** (`Roboparty/MimicLite`, `fork=False`) wrapping 4 external `EGalahad`/`Agent-3154` repos (`GPL-3.0`) | `upstream-fork` / `literature-claim` | `G1`, `RP1` (`24`/`28` DoF), `H2`, `A3`; `PPO` / `PPO-ROA`, `50 Hz` / `0.08 s` lookahead, `26.68 mm` `MotionDecode` `Loc/Man` leaderboard (`57.1 mm` 5-set mean) |
| **UFO & TeCH** | [UFO & TeCH](../projects/ufo-bfm.md) | **First-party RoboParty** (`Roboparty/UFO`, `fork=False`, CC BY-NC 4.0; `TeCH` inside `UFO --agent tech`) | `upstream-fork` / `literature-claim` | `G1` (`29` DoF), `RP1` (`24` DoF), `RPO` (`23` DoF `FB` only); `FB-CPR-Aux` & contrastive `TeCH`; HF `xuewang/ufo-g1-policy` (`G1 FB` only) |
| **PredActor** | [PredActor](../projects/predactor.md) | **RoboParty fork** (`Roboparty/PredActor`, `fork=True`, `0/0` mirror of `MasterYip/PredActor`, MIT) | `upstream-fork` / `literature-claim` | `G1` (`29` DoF; not tested on RP1); `2`-step `NS-DDIM` + `CFG`/`WBG` (`16.8 ms` p50 on Jetson Orin NX); DAgger unshipped |
| **I-BFM** | [I-BFM](../projects/i-bfm.md) | **First-party RoboParty** (`Roboparty/I-BFM-Code`, `fork=False`, CC BY-NC 4.0, built on `LeCAR-Lab/BFM-Zero`) | `upstream-fork` / `literature-claim` | `G1` (`29` DoF) + `RP1` (`28` DoF training docs only); `LOGO` tangent-plane `FB` for Carry (`94.3%`), Push, Kick; G1 Carry deploy requires LuMo MoCap |
| **P-BFM** | [P-BFM](../projects/p-bfm.md) | **First-party RoboParty** (`Roboparty/P-BFM`, `fork=False`, CC BY-NC 4.0, built on `UFO`) | `upstream-fork` / `literature-claim` | `G1` (`29` DoF) + `RP1` (`24` DoF); `D435i` depth CNN+GRU + `ERI` (`61.4%` unseen `RR@5s`); **no local CLI weights or real-robot controller** |
| **RP1 / RPO / Legged Lab Train & Deploy Stacks** | [RoboParty Hardware Platforms](../projects/roboparty-hardware-platforms.md) | **First-party** `roboparty_train`, `roboparty_deploy`, `robolab` (`master`), `roboto_origin` (`Sim2Real (ROBOTO_ORIGIN)`) + `Roboparty/legged_lab` copy | `upstream-fork` / `literature-claim` | `RP1` (`24/28/30/42` DoF; only `24`-DoF wired end-to-end; `250 Hz` packaged vs `500 Hz` budget), `RPO` (`23` DoF; `200 Hz` CAN), `Atom01`, `G1`; Isaac Lab `AMP`/`BeyondMimic`/`Parkour` + ROS 2 deploy |
| **RL Deploy** *(System 0 deploy boundary)* | [Simulation and Deployment](../projects/simulation-and-deployment.md) | **Ark Nexus Stage 3** (`../dobot-ws/rl_deploy`, unattached at baseline) | `shipped-repo` boundary / `code-inspected` | Enforces sim-to-sim ONNX parity before hardware ([Mimic Portal -> RL Deploy](../handoffs/mimic-portal-to-rl-deploy.md)) |
| **VIStream** *(System 0 perception support)* | [VIStream](../projects/vistream.md) | **External academic repo** (`CN-MingZheLiu/vistream`, `core/` source-only release) | `upstream-fork` / `literature-claim` | Monocular RGB+IMU metric scale calibration (`0.7274 m` ATE); **`~1.55` Hz on H20** (not real-time; linked in `RP1/README.md`) |

### 2B. Paper-Only, Dataset & Roadmap-Only Entries

- **Paper / Article-Only (No Released Controller Code)**:
  - **From Hitter to Player** (`arXiv:2610.14067v1`, [paper card](../sources/paper-hitter-to-player.md), linked in `RP1/README.md` as `*ICRA*` despite no venue in `arXiv` v1, summarized in [VIStream](../projects/vistream.md)): 3-stage strategic self-play for **Unitree G1** (`29`-DoF `50 Hz` `[512, 256, 128]` ELU motor + `[256, 256, 128]` `9`-region strategic PPO; `99.2%` legal / `94.3%` `<=30 cm` sim; `88.9%/81.9%/73.1%` cross-play; `3` paper vs `4` website 11-pt games); **no public code** (`"Code Soon"`).
  - **TeCH Preview Article** (`roboparty.com/articles/tech`, `TECH.pdf`): Standalone preview page/report; runnable code is integrated inside [UFO & TeCH](../projects/ufo-bfm.md).
  - **Know-How Classical & RL Chapters** ([Humanoid Control Know-How](../concepts/humanoid-control-know-how.md), [RoboParty Know-How Card](../sources/roboparty-motion-control-know-how-2026.md)): Documents `LIP/ZMP`, `WBC`, `MPC`, `DreamWaQ`, `PIE`, `DeepMimic`, `AMP`, and `SONIC` scaling without shipping a standalone controller repo.
- **Third-Party Datasets**: Motion control (`14` in `Party_OS` / `15` in Ark Nexus including `HiPHI` / `12` in `hhtools`) live strictly in [Humanoid Motion & Manipulation Corpora](../datasets/humanoid-motion-and-manipulation-corpora.md), plus Hugging Face policy buffers (`xuewang/UFO-MotionData`, `HanSj77/I-BFM-166560M-replay-buffer`, `MasterYip/PredActor_Artifacts`).
- **Roadmap-Only / Unshipped Items (`maturity: roadmap-only`)**:
  - `Perceptive Loco` (general perceptive locomotion node beyond `P-BFM`/`robolab`).
  - `Perceptive Parkour · HSI` (human–scene interaction parkour placeholder).
  - `Object Interaction · HOI (High-dynamic: ball sports)` (roadmap placeholder; `From Hitter to Player` is paper-only).
  - `MimicAll` (named in Ark Nexus [Research Tracks](../projects/humanoid-research-tracks.md) / control-loop SVG, **absent** from all 3 official Party OS sources).
  - `Extensions` (`Dexterous hands` policy integration beyond `RP1+DH116S` squeeze / `Lumo Dex3-1` model, `adaptation to unseen environments`, `self-awareness`).

---

## 3. Core Engineering Tensions & Cross-Source Mismatches

1. **Compliance (`FB`) vs. Ballistic Precision (`BPTT` / `SONIC`)**: As documented in [World Models & BFMs](../concepts/world-models-bptt-and-bfm.md) and [SuperMimic vs. PartyMimic vs. DobotMimic](../comparisons/supermimic-vs-partymimic-vs-dobotmimic.md), `FB`-family policies (`UFO`, `I-BFM`, `P-BFM`) yield smooth compliant behavior and zero-shot latent inference (`tracking`/`goal`/`reward`) but average across contact transitions, whereas `BPTT` (`MimicPortal` / `PartyMimic`) achieves lower tracking error (`64.4 mm` Lumo / `37.4 mm` G1) and aerial flips (`51/77` on Lumo).
2. **Stale Portal & Fork Drift**:
   - `roboparty.com/documents/party-os` (`2026-10-20`) **omits `PartyMimic`**, still states `PredActor` lacks real-robot deployment code (added `2026-10-23` in `diffusion_deploy/`), and states `I-BFM` excludes real-robot deploy (`deploy/g1_carry_box_166m/` added `2026-11-19`, though Push/Kick/RP1 deploy remain unshipped).
   - `RP1` `roboparty_train` README (`Isaac Lab 3.0.0 GA`, `Python 3.12`) drifts from `roboparty.com/documents/roboto-01` (`Isaac Lab 2.3.2`, `Python 3.11`), and the `RP1.3 White Paper` (`RP1_White_Paper_EN.pdf`) surfaces further mismatches across control rate (`250 Hz` packaged vs `500 Hz` budget vs `1 kHz` calc), CAN-FD count (`4` vs `5`), battery (`10 Ah ~500 Wh` vs `6 Ah`), waist ROM (`TBD`), and missing `rp1/default` (`28`-DoF `policy.onnx`) / `rp1_24dof/ufo` (`FBcprAuxModel.onnx`) artifacts.
   - On Dobot Lumo, [Lumo 29-DoF](../embodiments/lumo-29dof.md) documents the mismatch between gallery `lumo.xml` (`kp=500`) servos and `MimicPortal` BeyondMimic implicit PD gains.
