# DLN Centroid Humanoid Wiki Index

Content-oriented catalog of the DynamiX Loop organization knowledge base. **Agents: read this index and [overview.md](overview.md) before scanning individual pages or sibling repositories.** See [SCHEMA.md](SCHEMA.md) for frontmatter, evidence tiers, and typed graph rules.

## Control & Navigation

- [Everyday Prompts & Obsidian Guide](GUIDE.md) — Practical quickstart, 5 daily prompts, and preconfigured Obsidian vault guide.
- [Wiki Dashboard (Obsidian Base)](dashboard.base) — Native Obsidian 1.12 Bases views over YAML frontmatter (`All Wiki Pages`, `By Evidence Tier`, `Core Stack Cards`, `Triage & Stale Watch`).
- [Humanoid Stack Map (Obsidian Canvas)](architecture.canvas) — Interactive visual map of pipeline stages, handoffs, embodiments, methods, and benchmarks.
- [Centroid Overview](overview.md) — Organization-wide architectural synthesis across all 9 DynamiX Loop humanoid tracks.
- [Wiki Schema](SCHEMA.md) — Compiler contract, 5-tier consolidation lifecycle, humanoid grounding rules, and privacy guard.
- [Operation Log](log.md) — Chronological append-only ledger of `bootstrap`, `ingest`, `sync-repo`, `crystallize`, `query`, `lint`, and `promote` operations.
- [Raw Sources Guide](raw/README.md) — Immutability, Zotero/BibTeX receipts, and local `.local/` dropzone rules.

## Projects (`projects/`)

- [Project: Menagerie Lite](projects/menagerie-lite.md) — `[project | code-inspected | high]` Shared MuJoCo 3.11.0 robot/sensor catalog (`lumo`, `unitree_g1`, `realsense_d435i`) and derivation scripts (`menagerie_lite@1ff2506`).
- [Project: Motion Studio](projects/motion-studio.md) — `[project | code-inspected | high]` Stage 1 adapter-first motion retargeting workbench (`UMR`, `hhtools`, `ProtoMotions`, `pyroki`, `hiphi2smplx`) (`motion_studio@83fbe0f`).
- [Project: MimicPortal](projects/mimic-portal.md) — `[project | sim-validated | high]` Stage 2 whole-body motion tracking, 137-model Lumo ablation study, and raw-input ONNX export (`mimic_portal@5dfda1d`).
- [Project: Simulation and Deployment (RL Deploy)](projects/simulation-and-deployment.md) — `[project | code-inspected | medium]` Immediate-priority Stage 3 sim-to-sim parity, deployment validation gates, and hardware boundary (`rl_deploy` unattached at baseline).
- [Project: Broader DynamiX Loop Humanoid Research Tracks](projects/humanoid-research-tracks.md) — `[project | literature-claim | medium]` Motion generation (`Kimodo`, `MotionBricks`, `PredActor`), primitives (`UFO`, `GPC`, `SMP`), perception/interaction (`P-BFM`, `I-BFM`), `INTACT-JEPA`, `SADL`, and Task Intelligence.

## Embodiments (`embodiments/`)

- [Embodiment: Dobot Lumo (29-DoF Fixed-Head & Dex3-1 Variants)](embodiments/lumo-29dof.md) — `[embodiment | code-inspected | high]` Truth table across `lumo.xml`, `lumo_mjlab.xml` (`nq=36, nv=35, nu=0`), `lumo.urdf`, `lumo_with_hands.xml`, and MimicPortal BeyondMimic armature-PD overrides.
- [Embodiment: Unitree G1, RoboParty RP1 & RealSense D435i](embodiments/unitree-g1-and-rp1.md) — `[embodiment | code-inspected | high]` Cross-project reference models (`g1.xml` position vs `box_feet` torque, `rp1` / `rp1_dh116s`, and `d435i.xml`).

## Concepts (`concepts/`)

- [Concept: Humanoid Motion Retargeting Methods (UMR, PyRoki & hhtools)](concepts/motion-retargeting-methods.md) — `[concept | code-inspected | high]` Surface correspondence (`UMR`), kinematic optimization (`PyRoki`), `hhtools` modes, fixed-head/Dex3-1 caveats, and 8-paper Zotero map.

## Comparisons (`comparisons/`)

- [Comparison: SuperMimic vs. PartyMimic vs. DobotMimic (Dobot Lumo)](comparisons/supermimic-vs-partymimic-vs-dobotmimic.md) — `[comparison | sim-validated | high]` 110-clip held-out benchmark (`64.4 mm` link RMSE), 10 ablation categories, somersault specialists, and `100-1,000 N` push recovery.

## Datasets (`datasets/`)

- [Datasets: Humanoid Motion, Manipulation & Agent Corpora](datasets/humanoid-motion-and-manipulation-corpora.md) — `[dataset | code-inspected | high]` MimicPortal `154k -> 118k -> 11.2k` 50 Hz Lumo pipeline across 5 sources plus the 48-dataset DLN catalog.

## Pipeline Handoffs (`handoffs/`)

- [Handoff: Motion Studio -> Mimic Portal](handoffs/motion-studio-to-mimic-portal.md) — `[handoff | code-inspected | high]` `MotionArrays` (`wxyz`, MJCF joint order, 50 Hz `quat_slerp`) vs Motion Studio retargeting exports and open standardization gaps.
- [Handoff: Mimic Portal -> RL Deploy](handoffs/mimic-portal-to-rl-deploy.md) — `[handoff | code-inspected | high]` `DeployBlink` (`joint`) vs `DeploySparse5` ONNX tensor contracts, BeyondMimic `kp`/`kd`/`action_scale`, and sim-to-sim parity criteria.

## Source Cards (`sources/`)

- [Source: DynamiX Loop Organization Baseline (2026-12-07)](sources/org-baseline-2026-12-07.md) — `[source | code-inspected | high]` Initial baseline compilation from `dynamix_loop_nexus@a607131`, `menagerie_lite@1ff2506`, `motion_studio@83fbe0f`, and `mimic_portal@5dfda1d`.
