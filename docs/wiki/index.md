# Ark Nexus Centroid Humanoid Wiki Index

Content-oriented catalog of the DynamiX Ark organization knowledge base. **Agents: read this index and [overview.md](overview.md) before scanning individual pages or sibling repositories.** See [SCHEMA.md](SCHEMA.md) for frontmatter, evidence tiers, and typed graph rules.

## Control & Navigation

- [Everyday Prompts & Obsidian Guide](GUIDE.md) — Practical quickstart, 5 daily prompts, and preconfigured Obsidian vault guide.
- [Wiki Dashboard (Obsidian Base)](dashboard.base) — Native Obsidian 1.12 Bases views over YAML frontmatter (`All Wiki Pages`, `By Evidence Tier`, `Core Stack Cards`, `Triage & Stale Watch`).
- [Humanoid Stack Map (Obsidian Canvas)](architecture.canvas) — Interactive visual map of pipeline stages, handoffs, embodiments, methods, and benchmarks.
- [Humanoid Control Map (Obsidian Canvas)](humanoid-control-know-how.canvas) — Interactive 6-pillar learning & engineering map from actuator dynamics to BPTT, BFMs, and Sim2Real deployment.
- [Centroid Overview](overview.md) — Organization-wide architectural synthesis across all 9 DynamiX Ark humanoid tracks.
- [Wiki Schema](SCHEMA.md) — Compiler contract, 5-tier consolidation lifecycle, humanoid grounding rules, and privacy guard.
- [Operation Log](log.md) — Chronological append-only ledger of `bootstrap`, `ingest`, `sync-repo`, `crystallize`, `query`, `lint`, and `promote` operations.
- [Raw Sources Guide](raw/README.md) — Immutability, Zotero/BibTeX receipts, and local `.local/` dropzone rules.

## Projects (`projects/`)

- [Project: Menagerie Lite](projects/menagerie-lite.md) — `[project | code-inspected | high]` Shared MuJoCo 3.11.0 robot/sensor catalog (`lumo`, `unitree_g1`, `realsense_d435i`) and derivation scripts (`menagerie_lite@1ff2506`).
- [Project: Motion Studio](projects/motion-studio.md) — `[project | code-inspected | high]` Stage 1 adapter-first motion retargeting workbench (`UMR`, `hhtools`, `ProtoMotions`, `pyroki`, `hiphi2smplx`) (`motion_studio@83fbe0f`).
- [Project: MimicPortal](projects/mimic-portal.md) — `[project | sim-validated | high]` Stage 2 whole-body motion tracking, 137-model Lumo ablation study, and raw-input ONNX export (`mimic_portal@5dfda1d`).
- [Project: Simulation and Deployment (RL Deploy)](projects/simulation-and-deployment.md) — `[project | code-inspected | medium]` Immediate-priority Stage 3 sim-to-sim parity, deployment validation gates, and hardware boundary (`rl_deploy` unattached at baseline).
- [Project: Broader DynamiX Ark Humanoid Research Tracks](projects/humanoid-research-tracks.md) — `[project | literature-claim | medium]` Organization capability-track hub cross-linking Party OS modules, verifying external upstream `Kimodo` (`arXiv:2603.15546`), `MotionBricks` (`arXiv:2604.24833`), and `EgoHumanoid / V2` (`arXiv:2602.10106`, `arXiv:2609.37181`) against Party OS's unlinked `Ego Humanoid`, and flagging the 6 Ark Nexus-only names (`PartyDojo`, `MotionBricks`, `GPC`, `SMP`, `MimicAll`, `Kimodo`).
- [Project: PartyMimic](projects/party-mimic.md) — `[project | literature-claim | high]` Shipped first-party `Roboparty/PartyMimic` (`fork=False`, MIT) BPTT whole-body tracker with `.pt`/`.onnx` checkpoints and `sparse5` VLM interface (upstream of `MimicPortal`; missing on `roboparty.com`).
- [Project: MimicLite](projects/mimic-lite.md) — `[project | literature-claim | high]` `Roboparty/MimicLite` (`fork=False`) landing meta-repo wrapping 4 external `EGalahad`/`Agent-3154` (`GPL-3.0`) PPO / PPO-ROA repos plus `mimic-lite.pdf`.
- [Project: UFO & TeCH](projects/ufo-bfm.md) — `[project | literature-claim | high]` Shipped first-party `Roboparty/UFO` (`fork=False`, CC BY-NC 4.0) unsupervised `FB-CPR-Aux` & contrastive `TeCH` (`--agent tech`), `UFO.pdf`, and HF `G1` `FB` weights; `roboparty.com/articles/tech` + `TECH.pdf` serve as standalone preview.
- [Project: PredActor (Predictive Action Diffusion)](projects/predactor.md) — `[project | literature-claim | medium]` `Roboparty/PredActor` (`fork=True`, `0/0` mirror of `MasterYip/PredActor`, MIT) action-diffusion code, `diffusion_deploy/`, `arXiv:2609.24840`, and HF artifacts (DAgger unshipped).
- [Project: I-BFM (Interactive Behavioral Foundation Model)](projects/i-bfm.md) — `[project | literature-claim | medium]` Shipped first-party `Roboparty/I-BFM-Code` (`fork=False`, CC BY-NC 4.0) training/MuJoCo + G1 Carry deploy, `arXiv:2610.06129`, and HF replay (Push/Kick/RP1 deploy unshipped).
- [Project: P-BFM (Perceptive Behavioral Foundation Models)](projects/p-bfm.md) — `[project | literature-claim | medium]` Shipped first-party `Roboparty/P-BFM` (`fork=False`, CC BY-NC 4.0) depth-conditioned `FB` training/eval code and `arXiv:2610.15833` (local CLI weights and real-robot controller excluded).
- [Project: INTACT (INTACT-JEPA)](projects/intact-jepa.md) — `[project | literature-claim | high]` `Roboparty/INTACT-JEPA` (`fork=True` frozen `v1` preview) vs active upstream `zju3dv/INTACT-JEPA` (MIT) 2D/tabletop JEPA code, `arXiv:2607.26056`, and HF (ClickBell Piper scripts & humanoid embodiments unshipped).
- [Project: SADL (Supply And Demand Loss)](projects/sadl.md) — `[project | literature-claim | high]` `Roboparty/SADL` (`fork=True`, `behind=1` of `zju3dv/SADL`, MIT) world-model code, `arXiv:2611.21596`, and HF (SSL/classification code & humanoid runs unshipped; missing on `roboparty.com`).
- [Party OS: hhtools, GMR & GVHMR (Retargeting & Video Motion Recovery)](projects/hhtools-and-retargeting.md) — `[project | literature-claim | high]` Shipped `Roboparty/human-humanoid-tools` (`fork=False`, Apache-2.0, CLI/WebUI/MCP/GUI), `Roboparty/GMR` (modified copy of `YanjieZe/GMR`; `arXiv:2510.02252` + `TWIST` `arXiv:2505.02833`), and external `zju3dv/GVHMR`.
- [Party OS: RoboHome & Scene2Sim (Whole-Home & Real-to-Sim Scene Generation)](projects/robohome-and-scene2sim.md) — `[project | literature-claim | high]` Shipped `Roboparty/RoboHome` scene-gen code + `arXiv:2611.37700` (asset pool/HF/traj-exec unshipped) and unlisted `Roboparty/Scene2Sim` Real2Sim code + HF Space.
- [Party OS: RoboRAS (Unified Calibration & SAEP Domain Randomization)](projects/roboras.md) — `[project | literature-claim | high]` Shipped `Roboparty/RoboRAS` (`fork=False`, Noncommercial) calibration & `SAEP` 16-D DR solver + `arXiv:2612.12589` (unlisted in portals; raw captures/RP1 artifacts external).
- [Project: RoboParty Hardware Platforms & Robot Stacks (RP1, RPO, ROMOMO, RP Hand)](projects/roboparty-hardware-platforms.md) — `[project | literature-claim | high]` Shipped `RP1` (plus 58-page `RP1.3 White Paper` & 5-way spec-drift audit), `roboto_origin`, `rp_dexhand`, `robolab`, `roboparty_train`/`deploy`, `Roboparty/legged_lab` copy, and `14` driver forks; specs-only `ROMOMO`.
- [Project: RoboParty Agent & RSI Infrastructure (LabWeft, roboparty_mcp, roboparty_skills)](projects/roboparty-agent-infra.md) — `[project | literature-claim | high]` Shipped operator/verification tools `LabWeft` (MIT), `roboparty_mcp` (GPL-3.0), and `roboparty_skills` (GPL-3.0), unlisted in portals and distinct from `roadmap-only` `Agent RSI`.
- [Project: VIStream (with RP1/VLA Paper Cross-References)](projects/vistream.md) — `[project | literature-claim | high]` External `CN-MingZheLiu/vistream` (`core/` source-only release, checkpoints/CUDA bins excluded, unlisted in `Party_OS`), plus paper-only `From Hitter to Player` (`arXiv:2610.14067v1` full-paper analysis) and article-only `RP_VLA / SNAP-RL`.

## Embodiments (`embodiments/`)

- [Embodiment: Dobot Lumo (29-DoF Fixed-Head & Dex3-1 Variants)](embodiments/lumo-29dof.md) — `[embodiment | code-inspected | high]` Truth table across `lumo.xml`, `lumo_mjlab.xml` (`nq=36, nv=35, nu=0`), `lumo.urdf`, `lumo_with_hands.xml`, and MimicPortal BeyondMimic armature-PD overrides.
- [Embodiment: Unitree G1, RoboParty RP1 & RealSense D435i](embodiments/unitree-g1-and-rp1.md) — `[embodiment | code-inspected | high]` Cross-project reference models (`g1.xml` vs `box_feet`, `rp1` / `rp1_dh116s`, `d435i.xml`) plus `literature-claim` RP1/RPO/`DH116S` hardware specs and 7-stack G1/RP1 controller conventions.

## Concepts (`concepts/`)

- [Humanoid Control Know-How (DynamiX Ark Guide)](concepts/humanoid-control-know-how.md) — `[concept | code-inspected | high]` Six-pillar flagship handbook, `Modeling + Solving` first principles, humanoid difficulty matrix, and two Ark Nexus onboarding paths.
- [Pillar 1: Embodiment Dynamics & Actuator Modeling](concepts/embodiment-dynamics-and-actuator-modeling.md) — `[concept | code-inspected | high]` Floating-base physics, two-stage reflected inertia (`J_arm`), `mj_fullM` verification, BeyondMimic `10 Hz` PD gains, and Lumo derivation.
- [Pillar 2: Model-Based Humanoid Control & Estimation Intuition](concepts/model-based-humanoid-control.md) — `[concept | literature-claim | high]` `OCP` (`DDP/iLQR` vs `NLP/SQP/QP`), `LIP+ZMP`, `SLIP+VMC`, `WBD+WBC`, `SRBD+MPC`, `CD+NMPC` (`A_G(q)`), `Foot Odom + IMU` KF, and surviving intuition.
- [Pillar 3: Humanoid Motion Retargeting & Corpus Curation](concepts/motion-retargeting-methods.md) — `[concept | code-inspected | high]` Canonical `SMPL/H/X` pipeline, `PHC/GMR/OmniRetarget` tradeoffs, active Ark Nexus `UMR`/`PyRoki`/`hhtools` studies, and `154k -> 11.2k` jump filtering.
- [Pillar 4: Model-Free RL Locomotion & Imitation](concepts/rl-locomotion-and-imitation.md) — `[concept | literature-claim | high]` `PPO-Clip`, `Teacher-Student/DAgger`, `DreamWaQ`, `PIE`, `Attention Foothold`, `DeepMimic`, and `AMP` (`±0.9` vs `±0.2` diagnostic & mode collapse).
- [Pillar 5: Differentiable World Models (BPTT) & Behavior Foundation Models](concepts/world-models-bptt-and-bfm.md) — `[concept | sim-validated | high]` `SuperMimic`/`DobotMimic` `SHAC/BPTT` recipes (`126` ablations), `Multi-Teacher BFM`, `SONIC` scaling, `FB/BFM-Zero`, and `UFO`.
- [Pillar 6: Sim2Real, Latency & Deployment Parity Engineering](concepts/sim2real-and-deployment-engineering.md) — `[concept | code-inspected | high]` Integrator/contact gaps, `--act_lag 1,4` DR, raw-input `DeployBlink`/`DeploySparse5` ONNX contracts, and Ark Nexus's 3-gate parity ladder.

### Party OS Taxonomy & Systems (`concepts/`)

- [Party OS Architectural Taxonomy & DynamiX Ark Roadmap Map](concepts/party-os-map.md) — `[concept | literature-claim | high]` Master cross-reference mapping RoboParty's 3-system division (`S2 -> S1 -> S0 -> Hardware` + `S2 -> S0` bypass) and Party Infra onto DynamiX Ark's 5-direction roadmap across all 19 project pages.
- [System 0: Physical Control](concepts/system-0-physical-control.md) — `[concept | literature-claim | high]` Motion Control + Interaction & Perception Infra (`MimicPortal` sim-validated Lumo tracker alongside `PartyMimic`, `MimicLite`, `UFO`, `PredActor`, `I-BFM`, `P-BFM`, and paper/roadmap gaps).
- [System 1: Reusable Skills (Capability Gap)](concepts/system-1-reusable-skills.md) — `[concept | literature-claim | high]` Whole-Body Manipulation Infra (`INTACT-JEPA` and `SADL` 2D/fixed-arm code with zero humanoid runs, article-only `RP_VLA / SNAP-RL`, and unshipped `GPC`/`SMP`/`VLA/WAM`).
- [System 2: Task Intelligence](concepts/system-2-task-intelligence.md) — `[concept | literature-claim | high]` Agentic Humanoid (`roadmap-only` memory/replanning/`PartyDojo`/`Agent VLN` alongside `VIStream` core code and `roboparty_mcp`/`skills` operator scaffolding via `S2 -> S0` bypass).
- [Party Infra: Shared Data, Real2Sim2Real, Deployment, Know-How & Agent RSI](concepts/party-infra.md) — `[concept | literature-claim | high]` Cross-cutting `Real2Sim2Real` (`Scene2Sim`, `RoboRAS`, `RoboHome`), retargeting (`Motion Studio`, `hhtools`, `GMR`, `GVHMR`), deployment, `47`/`48`/`12` corpora discrepancy, Know-How, and `Agent RSI` (`LabWeft`).

## Comparisons (`comparisons/`)

- [Comparison: Humanoid Control Architectures & Paradigms (Decision Atlas)](comparisons/humanoid-control-architectures-and-paradigms.md) — `[comparison | literature-claim | high]` Five system roadmaps (including Ark Nexus's decoupled stack), `LIP -> WBD` fidelity ladder, 9-paradigm BFM/BPTT matrix, and `IL vs BFM vs LLM` scaling.
- [Comparison: SuperMimic vs. PartyMimic vs. DobotMimic (Dobot Lumo)](comparisons/supermimic-vs-partymimic-vs-dobotmimic.md) — `[comparison | sim-validated | high]` 110-clip held-out benchmark (`64.4 mm` link RMSE), 10 ablation categories, somersault specialists, and `100-1,000 N` push recovery.

## Datasets (`datasets/`)

- [Datasets: Humanoid Motion, Manipulation & Agent Corpora](datasets/humanoid-motion-and-manipulation-corpora.md) — `[dataset | code-inspected | high]` MimicPortal `154k -> 118k -> 11.2k` 50 Hz Lumo pipeline across 5 sources plus the 48-dataset Ark Nexus catalog (`47` vs `48` parity) and 14 external Agentic/EQA/VLN/3D Scene benchmarks.

## Pipeline Handoffs (`handoffs/`)

- [Handoff: Motion Studio -> Mimic Portal](handoffs/motion-studio-to-mimic-portal.md) — `[handoff | code-inspected | high]` `MotionArrays` (`wxyz`, MJCF joint order, 50 Hz `quat_slerp`) vs Motion Studio retargeting exports and open standardization gaps.
- [Handoff: Mimic Portal -> RL Deploy](handoffs/mimic-portal-to-rl-deploy.md) — `[handoff | code-inspected | high]` `DeployBlink` (`joint`) vs `DeploySparse5` ONNX tensor contracts, BeyondMimic `kp`/`kd`/`action_scale`, and sim-to-sim parity criteria.

## Source Cards (`sources/`)

- [Source: DynamiX Ark Organization Baseline (2026-12-07)](sources/org-baseline-2026-12-07.md) — `[source | code-inspected | high]` Initial baseline compilation from `ark_nexus@a607131`, `menagerie_lite@1ff2506`, `motion_studio@83fbe0f`, and `mimic_portal@5dfda1d`.
- [Source: RoboParty Lab Humanoid Motion Control Know-How (2026)](sources/roboparty-motion-control-know-how-2026.md) — `[source | literature-claim | high]` Factual card for RoboParty's 6-chapter / 70-section Party OS know-how doc (`G1` `SONIC` scaling, `AMP` `±0.9` diagnostic, `DreamWaQ`/`PIE` notes).
- [Source: RoboParty Party OS Catalog & Org Inventory (2026-12-10)](sources/party-os-catalog-2026.md) — `[source | literature-claim | high]` Umbrella inventory across `Roboparty/Party_OS@e89f186`, `roboparty.com/documents/party-os`, `lab.roboparty.com`, all `86` public `Roboparty/*` repos, and `47` vs `48` datasets.
- [Source: PartyMimic Documentation & Project Page (2026-12-10)](sources/party-os-party-mimic.md) — `[source | literature-claim | high]` Factual card for `Roboparty/PartyMimic` (`MIT`), `Party_OS` `mimiclite-vs-partymimic.md`, and `lab.roboparty.com/en/projects/partymimic`.
- [Source: MimicLite Ecosystem & Technical Report (2026-12-10)](sources/party-os-mimic-lite.md) — `[source | literature-claim | high]` Factual card for `Roboparty/MimicLite` meta-repo, `EGalahad/*` + `Agent-3154/active-adaptation` sub-repos, and `mimic-lite.pdf`.
- [Source: UFO & TeCH Documentation and Technical Reports (2026-12-10)](sources/party-os-ufo-bfm.md) — `[source | literature-claim | high]` Factual card for `Roboparty/UFO` (`FB` + `TeCH`), `UFO.pdf`, `roboparty.com/articles/tech`, and `TECH.pdf`.
- [Source: Party OS — PredActor (2026-12-10)](sources/party-os-predactor.md) — `[source | literature-claim | high]` Factual card for `Roboparty/PredActor` (`0/0` mirror of `MasterYip/PredActor`), `arXiv:2609.24840`, and `diffusion_deploy/`.
- [Source: Party OS — I-BFM (2026-12-10)](sources/party-os-i-bfm.md) — `[source | literature-claim | high]` Factual card for `Roboparty/I-BFM-Code` (`LeCAR-Lab/BFM-Zero` lineage), `arXiv:2610.06129`, and `deploy/g1_carry_box_166m/`.
- [Source: Party OS — P-BFM (2026-12-10)](sources/party-os-p-bfm.md) — `[source | literature-claim | high]` Factual card for `Roboparty/P-BFM`, `arXiv:2610.15833`, and `roboparty.github.io/P-BFM/`.
- [Source: INTACT (INTACT-JEPA) Paper, Repos & Party OS Docs (2026-12-10)](sources/party-os-intact-jepa.md) — `[source | literature-claim | high]` Factual card capturing `Roboparty/INTACT-JEPA` (`v1`) vs `zju3dv/INTACT-JEPA` (`v2`) divergence and `arXiv:2607.26056`.
- [Source: SADL Paper, Repos & RoboParty Lab Page (2026-12-10)](sources/party-os-sadl.md) — `[source | literature-claim | high]` Factual card for `Roboparty/SADL` (`behind=1` of `zju3dv/SADL`), `arXiv:2611.21596`, and `lab.roboparty.com/en/projects/sadl`.
- [Source: Party OS hhtools, GMR & GVHMR Documentation and Paper Survey](sources/party-os-hhtools-and-retargeting.md) — `[source | literature-claim | high]` Factual card for `Roboparty/human-humanoid-tools`, `Roboparty/GMR` (`YanjieZe/GMR`), and `zju3dv/GVHMR` (`arXiv:2409.06662`).
- [Source: Party OS RoboHome & Scene2Sim Documentation and Paper Survey](sources/party-os-robohome-and-scene2sim.md) — `[source | literature-claim | high]` Factual card for `Roboparty/RoboHome` (`arXiv:2611.37700`) and unlisted `Roboparty/Scene2Sim` + HF Space.
- [Source: Party OS RoboRAS Documentation and Paper Survey](sources/party-os-roboras.md) — `[source | literature-claim | high]` Factual card for unlisted `Roboparty/RoboRAS` (`SAEP` DR & Godambe calibration) and `arXiv:2612.12589`.
- [Source: RoboParty Hardware Platforms & Robot Stacks (RP1, RPO, ROMOMO, RP Hand, robolab, legged_lab)](sources/party-os-roboparty-hardware-platforms.md) — `[source | literature-claim | high]` Factual card for `RP1`, `roboto_origin`, specs-only `ROMOMO`, `rp_dexhand`, `robolab`, `roboparty_train`/`deploy`, and `legged_lab`.
- [Source: RoboParty Agent & RSI Infrastructure (LabWeft, roboparty_mcp, roboparty_skills)](sources/party-os-roboparty-agent-infra.md) — `[source | literature-claim | high]` Factual card for unlisted `Roboparty/LabWeft`, `roboparty_mcp`, and `roboparty_skills`.
- [Source: VIStream & Unlisted RP1/VLA Literature Cross-References (2026-12-10)](sources/party-os-vistream.md) — `[source | literature-claim | high]` Factual card for `CN-MingZheLiu/vistream` (`core/`), paper-only `From Hitter to Player` (`arXiv:2610.14067`), and article-only `RP_VLA / SNAP-RL`.
- [Session: Stage 1.5 Paper Verification, Reconciliation & Wiki Cleanup (2026-12-10)](sources/session-2026-12-10-stage-1-5-paper-verification.md) — `[source | literature-claim | high]` Crystallized Stage 1.5 session card reconciling `19` paper receipts, `14` Agentic benchmarks, `RP1`/`G1` specs, paper-vs-portal discrepancies, and stray-folder migration.

### Paper Source Cards (`sources/paper-*.md`)

- [Source Paper: I-BFM (arXiv:2610.06129v1)](sources/paper-i-bfm.md) — `[source | literature-claim | high]` Single-source receipt card for *I-BFM* (`LOGO` spherical tangent-plane FB, Sec I–VI + App A).
- [Source Paper: P-BFM (arXiv:2610.15833v1)](sources/paper-p-bfm.md) — `[source | literature-claim | high]` Single-source receipt card for *P-BFM* (`ERI` depth-conditioned FB, `1,209-D` priv obs, Sec 1–6 + App A).
- [Source Paper: PredActor (arXiv:2609.24840v3)](sources/paper-predactor.md) — `[source | literature-claim | high]` Single-source receipt card for *PredActor* (`NS-DDIM` + `CFG`/`WBG` joint state–action diffusion).
- [Source Paper: MimicLite (mimic-lite.pdf)](sources/paper-mimic-lite.md) — `[source | literature-claim | high]` Single-source receipt card for *MimicLite* (`19 pp.` technical report, `PPO`/`PPO-ROA`, `0.4 m` truncation).
- [Source Paper: UFO (UFO.pdf)](sources/paper-ufo.md) — `[source | literature-claim | high]` Single-source receipt card for *UFO* (`24 pp.` technical report, `FB-CPR-Aux`, multi-robot mixing).
- [Source Paper: TeCH (TECH.pdf)](sources/paper-tech.md) — `[source | literature-claim | high]` Single-source receipt card for *TeCH* (`10 pp.` Paper-ID 18, contrastive `L_TE` trajectory embedding).
- [Source Paper: INTACT (arXiv:2607.26056v2)](sources/paper-intact-jepa.md) — `[source | literature-claim | high]` Single-source receipt card for *INTACT* (`15 pp.`, four-slot conditional action JEPA operator, `r=0.988`).
- [Source Paper: SADL (arXiv:2611.21596v1)](sources/paper-sadl.md) — `[source | literature-claim | high]` Single-source receipt card for *SADL* (`49 pp.`, `F_exc`/`F_tr`/`F_reg` supply–demand anti-collapse loss).
- [Source Paper: RoboRAS (arXiv:2612.12589v1)](sources/paper-roboras.md) — `[source | literature-claim | high]` Single-source receipt card for *RoboRAS* (Godambe calibration & `SAEP` 16-D DR).
- [Source Paper: RoboHome (arXiv:2611.37700v1)](sources/paper-robohome.md) — `[source | literature-claim | high]` Single-source receipt card for *RoboHome* (scene synthesis + `GenHOI`/`GMR`/`PartyMimic` pipeline).
- [Source Paper: GVHMR (arXiv:2409.06662v1)](sources/paper-gvhmr.md) — `[source | literature-claim | high]` Single-source receipt card for *GVHMR* (Gravity-View coordinates & 12-layer RoPE Transformer).
- [Source Paper: VIStream (VIStream-paper.pdf)](sources/paper-vistream.md) — `[source | literature-claim | high]` Single-source receipt card for *VIStream* (monocular RGB+IMU metric scale & 17-seq EuRoC/TUM-VI CI).
- [Source Paper: From Hitter to Player (arXiv:2610.14067v1)](sources/paper-hitter-to-player.md) — `[source | literature-claim | high]` Full-paper card for 3-stage G1 table-tennis hierarchy (`99.2%` sim legal, `88.9%/81.9%/73.1%` cross-play, `3` vs `4` games drift).
- [Source: Retargeting Matters — General Motion Retargeting (GMR, arXiv:2510.02252)](sources/paper-gmr.md) — `[source | literature-claim | high]` Full-paper card for non-uniform local scaling, 2-stage Mink IK, `21`-clip BeyondMimic G1 ablations, and $N=20$ user study.
- [Source: TWIST — Teleoperated Whole-Body Imitation System (arXiv:2505.02833)](sources/paper-twist.md) — `[source | literature-claim | high]` Full-paper card for online Mink IK + `RL+BC` distillation (`0.016 m` keybody, `~0.9 s` lag, `5–10 min` overheating).
- [Source: RP1 White Paper — System Design and Engineering of the RP1 Humanoid Platform (2026-10)](sources/paper-rp1-white-paper.md) — `[source | literature-claim | high]` Full 58-page technical-report card (`24/28/30/42` DoF, `FAR` hip + parallel ankle, CAN-FD/MCAP, `~900 h` module bench, 5 spec drifts).
- [Source: Paper — Kimodo (arXiv:2603.15546, 2026-12-10)](sources/paper-kimodo.md) — `[source | literature-claim | high]` Full-paper card for NVIDIA's `282M` 2-stage offline kinematic diffusion (`700 h` Rigplay, `2–5 s`, G1 ProtoMotions).
- [Source: Paper — MotionBricks (arXiv:2604.24833, 2026-12-10)](sources/paper-motionbricks.md) — `[source | literature-claim | high]` Full-paper card for NVIDIA's modular latent backbone (`350k` + `BONES-SEED`, `2 ms` RTX 5090 / `5 ms` Jetson Orin, Smart Primitives).
- [Source: Papers — OpenDriveLab EgoHumanoid & EgoHumanoid-V2 (arXiv:2602.10106, arXiv:2609.37181, 2026-12-10)](sources/paper-egohumanoid.md) — `[source | literature-claim | high]` Full-paper card for `EgoHumanoid` V1 (`18-D` co-training `31% -> 82%`) & V2 (`SONIC` + `H+K+D_s` `51.67%` zero-shot), distinct from Party OS `Ego Humanoid`.
