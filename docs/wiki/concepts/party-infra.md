---
title: "Party Infra: Shared Data, Real2Sim2Real, Deployment, Know-How & Agent RSI"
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
  - "../sources/party-os-hhtools-and-retargeting.md"
  - "../sources/party-os-robohome-and-scene2sim.md"
  - "../sources/party-os-roboras.md"
  - "../sources/party-os-roboparty-hardware-platforms.md"
  - "../sources/party-os-roboparty-agent-infra.md"
sources_read:
  - "docs/wiki/SCHEMA.md"
  - "GLOSSARY.md"
  - "roadmap/README.md"
  - "roadmap/assets/dynamix-ark-control-loop-en.svg"
  - "docs/wiki/overview.md"
  - "docs/wiki/raw/repos/2026-12-10-party-os-catalog.md"
  - "docs/wiki/datasets/humanoid-motion-and-manipulation-corpora.md"
  - "docs/wiki/concepts/humanoid-control-know-how.md"
  - "docs/wiki/projects/menagerie-lite.md"
  - "docs/wiki/projects/motion-studio.md"
  - "docs/wiki/projects/mimic-portal.md"
  - "docs/wiki/projects/simulation-and-deployment.md"
  - "docs/wiki/projects/humanoid-research-tracks.md"
  - "docs/wiki/projects/hhtools-and-retargeting.md"
  - "docs/wiki/projects/robohome-and-scene2sim.md"
  - "docs/wiki/projects/roboras.md"
  - "docs/wiki/projects/roboparty-hardware-platforms.md"
  - "docs/wiki/projects/roboparty-agent-infra.md"
  - "docs/wiki/sources/paper-gmr.md"
  - "docs/wiki/sources/paper-twist.md"
  - "docs/wiki/sources/paper-rp1-white-paper.md"
  - "docs/wiki/sources/paper-kimodo.md"
  - "docs/wiki/sources/paper-motionbricks.md"
  - "docs/wiki/sources/paper-egohumanoid.md"
sources_inaccessible:
  - "https://roboparty.feishu.cn/wiki/GvUxwKVeNiGa7kku6vEcvqfKn87 (302 login gate on GET / 404 on HEAD; mirrored at roboparty.com)"
  - "https://lab.roboparty.com/en/projects/motionbricks (404)"
  - "https://lab.roboparty.com/en/projects/kimodo (404)"
  - "https://lab.roboparty.com/en/projects/romomo (404)"
  - "https://lab.roboparty.com/en/projects/rp1 (404)"
  - "RoboHome Hugging Face dataset & 120K+ furniture pool (Coming soon)"
  - "../dobot-ws/rl_deploy (unattached at Ark Nexus baseline)"
related_adrs: []
relations:
  applies_to:
    - "../embodiments/lumo-29dof.md"
    - "../embodiments/unitree-g1-and-rp1.md"
  depends_on:
    - "../projects/menagerie-lite.md"
    - "../projects/motion-studio.md"
    - "../projects/simulation-and-deployment.md"
  uses:
    - "../concepts/humanoid-control-know-how.md"
    - "../concepts/motion-retargeting-methods.md"
    - "../concepts/sim2real-and-deployment-engineering.md"
    - "../datasets/humanoid-motion-and-manipulation-corpora.md"
    - "../handoffs/motion-studio-to-mimic-portal.md"
    - "../handoffs/mimic-portal-to-rl-deploy.md"
  validates: []
  contradicts: []
---

# Party Infra: Shared Data, Real2Sim2Real, Deployment, Know-How & Agent RSI

**Party Infra** is the shared cross-cutting infrastructure layer spanning all three control systems (`S2`, `S1`, `S0`) and the **Hardware Foundation** ([overview map](party-os-map.md), [control loop diagram](../../../roadmap/assets/dynamix-ark-control-loop-en.svg)). It encompasses four operational pillars—**Real2Sim2Real**, **Data, Retargeting & Capture**, **Deployment & Embodiment Grounding**, and **Know-How & Agent RSI System** (mapped to DynamiX Ark's **Direction 5: Agent RSI System** plus cross-layer **Motion Control Infra**).

> [!NOTE] Maturity Mix Across Shared Infrastructure
> Party Infra blends Ark Nexus's `code-inspected` local checkouts ([Menagerie Lite](../projects/menagerie-lite.md), [Motion Studio](../projects/motion-studio.md), [RL Deploy](../projects/simulation-and-deployment.md) boundary), RoboParty's `upstream-fork` shipped tools (`hhtools`, `GMR`, `GVHMR`, `RoboHome` scene-gen, `Scene2Sim`, `RoboRAS`, `LabWeft`, `roboparty_deploy`), `third-party-dataset` catalogs, docs-only Know-How, external upstream research (`Kimodo` `arXiv:2603.15546`, `MotionBricks` `arXiv:2604.24833`, OpenDriveLab `EgoHumanoid/V2` `arXiv:2602.10106`/`2609.37181`), and `roadmap-only` Party OS directions (`Ego Humanoid`, `Onboard Inference Infra`, `Agent RSI System`).

---

## 1. Cross-Cutting Infrastructure Inventory by Pillar & Maturity

### 1A. Real2Sim2Real (Scene Reconstruction, Calibration & Digital Cousins)

| Module | Wiki Link | Provenance & Maturity Tier | Portal Visibility & Technical Contract |
| --- | --- | --- | --- |
| **Scene2Sim** | [RoboHome & Scene2Sim](../projects/robohome-and-scene2sim.md) | First-party `Roboparty/Scene2Sim` (`fork=False`, `upstream-fork`, `LICENSE` MIT vs README Apache-2.0) + HF Space | **Unlisted** in `Party_OS` & `lab.roboparty.com`; ingests 7 modalities (`3dgs`, RGB-D, video, floorplan) -> PBR + CoACD + MuJoCo settle check -> exports metric Z-up `ras/scene-package/1` |
| **RoboRAS** | [RoboRAS](../projects/roboras.md) | First-party `Roboparty/RoboRAS` (`fork=False`, `upstream-fork`, Noncommercial, `arXiv:2612.12589`; captures/RP1 artifacts external) | **Unlisted** in `Party_OS` & `lab.roboparty.com`; command-decoupled calibration + Godambe covariance + `SAEP` 16-D DR (`95.2%` RP1 var captured, `1.03 mrad` dynamic tracking) |
| **RoboHome** *(scene gen)* | [RoboHome & Scene2Sim](../projects/robohome-and-scene2sim.md) | First-party `Roboparty/RoboHome` (`fork=False`, `upstream-fork`, Noncommercial, `arXiv:2611.37700`; `120K+` assets, HF `20K/60K`, & traj-exec unshipped) | Listed on `Party_OS` (`NEW`) & `lab.roboparty.com` (`2026-11-27`); **missing** on `roboparty.com` (still shows `generate`) |
| **Real2Sim2Real** *(banner)* | [Research Tracks](../projects/humanoid-research-tracks.md) | **`roadmap-only`** umbrella banner | Conceptual loop (`Scene reconstruction -> motion generation -> simulated training -> data feedback`) partially realized by `Scene2Sim` + `RoboRAS` |

### 1B. Data, Motion Generation, Capture & Retargeting

| Module | Wiki Link | Provenance & Maturity Tier | Scope & Cross-Repo Role |
| --- | --- | --- | --- |
| **Motion Studio** | [Motion Studio](../projects/motion-studio.md) | **Ark Nexus local checkout** (`motion_studio@83fbe0f`, `shipped-repo`, `code-inspected`) | Stage 1 workbench pinning `UMR`, `hhtools` (`c998001` w/ Astro edits), `ProtoMotions`, `pyroki`, `hiphi2smplx` -> [Motion Studio -> Mimic Portal](../handoffs/motion-studio-to-mimic-portal.md) |
| **hhtools** | [hhtools, GMR & GVHMR](../projects/hhtools-and-retargeting.md) | First-party `Roboparty/human-humanoid-tools` (`fork=False`, Apache-2.0, `upstream-fork` code + GUI `0.1.6(beta)`) | `H2R`, `R2R`, `V2M`, `FRAX` (default in README/CLI) / `Newton IK` / `Interaction-Mesh`, WebUI + `hhtools-mcp`; exports `xyzw` CSV / `wxyz` NPZ (`50 Hz` default) |
| **Roboparty/GMR** | [hhtools, GMR & GVHMR](../projects/hhtools-and-retargeting.md) | Modified copy of `YanjieZe/GMR` (`fork=False` in GitHub metadata, MIT, `upstream-fork`; `arXiv:2510.02252` + `TWIST` `arXiv:2505.02833`) | **Unlisted** in `Party_OS` / portals; non-uniform local scaling + 2-stage Mink IK (`100%` BeyondMimic G1 `sim2sim` on `20/21` LAFAN1 clips, `51%` `Dance 5`); adds `ik_config_manager` + `--save_slice`; `wxyz` (`60–70 FPS` 7960X) |
| **GVHMR** | [hhtools, GMR & GVHMR](../projects/hhtools-and-retargeting.md) | External upstream `zju3dv/GVHMR` (`upstream-fork`, Noncommercial, `arXiv:2409.06662`) | Monocular video -> `SMPL-X` (`30 FPS` in `hhtools`); listed inside the Motion Control **dataset table** in both `Party_OS` and Ark Nexus |
| **Ego Humanoid**, `generate`, `MotionBricks`, `Kimodo` | [Research Tracks](../projects/humanoid-research-tracks.md) | **`roadmap-only`** (`Ego Humanoid`, `generate` in Party OS) vs. external **`upstream-fork`** (`Kimodo` `arXiv:2603.15546`, `MotionBricks` `arXiv:2604.24833`, OpenDriveLab `EgoHumanoid/V2` `arXiv:2602.10106`/`2609.37181`) | `Party_OS` replaced `generate` with `RoboHome` (while `roboparty.com` still displays `generate`); Party OS `Ego Humanoid` does **not** link to OpenDriveLab; `Kimodo` (`282M`, `2–5 s` offline) & `MotionBricks` (`2 ms` RTX 5090 / `5 ms` Jetson Orin) are absent from official Party OS |
| **47 / 48 Corpora Catalog** | [Humanoid Corpora](../datasets/humanoid-motion-and-manipulation-corpora.md) | **`third-party-dataset`** (`154,277 -> 11,193` Lumo train funnel + external catalog) | **47** in `Party_OS` (`14+19+14`) vs **48** in Ark Nexus (`+ HiPHI`) vs **12** in `hhtools/docs/datasets.md` (`- Parkour Mocap, any4hdmi, HiPHI`) |

### 1C. Deployment, Embodiment Grounding & Hardware Infrastructure

| Module | Wiki Link | Provenance & Maturity Tier | Scope & Interfaces |
| --- | --- | --- | --- |
| **Menagerie Lite** | [Menagerie Lite](../projects/menagerie-lite.md) | **Ark Nexus local checkout** (`menagerie_lite@1ff2506`, `shipped-repo`, `code-inspected`) | Reference MuJoCo `3.11.0` MJCF/URDF catalog (`lumo.xml` -> `lumo_mjlab.xml` [`nq=36, nv=35, nu=0`] & `lumo.urdf`; `unitree_g1`, `realsense_d435i`) |
| **Simulation & Deployment (`RL Deploy`)** | [Simulation and Deployment](../projects/simulation-and-deployment.md) | **Ark Nexus Stage 3** (`../dobot-ws/rl_deploy` unattached at baseline, `shipped-repo` boundary) | Immediate priority: deployment-only sim-to-sim parity, end-to-end sim check, hardware gate ([Mimic Portal -> RL Deploy](../handoffs/mimic-portal-to-rl-deploy.md)) |
| **RoboParty Hardware & Deploy Stacks** | [RoboParty Hardware Platforms](../projects/roboparty-hardware-platforms.md) | First-party `RP1` (`58`-pp. `RP1.3 White Paper`), `roboto_origin` (`Sim2Real (ROBOTO_ORIGIN)`), `rp_dexhand`, `Robo_OS`, `roboparty_train`/`deploy`; `ROMOMO` specs-only | `RP1` (`24/28/30/42` DoF, only `24`-DoF wired end-to-end; `250 Hz` packaged vs `500 Hz` budget, `4` vs `5` CAN-FD, `10 Ah` vs `6 Ah`, `~900 h` module bench), `RPO` (`200 Hz`, `23` DoF), `DH116S` (`11`/`6` DoF, `0..10000` units), `14` infra/sensor driver forks (`SOEM`, `Livox`, `Orbbec`, `rsl_rl`) |
| **Onboard Inference Infra** & `Time sync` | [Research Tracks](../projects/humanoid-research-tracks.md) | **`roadmap-only`** Party OS nodes | Partially realized in practice by `PredActor` Orin NX (`16.8 ms`), `roboparty_inference`/`onnxruntime`, and `MimicLite` `sim2real` / `boltrt` |

### 1D. Know-How & Agent RSI System (Direction 5)

| Module | Wiki Link | Provenance & Maturity Tier | Role & Boundaries |
| --- | --- | --- | --- |
| **Humanoid Control Know-How** | [Humanoid Control Know-How](../concepts/humanoid-control-know-how.md) | **Ark Nexus** 6-pillar handbook (`code-inspected` / `sim-validated`) + **RoboParty** docs-only guide ([Know-How Card](../sources/roboparty-motion-control-know-how-2026.md)) | `Party_OS` links to login-gated Feishu (`302 -> login`); `roboparty.com` hosts the public `zh`/`en` mirror; `lab.roboparty.com` omits it |
| **LabWeft** | [RoboParty Agent Infra](../projects/roboparty-agent-infra.md) | First-party `Roboparty/LabWeft` (`fork=False`, MIT, `upstream-fork`) | **Unlisted** in `Party_OS`; read-only evidence mapping (`verify-map`, `audit`, `88.9%` CORE-Bench Easy) operationalizing `Plan -> Execute -> Verify` |
| **roboparty_mcp** & **roboparty_skills** | [RoboParty Agent Infra](../projects/roboparty-agent-infra.md) | First-party `Roboparty/roboparty_mcp` & `roboparty_skills` (`GPL-3.0`, `upstream-fork`) | **Unlisted** in `Party_OS`; 43 `SKILL.md` playbooks + stdio MCP (`rp_server` v2, read-only default) for `RP1`/`RPO` |
| **Agent RSI System** *(vision)* | [Party OS Architectural Taxonomy & Roadmap Map](party-os-map.md) | **`roadmap-only`** (Party OS Direction 5) | `Agents Across the Company` (`Agent Tech · Engineering · Ops · Company`) & `Plan -> Execute -> Verify` (`Values · Authorization · Oversight`) — unshipped organizational vision |

---

## 2. Dataset & Pipeline Discrepancies Summary

1. **`47` vs. `48` vs. `12` Dataset Counts**:
   - `Roboparty/Party_OS` catalogs **`47`** external datasets (`14` Motion Control + `19` Manipulation + `14` Agent), while Ark Nexus [Humanoid Corpora](../datasets/humanoid-motion-and-manipulation-corpora.md) catalogs **`48`** (`+ HiPHI`, used in [MimicPortal](../projects/mimic-portal.md) `HIPHI55`/`HIPHI51`).
   - `hhtools/docs/datasets.md` lists **`12`** motion sources (omitting `Parkour Mocap`, `any4hdmi collection`, and `HiPHI`).
   - Both `Party_OS` and Ark Nexus list the monocular pose-recovery tool **`GVHMR`** (`zju3dv/GVHMR`) as a row in the Motion Control dataset table.
   - Five project-specific Hugging Face releases (`xuewang/UFO-MotionData`, `HanSj77/I-BFM-166560M-replay-buffer`, `MasterYip/PredActor_Artifacts`, `DavidSunok/SADL`, `INTACT-JEPA/INTACT`) plus `RoboHome` (`Coming soon`) sit outside the 47-entry table.
2. **Handoff & Convention Gaps Across Infrastructure**:
   - **Quaternion convention boundary**: `hhtools` CSV outputs `xyzw` quaternions, whereas `hhtools` IsaacLab NPZ inputs, `Roboparty/GMR`, `Menagerie Lite`, and `MimicPortal` `MotionArrays` use **`wxyz`** ([Motion Studio -> Mimic Portal](../handoffs/motion-studio-to-mimic-portal.md)).
   - **Real-robot boundary**: Passing `Scene2Sim` static settle checks, `Motion Studio` kinematic retargeting, or [MimicPortal](../projects/mimic-portal.md) / `PartyMimic` / `MimicLite` `200 Hz` MuJoCo sim2sim evaluations does **not** establish hardware readiness; `RL Deploy` requires deployment-only sim-to-sim parity before separately authorized hardware runs ([GLOSSARY.md](../../../GLOSSARY.md)).
