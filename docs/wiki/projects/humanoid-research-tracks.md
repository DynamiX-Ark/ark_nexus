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
  - "docs/wiki/sources/paper-kimodo.md"
  - "docs/wiki/sources/paper-motionbricks.md"
  - "docs/wiki/sources/paper-egohumanoid.md"
  - "docs/wiki/concepts/party-os-map.md"
  - "docs/wiki/concepts/system-0-physical-control.md"
  - "docs/wiki/concepts/system-1-reusable-skills.md"
  - "docs/wiki/concepts/system-2-task-intelligence.md"
  - "docs/wiki/concepts/party-infra.md"
  - "roadmap/README.md"
  - "roadmap/assets/dynamix-ark-control-loop-en.svg"
  - "site/projects/motion-generation/index.html"
  - "https://arxiv.org/html/2603.15546v1"
  - "https://arxiv.org/html/2604.24833"
  - "https://arxiv.org/html/2602.10106"
  - "https://arxiv.org/html/2609.37181"
  - "https://research.nvidia.com/labs/sil/projects/kimodo/"
  - "https://nvlabs.github.io/motionbricks/"
  - "https://opendrivelab.com/EgoHumanoid/"
  - "https://opendrivelab.com/EgoHumanoid-V2/"
  - "https://raw.githubusercontent.com/Roboparty/Party_OS/main/scripts/build_roadmap.py"
  - "https://roboparty.com/documents/party-os?doc=introduction&lang=en"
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
  - "https://lab.roboparty.com/en/projects/egohumanoid (404)"
  - "https://lab.roboparty.com/en/projects/ego-humanoid (404)"
  - "Public code/weights for RP_VLA / SNAP-RL (roboparty.com/articles/icra-2026-vla) and From Hitter to Player (arXiv:2610.14067)"
supersedes: []
superseded_by: null
repo_refs:
  ark_nexus: "7ea5499"
sources:
  - "../sources/org-baseline-2026-12-07.md"
  - "../sources/party-os-catalog-2026.md"
  - "../sources/paper-kimodo.md"
  - "../sources/paper-motionbricks.md"
  - "../sources/paper-egohumanoid.md"
related_adrs: []
relations:
  applies_to:
    - "../embodiments/lumo-29dof.md"
    - "../embodiments/unitree-g1-and-rp1.md"
  depends_on:
    - "../projects/mimic-portal.md"
    - "../datasets/humanoid-motion-and-manipulation-corpora.md"
    - "../concepts/system-0-physical-control.md"
    - "../concepts/system-1-reusable-skills.md"
    - "../concepts/system-2-task-intelligence.md"
    - "../concepts/party-infra.md"
  uses:
    - "../concepts/party-os-map.md"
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

Beyond the 3-stage core motion-control pipeline ([Motion Studio](motion-studio.md) -> [MimicPortal](mimic-portal.md) -> [RL Deploy](simulation-and-deployment.md)) and [Menagerie Lite](menagerie-lite.md), Ark Nexus coordinates five organization-wide research and capability tracks documented in [roadmap/README.md](../../../roadmap/README.md) and [site/index.html](../../../site/index.html). For the full 3-system Party OS synthesis (`S2 -> S1 -> S0 -> Hardware` and the active `S2 -> S0` bypass), see [Party OS Architectural Taxonomy & Roadmap Map](../concepts/party-os-map.md) and the dedicated system pages ([System 0](../concepts/system-0-physical-control.md), [System 1](../concepts/system-1-reusable-skills.md), [System 2](../concepts/system-2-task-intelligence.md), [Party Infra](../concepts/party-infra.md)).

## Organization Capability Tracks

| Track | Modules / References | Status in Ark Nexus & Party OS | Role & Cross-Linked Pages |
| --- | --- | --- | --- |
| **Motion Generation & Tracking** | `PartyMimic`, `MimicLite`, [PredActor](predactor.md), [RoboHome & Scene2Sim](robohome-and-scene2sim.md), `Ego Humanoid` ([OpenDriveLab EgoHumanoid/V2](../sources/paper-egohumanoid.md)), [Kimodo](../sources/paper-kimodo.md), [MotionBricks](../sources/paper-motionbricks.md), `MimicAll` | `PartyMimic` / `MimicLite` / `PredActor` / `RoboHome` **upstream code shipped**; Party OS `Ego Humanoid` **`roadmap-only`** (distinct from external OpenDriveLab `EgoHumanoid` `upstream-fork`); NVIDIA `Kimodo` & `MotionBricks` **external `upstream-fork`** (Ark Nexus-only refs, absent from Party OS; `MimicAll` **Ark Nexus-only `roadmap-only`**) | Tracking & diffusion: [PartyMimic](party-mimic.md), [MimicLite](mimic-lite.md), [PredActor](predactor.md); scene/video gen: [RoboHome & Scene2Sim](robohome-and-scene2sim.md), [hhtools, GMR & GVHMR](hhtools-and-retargeting.md); external gen/ego papers: [Kimodo](../sources/paper-kimodo.md), [MotionBricks](../sources/paper-motionbricks.md), [EgoHumanoid & V2](../sources/paper-egohumanoid.md). |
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

## External Paper-Backed Sub-Tracks (`literature-claim` / `upstream-fork` vs. Unshipped Party OS / Ark Nexus Integration)

> [!IMPORTANT] Maturity Boundary: External Upstream Literature vs. Local Integration
> **Kimodo** (NVIDIA), **MotionBricks** (NVIDIA), and **EgoHumanoid / EgoHumanoid-V2** (OpenDriveLab) are **external upstream research releases** (`evidence_tier: literature-claim`, `maturity: upstream-fork`) with public papers and GitHub repos, **not** shipped Ark Nexus or RoboParty Party OS modules. In Ark Nexus, `site/projects/motion-generation/index.html` embeds early simulation/hardware trial videos for Kimodo and MotionBricks (with `GitHub`/`Paper` badges marked `Not available` and no local module repo), while `Ego Humanoid` in `Party_OS` and `roadmap/README.md` remains an unlinked `roadmap-only` placeholder.

### 1. NVIDIA Kimodo — Offline Controllable Kinematic Diffusion ([Source: Paper — Kimodo](../sources/paper-kimodo.md))

- **Provenance & Discrepancy**: *Kimodo: Scaling Controllable Human Motion Generation* (`arXiv:2603.15546v1`, 2026-03-16; NVIDIA, `nv-tlabs/kimodo`, `Apache-2.0`, `4,577`★, SOMA & Unitree G1 checkpoints + Viser UI). **Absent from all official Party OS surfaces** (`lab.roboparty.com/en/projects/kimodo` -> `404`; `Party_OS@e89f186` replaced `generate` with `RoboHome`), whereas Ark Nexus `roadmap/README.md` maps `generate` to `nv-tlabs/kimodo`.
- **Data Scale**: Trained on **Bones Rigplay** (`700` hours optical mocap, `170` subjects, body-only `27`-joint native skeleton, retargeted via `NVIDIA/soma-retargeter` to SOMA, Unitree G1, and SMPL-X), augmented with `Qwen3-32B` prompt paraphrases and diffusion-stitched clip transitions.
- **Representation & Architecture**:
  - Pose $[\mathbf{r}^p, \mathbf{r}^a, \mathbf{j}^p, \mathbf{j}^v, \mathbf{j}^a, \mathbf{f}]$ pairs smoothed global root $\mathbf{r}^{\mathrm{glob}}=[\mathbf{r}^p,\mathbf{r}^a]$ with uncanonicalized global 6D joint rotations, root-relative horizontal + global-$y$ positions, global velocities, and 4 foot-contact flags.
  - Constraints overwrite noisy inputs directly via $\tilde{\mathbf{x}}_t = \mathbf{m}\odot\mathbf{x}_{\mathrm{tgt}} + (1-\mathbf{m})\odot\mathbf{x}_t$ (`x_in = [tilde_x_t; m]`), conditioned on `4096-D` LLM2Vec text, `2-D` initial heading $\mathbf{c}_{\mathrm{dir}}$, and $P=49$ zero-register tokens.
  - **Interleaved Two-Stage Denoiser (`282M` params)**: Two `16`-layer, `8`-head, `1024`-dim transformers run at every diffusion step — Stage 1 predicts global root $\hat{\mathbf{r}}^{\mathrm{glob}}_0$, finite differences convert it to invariant local root $\hat{\mathbf{r}}^{\mathrm{local}}_0 = [\dot{\mathbf{r}}^a, \dot{\mathbf{r}}^p_{xz}, \mathbf{r}^p_y]$, and Stage 2 predicts body $\hat{\mathbf{b}}_0$.
  - Trained with `T=1000` DDPM smooth-L1 + FK loss (`Adam-atan2`, batch `2048` on `16` A100 GPUs) over a `500k`-step text-only + `500k`-step text+constraints curriculum. Generates `<=10 s` motions (`30` fps) via `100`-step DDIM decomposed CFG ($w_{\mathrm{text}}=w_{\mathrm{constr}}=2$) in **`2–5 s` on RTX 3090** (offline authoring).
- **Reported Results & G1 Usage (Literature Claims)**:
  - SOMA `30` fps (no post-processing): `3.21 cm` full-body error, `3.63 cm` / `6.88 deg` end-effector error, `3.63 cm` 2D root error.
  - Rigplay `20` fps ablations/scaling (`Table 1–2`): Two-stage decomposition cuts foot skate (`7.59 -> 3.87 cm/s`) and full-body error (`8.37 -> 2.67 cm`) vs one-stage; `16`-GPU batching reaches `73.6` R@3, `1.61` FID, `2.33 cm` full-body error.
  - Unitree G1 demonstrations generated directly by G1-Kimodo are tracked by a **ProtoMotions** physics policy and deployed on a physical G1 (Fig. 6).
- **Limitations**: `2–5 s` offline generation (`<=10 s` per prompt), body-only mocap (no fingers), no scene/object geometry inputs, and training instability above `500M–1B` parameters.

### 2. NVIDIA MotionBricks — Real-Time Modular Latent Backbone & Smart Primitives ([Source: Paper — MotionBricks](../sources/paper-motionbricks.md))

- **Provenance & Discrepancy**: *MotionBricks: Scalable Real-Time Motions with Modular Latent Generative Model and Smart Primitives* (`arXiv:2604.24833v1`, *ACM TOG* 45(4) / SIGGRAPH 2026; NVIDIA / ETH Zürich / SFU / UT Austin, `NVlabs/motionbricks`, `1,869`★). **Absent from all official Party OS surfaces** (`lab.roboparty.com/en/projects/motionbricks` -> `404`), while Ark Nexus `site/projects/motion-generation/index.html` embeds early Newton sim and G1 hardware trial videos without an Ark Nexus codebase.
- **Data Scale**: `350k` (`700` hours, `315,162` train / `35,018` test clips, `36` categories, `203` activities, `9,285` content types, `163` performers, `27` joints @ `30` fps, `T = 12..64`), plus the open-source **`BONES-SEED`** subset (`143,792` clips on `bones-studio/seed`: `129,661` train, `7,166` Test-Unseen, `6,965` Test-Heldout), `Bones-70k` (`140 h`), `HumanML3D` (`28.6 h`), and `LaFAN1-G1` (`4.6 h`, `34` joints).
- **Architecture & Real-Time Speed**:
  - **Multi-Head VQ-VAE Tokenizer (`23.5M` params)**: Root-disentangled 1D conv U-Net (`4x` temporal downsampling) encoding pose-only $(p, q)$ into $K$ learned discrete codebooks (`128–256` tokens/head optimal up to `10^9` capacity; beats FSQ on CE/FID); decoder re-injects local root $\hat{r}_l$ and keyframes via skip connections (`4x -> 2x -> 1x`).
  - **Progressive Backbone**: **Root Module** (`50M` params) predicts frame count $T_2$ and global root $\{r_g\}$; **Pose Module** (`150M` params, `16` layers, `1024` dim) runs single-pass masked token prediction at inference.
  - **Inference Latency**: Exported via ONNX/TensorRT to **`2 ms` latency (`15,000 FPS`)** on RTX 5090 and **`5 ms`** on Jetson Orin (`10 Hz` / `3–9` frame lazy replanning).
- **Smart Primitives (Zero Fine-Tuning)**:
  - **Smart Locomotion**: 4-stage progressive root refinement (`naive -> critically damped spring -> root module -> decoder`) + keyframe-level style blending.
  - **Smart Object**: Intent keyframes with drop-frame tolerance $\tau$ (`0` hard, `>0` soft), pivot-rotation flag $\omega$, and UE5 box-trace/socket/transform bindings (`<10 min` authoring).
- **Reported Benchmarks & G1 Deployment (Literature Claims)**:
  - On `350k` (`Table 3`): `0.1056` MMD, `1.054` FID, `86.5%` human-eval win rate (`4.06/5`), `0.003` foot skate, `92.6%` foot contact accuracy, `99.6%` reaching success (`<=5 cm`, `<=15 deg`); leads FID/reach across `LaFAN1-G1` (`0.891` FID, `61.1%` reach), `HumanML3D` (`0.914` FID, `98.9%` reach), and `Bones-70k` (`1.090` FID, `99.6%` reach).
  - Unitree G1 deployment: Proprietary `350k` retargeted to G1 via modified **GMR** (`arXiv:2510.02252`), running on Jetson Orin TensorRT (`5 ms`, `10 Hz`) to drive the **SONIC** tracking controller (`arXiv:2511.07820`).
- **Limitations**: Real-world deployment lacks privileged object/terrain geometry (disabling Smart Object), planner lacks self-collision/hardware limits, dataset lacks finger/object motion and continuous terrain (`1–2` clips for `1 m` vault), and offline G1 retargeting requires heavy manual iteration.

### 3. OpenDriveLab EgoHumanoid & EgoHumanoid-V2 vs. Party OS `Ego Humanoid` ([Source: Papers — EgoHumanoid & V2](../sources/paper-egohumanoid.md))

> [!WARNING] Verification Discrepancy: Party OS `Ego Humanoid` Is NOT Linked to OpenDriveLab
> Official Party OS sources (`Roboparty/Party_OS/scripts/build_roadmap.py` `"Ego Humanoid · robot-free capture"` / `"无本体数采（Ego Humanoid）"` and `roboparty.com/documents/party-os?doc=introduction`) and Ark Nexus `roadmap/README.md` use `Ego Humanoid` solely as an **unlinked `roadmap-only` placeholder** (`lab.roboparty.com/en/projects/egohumanoid` and `/ego-humanoid` return `404`), with **zero citations or links** to OpenDriveLab. Independently, **OpenDriveLab** published *EgoHumanoid* (`arXiv:2602.10106v2`, RSS 2026, `OpenDriveLab/EgoHumanoid` `265`★) and *EgoHumanoid-V2* (`arXiv:2609.37181v1`, `OpenDriveLab/EgoHumanoid-V2` `89`★), which are the external upstream research implementations of robot-free egocentric transfer on Unitree G1.

- **EgoHumanoid V1 (`arXiv:2602.10106v2`, RSS 2026 — Decoupled VLA Co-Training)**:
  - **Setup**: PICO VR + 5 trackers (`24` body + `26`/hand keypoints @ `100` Hz) + head-mounted ZED X Mini (`39.7 s/ep` vs `62.1 s` teleop, `~2x` faster) transferring to Unitree G1 (`1.3 m`, `29` DoF + Dex3 hands) over `GR00T-WholeBodyControl`.
  - **Alignment & Policy**: MoGe (`720x1280`) depth reprojection (`-0.25 ± 0.05 m`) + Stable Diffusion 2.0 inpainting (`20` steps, `CFG=7.5`); `18-D` @ `20 Hz` unified actions (`12-D` pelvis-frame delta EE via Savitzky-Golay + `SO(3)` filtering, `3-D` discrete loco bins, `2-D` curvature binary gripper, `1-D` `delta_height`, no proprioception) co-training $\pi_{0.5}$ (`130 ms` on RTX 4090).
  - **Results**: With `100` robot + `300` human demos/task across 4 `1–5 m` tasks (`Pillow Placement`, `Trash Disposal`, `Toy Transfer`, `Cart Stowing`), co-training beats robot-only `59% -> 78%` in-domain and **`31% -> 82%` (`+51%` pts)** in unseen home/outdoor/retail scenes. Precision manipulation (`Cart Stowing s2`) collapses with human-only (`5%`) and requires robot+human co-training (`60%`).
- **EgoHumanoid-V2 (`arXiv:2609.37181v1` — Coordinated Whole-Body Zero-Shot Transfer)**:
  - **Setup**: Neck GoPro + PICO (`50` Hz) -> Unitree G1 (`43-D` state $q_t$) + BrainCo Revo2 hands (`6-D` each) over a frozen **SONIC** whole-body tracker (`64-D` token $z_t$).
  - **Coarse-to-Fine Offline Action Alignment ($H \to H+K \to H+K+D_s$)**: Constrained offline IK ($K$) + iterative dynamics-aware token optimization ($D$) via a 2-layer `64`-width SiLU MLP response model (`345,080` BONES-SEED G1 pairs), replacing online IK (which failed all `60` stability runs). Paired with blue-glove SAM2 + DiffuEraser robot-arm rendering and image augmentation.
  - **Results & Limitations**: Across 4 real-world tasks (`Close Laptop`, `Open Fridge`, `Pull Curtain`, foot-toe `Close Drawer`) with `200` human demos/task and **zero target-task robot demos**, $\pi_{0.5}$ reaches **`51.67%`** mean partial-completion score (`3.41 cm / 6.71 deg` error vs `11.21 cm / 21.22 deg` at $H$), matching `50` robot demos on Pull Curtain (`53.33%` vs `56.67%`) at **`76.36%` less collection labor** (`33.30` vs `140.85` person-seconds). Limited by `1.49 s/frame` offline optimization, residual alignment instability, and task-specific policies.

## Integration Principle for the Centroid Wiki

- Keep all Party OS upstream-repo and paper-derived pages tagged `evidence_tier: literature-claim` (distinguishing `upstream-fork` code from paper/article/spec-only works and `roadmap-only` placeholders) until locally reproduced and verified in simulation (`sim-validated`) or inspected in a local checkout (`code-inspected`).
- Keep third-party dataset catalogs (`47` in `Party_OS` vs `48` in Ark Nexus including `HiPHI` vs `12` in `hhtools`) strictly inside [Humanoid Motion & Manipulation Corpora](../datasets/humanoid-motion-and-manipulation-corpora.md), never presenting corpora as shipped controllers.
