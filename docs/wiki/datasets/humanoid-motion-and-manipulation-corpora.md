---
title: "Datasets: Humanoid Motion, Manipulation & Agent Corpora"
type: dataset
status: active
confidence: high
evidence_tier: code-inspected
created: 2026-12-07
updated: 2026-12-10
last_verified: 2026-12-10
verified_at: 2026-12-10
maturity: "third-party-dataset"
sources_read:
  - "docs/wiki/raw/repos/2026-12-10-party-os-catalog.md"
  - "docs/wiki/raw/articles/2026-12-10-party-os-roboparty-agent-infra.md"
  - "docs/wiki/raw/articles/2026-12-10-party-os-hhtools-and-retargeting.md"
  - "docs/wiki/raw/articles/2026-12-10-party-os-i-bfm.md"
  - "docs/wiki/raw/articles/2026-12-10-party-os-p-bfm.md"
  - "docs/wiki/raw/articles/2026-12-10-party-os-predactor.md"
  - "docs/wiki/raw/articles/2026-12-10-party-os-ufo-bfm.md"
  - "docs/wiki/raw/articles/2026-12-10-party-os-party-mimic.md"
  - "docs/wiki/raw/articles/2026-12-10-party-os-mimic-lite.md"
  - "docs/wiki/raw/articles/2026-12-10-party-os-robohome-and-scene2sim.md"
  - "docs/wiki/raw/articles/2026-12-10-party-os-roboras.md"
  - "roadmap/README.md (lines 60-159)"
sources_inaccessible:
  - "https://huggingface.co/datasets/HanSj77/I-BFM-166560M-replay-buffer (210 GiB replay shards not downloaded locally)"
  - "RoboHome Hugging Face dataset and scene release (marked Coming soon; unbundled asset pool)"
  - "https://roboparty.feishu.cn/wiki/GvUxwKVeNiGa7kku6vEcvqfKn87 (302 login wall)"
supersedes: []
superseded_by: null
repo_refs:
  mimic_portal: "5dfda1d"
  ark_nexus: "a607131"
sources:
  - "../sources/org-baseline-2026-12-07.md"
  - "../sources/party-os-catalog-2026.md"
  - "../sources/party-os-roboparty-agent-infra.md"
  - "../sources/party-os-hhtools-and-retargeting.md"
  - "../sources/party-os-i-bfm.md"
  - "../sources/party-os-p-bfm.md"
  - "../sources/party-os-predactor.md"
  - "../sources/party-os-ufo-bfm.md"
  - "../sources/party-os-party-mimic.md"
  - "../sources/party-os-mimic-lite.md"
  - "../sources/party-os-robohome-and-scene2sim.md"
  - "../sources/party-os-roboras.md"
related_adrs: []
relations:
  applies_to:
    - "../embodiments/lumo-29dof.md"
    - "../embodiments/unitree-g1-and-rp1.md"
  uses:
    - "../concepts/motion-retargeting-methods.md"
---

# Datasets: Humanoid Motion, Manipulation & Agent Corpora

DynamiX Ark maintains both a **curated Lumo training/evaluation funnel** inside [MimicPortal](../projects/mimic-portal.md) and a broader **48-dataset organization catalog** in [roadmap/README.md](../../../roadmap/README.md#datasets).

## MimicPortal Lumo 29-DoF Motion Corpus

All trajectories are unified onto the 29-DoF [Dobot Lumo](../embodiments/lumo-29dof.md) skeleton at **50 Hz** root poses and joint angles:

- **Raw corpus**: `154,277` clips (`1,468.26 h`) across 5 sources.
- **Cleaning pipeline -> `117,994` clips (`969.18 h`)**:
  1. Trim anomalous start prefixes.
  2. Remove `2,575` scene-dependent clips.
  3. Drop `33,708` clips containing `~30°` joint jumps (without extra smoothing or re-retargeting).
- **Stratified training subset**: `11,193` complete trajectories (`92.12 h`), stratified (~10%) by source, motion category, and 4 duration buckets from the `111,933` training clips (`919.73 h`).
- **Held-out test set**: `110` clips (`0.88 h`) spanning flat-ground locomotion, jumping, and ground-to-stand.

| Source | Raw Clips | Retained | Train Subset | Held-Out Test |
| --- | ---: | ---: | ---: | ---: |
| `BONES-SEED` (SOMA) | `49,547` | `41,223` | `3,916` | `75` |
| `MotionDecode` (120 Hz G1 R2R) | `69,407` | `67,452` | `6,396` | `15` |
| `HIPHI55` | `35,018` | `9,299` | `880` | `14` |
| `HIPHI51` | `228` | `5` | `0` | `1` |
| `LAFAN1` | `77` | `15` | `1` | `5` |

## Broader Organization Dataset Catalog (48 Entries)

- **Motion Control (15)**: `AMASS` (SMPL-X), `LAFAN1` (BVH), `BONES-SEED` (SOMA), `100STYLE` (60 Hz BVH), `HiPHI`, `MotionDecode` (120 Hz G1 R2R), `Motion-X`, `PHUMA`, `GVHMR`, `OMOMO` (`intermimic`), `OmniContact` (90 Hz `intermimic`), `holosoma` (`meshmimic`), `PARC MS` (`meshmimic`), `Parkour Mocap` (120 Hz `meshmimic`), `any4hdmi`.
- **Manipulation (19)**: Cross-embodiment (`Open X-Embodiment`, `DROID`, `BridgeData V2`, `AgiBot World`, `RoboMIND`, `Galaxea Open-World`), Humanoid (`Humanoid Everyday`, `GR00T X-Embodiment Sim`, `Unitree open datasets` in LeRobot format), Egocentric human/hand-object (`Ego4D`, `EgoDex`, `HOT3D`, `ARCTIC`, `OakInk2`, `DexYCB`, `GigaHands`), and Sim benchmarks (`LIBERO`, `RoboCasa`, `BEHAVIOR-1K`).
- **Agent & Task Intelligence (14)**: Planning (`ALFRED`, `EgoPlan-Bench`, `RoboVQA`, `ShareRobot/RoboBrain`, `EmbodiedBench`), EQA (`EQA`, `OpenEQA`), VLN (`R2R`, `RxR`, `VLN-CE`, `HM3D`), and 3D scene QA (`ScanNet`, `ScanQA`, `SQA3D`).

## Provenance & Git Rules

- **Never commit datasets or binary motion archives** (`.npz`, `.npy`, `.bvh`, `.fbx`, `.h5`, `.pkl`) into Ark Nexus (`ark_nexus/.gitignore`).
- Always verify upstream licenses and record dataset version, retargeting configuration, and train/test splits alongside run records ([docs/runs/](../../runs/README.md)).

## Party OS Curated External Datasets & Project Corpora (`literature-claim`)

> [!IMPORTANT] Maturity & Boundary Notice: Third-Party External Benchmarks Only
> All Party OS curated datasets cataloged below are **`third-party-dataset` external evaluation benchmarks and upstream research corpora (`evidence_tier: literature-claim`) — NOT shipped RoboParty controllers, NOT bundled benchmark runners, and NOT internal DynamiX Ark datasets**. Keep them strictly separated from the `code-inspected` [MimicPortal Lumo 29-DoF Motion Corpus](#mimicportal-lumo-29-dof-motion-corpus) above and verify each upstream dataset's license terms before local ingestion.

Per the `2026-12-10` audit ([Party OS Catalog 2026](../sources/party-os-catalog-2026.md)), `Roboparty/Party_OS` (`e89f186`) lists **47** external datasets (`14` Motion Control + `19` Manipulation + `14` Agent), matching `47` of the `48` entries in [roadmap/README.md](../../../roadmap/README.md#datasets):

- **Exact `Party_OS` vs. Ark Nexus difference (`-1`)**: Ark Nexus includes **`HiPHI`** (Noitom Robotics whole-body/HOI optical mocap, consumed in `MimicPortal` `HIPHI55`/`HIPHI51` training), which is absent from `Party_OS/README.md` and `hhtools/docs/datasets.md`.
- **Tool-in-table quirk**: Both `Party_OS` and Ark Nexus list `GVHMR` (monocular video HMR tool, `zju3dv/GVHMR`) inside the Motion Control dataset table.
- **Usage column divergence**: `Party_OS` marks `LAFAN1`, `BONES-SEED`, `100STYLE`, `MotionDecode` (held-out eval), and `any4hdmi` as used in Party OS; `roadmap/README.md` marks `MimicPortal` on `LAFAN1`, `BONES-SEED`, and `100STYLE` only, whereas inspected `MimicPortal` code consumes `BONES-SEED`, `MotionDecode`, `HIPHI55`, `HIPHI51`, and `LAFAN1`.

### Agentic / EQA / VLN / 3D Scene Datasets (14 External Benchmarks)

All **14** agentic datasets achieve exact parity between `Roboparty/Party_OS` and [roadmap/README.md](../../../roadmap/README.md#agent-datasets). In Party OS, **Direction 4 (`Agentic Humanoid`)** — covering `Multi-task Decomposition (Polling & RL + SFT)`, `EQA & Task Planner`, and `Agent VLN` — remains **roadmap-only** (`Bucket C`): `Roboparty/roboparty_mcp` and `Roboparty/roboparty_skills` implement device/docs/Laya advisory tooling ([RoboParty Agent & RSI Infrastructure](../sources/party-os-roboparty-agent-infra.md)), and `CN-MingZheLiu/vistream` is an external spatial-understanding/navigation module linked from `RP1/README.md` rather than a shipped evaluation harness over these 14 benchmarks.

| # | Roadmap Category | Dataset | Task Domain & Benchmark Role | Party OS / Ark Nexus Status | Source Pointers |
| --- | --- | --- | --- | --- | --- |
| 1 | Task planning & multi-task decomposition | **ALFRED** | Simulated household tasks driven by step-by-step language instructions (`arXiv:1912.01734`) | External benchmark (`third-party-dataset`, `literature-claim`); roadmap-only in Party OS Direction 4 | [roadmap/README.md](../../../roadmap/README.md#agent-datasets), [Party OS Catalog](../sources/party-os-catalog-2026.md), [Agent Infra](../sources/party-os-roboparty-agent-infra.md), [askforalfred.com](https://askforalfred.com/) |
| 2 | Task planning & multi-task decomposition | **EgoPlan-Bench** | First-person egocentric planning benchmark for multimodal language models (`arXiv:2312.06722`) | External benchmark (`third-party-dataset`, `literature-claim`); roadmap-only in Party OS Direction 4 | [roadmap/README.md](../../../roadmap/README.md#agent-datasets), [Party OS Catalog](../sources/party-os-catalog-2026.md), [ChenYi99/EgoPlan](https://github.com/ChenYi99/EgoPlan) |
| 3 | Task planning & multi-task decomposition | **RoboVQA** | Long-horizon embodied reasoning combining robot observations and language (`arXiv:2311.00899`) | External benchmark (`third-party-dataset`, `literature-claim`); roadmap-only in Party OS Direction 4 | [roadmap/README.md](../../../roadmap/README.md#agent-datasets), [Party OS Catalog](../sources/party-os-catalog-2026.md), [robovqa.github.io](https://robovqa.github.io/) |
| 4 | Task planning & multi-task decomposition | **ShareRobot / RoboBrain** | Robot planning data annotated with affordance and trajectory labels (`arXiv:2502.21257`) | External benchmark (`third-party-dataset`, `literature-claim`); roadmap-only in Party OS Direction 4 | [roadmap/README.md](../../../roadmap/README.md#agent-datasets), [Party OS Catalog](../sources/party-os-catalog-2026.md), [superrobobrain.github.io](https://superrobobrain.github.io/) |
| 5 | Task planning & multi-task decomposition | **EmbodiedBench** | Benchmark evaluating multimodal agents acting in embodied environments (`arXiv:2502.09560`) | External benchmark (`third-party-dataset`, `literature-claim`); roadmap-only in Party OS Direction 4 | [roadmap/README.md](../../../roadmap/README.md#agent-datasets), [Party OS Catalog](../sources/party-os-catalog-2026.md), [embodiedbench.github.io](https://embodiedbench.github.io/) |
| 6 | Embodied QA (EQA) | **EQA** | Questions about simulated 3D homes requiring active embodied exploration (`arXiv:1711.11543`) | External benchmark (`third-party-dataset`, `literature-claim`); listed under `EQA & Task Planner` roadmap node | [roadmap/README.md](../../../roadmap/README.md#agent-datasets), [Party OS Catalog](../sources/party-os-catalog-2026.md), [Agent Infra](../sources/party-os-roboparty-agent-infra.md), [embodiedqa.org](https://embodiedqa.org/) |
| 7 | Embodied QA (EQA) | **OpenEQA** | Open-vocabulary embodied question answering via episodic memory or active exploration (CVPR 2024) | External benchmark (`third-party-dataset`, `literature-claim`); listed under `EQA & Task Planner` roadmap node | [roadmap/README.md](../../../roadmap/README.md#agent-datasets), [Party OS Catalog](../sources/party-os-catalog-2026.md), [Agent Infra](../sources/party-os-roboparty-agent-infra.md), [open-eqa.github.io](https://open-eqa.github.io/) |
| 8 | Scene semantics & navigation (VLN) | **R2R** | Room-to-Room language-guided navigation in scans of real indoor buildings (`arXiv:1711.07280`) | External benchmark (`third-party-dataset`, `literature-claim`); listed under `Agent VLN` roadmap node | [roadmap/README.md](../../../roadmap/README.md#agent-datasets), [Party OS Catalog](../sources/party-os-catalog-2026.md), [Agent Infra](../sources/party-os-roboparty-agent-infra.md), [bringmeaspoon.org](https://bringmeaspoon.org/) |
| 9 | Scene semantics & navigation (VLN) | **RxR** | Multilingual vision-and-language navigation instructions with dense path grounding (`arXiv:2010.07954`) | External benchmark (`third-party-dataset`, `literature-claim`); listed under `Agent VLN` roadmap node | [roadmap/README.md](../../../roadmap/README.md#agent-datasets), [Party OS Catalog](../sources/party-os-catalog-2026.md), [google-research-datasets/RxR](https://github.com/google-research-datasets/RxR) |
| 10 | Scene semantics & navigation (VLN) | **VLN-CE** | Vision-and-language navigation in continuous 3D simulation environments (`arXiv:2004.02857`) | External benchmark (`third-party-dataset`, `literature-claim`); listed under `Agent VLN` roadmap node | [roadmap/README.md](../../../roadmap/README.md#agent-datasets), [Party OS Catalog](../sources/party-os-catalog-2026.md), [jacobkrantz.github.io/vlnce](https://jacobkrantz.github.io/vlnce/) |
| 11 | Scene semantics & navigation (VLN) | **HM3D** | Habitat-Matterport 3D dataset of 1,000 large indoor environments for embodied research (`arXiv:2109.08238`) | External scene dataset (`third-party-dataset`, `literature-claim`); roadmap-only in Party OS Direction 4 | [roadmap/README.md](../../../roadmap/README.md#agent-datasets), [Party OS Catalog](../sources/party-os-catalog-2026.md), [aihabitat.org/datasets/hm3d](https://aihabitat.org/datasets/hm3d/) |
| 12 | 3D scene understanding | **ScanNet** | Annotated RGB-D reconstructions of real indoor spaces in 3D (`arXiv:1702.04405`) | External 3D benchmark (`third-party-dataset`, `literature-claim`); roadmap-only in Party OS Direction 4 | [roadmap/README.md](../../../roadmap/README.md#agent-datasets), [Party OS Catalog](../sources/party-os-catalog-2026.md), [scan-net.org](http://www.scan-net.org/) |
| 13 | 3D scene understanding | **ScanQA** | Question answering grounded directly in ScanNet 3D scenes (`arXiv:2112.10482`) | External 3D QA benchmark (`third-party-dataset`, `literature-claim`); roadmap-only in Party OS Direction 4 | [roadmap/README.md](../../../roadmap/README.md#agent-datasets), [Party OS Catalog](../sources/party-os-catalog-2026.md), [ATR-DBI/ScanQA](https://github.com/ATR-DBI/ScanQA) |
| 14 | 3D scene understanding | **SQA3D** | Situated 3D scene question answering conditioned on agent pose and orientation (`arXiv:2210.07474`) | External 3D QA benchmark (`third-party-dataset`, `literature-claim`); roadmap-only in Party OS Direction 4 | [roadmap/README.md](../../../roadmap/README.md#agent-datasets), [Party OS Catalog](../sources/party-os-catalog-2026.md), [sqa3d.github.io](https://sqa3d.github.io/) |

### Party OS Motion, Retargeting, HOI & Project Hugging Face Datasets

- **Core external motion & HOI benchmarks (`Party_OS` & `hhtools`)**:
  - **`LaFAN1`** (`lvhaidong/LAFAN1_Retargeting_Dataset`, `CC BY-NC-ND 4.0`): Used across `MimicLite` (`2.45 h` in `mimic-lite.pdf`), `PartyMimic` (`40` G1/RP1 clips via `tools/download_data.sh`), `UFO` / `P-BFM` (`40` flat-ground G1 sequences), and `I-BFM` (`30%` pretraining prior).
  - **`AMASS`**: SMPL-X optical mocap collection supported as a `mimic` adapter in `hhtools` and SMPL-X input in `GMR` (MPI SMPL/SMPL-X weights are not redistributed by `hhtools`).
  - **`BONES-SEED` (SOMA)**: Gated corpus (`bones-studio/seed`); `MimicLite` reports `288.3 h` in `mimic-lite.pdf`, while `PartyMimic` builds `10k` diversity-selected clips (`36.9 h`, `3,742` content labels, `146` motion types) plus full `--terrain` runs (`129,205` G1 / `127,702` RP1 clips). Requires `hf auth login` and separate license compliance.
  - **`100STYLE`**: `60 Hz` Xsens BVH (`CC BY 4.0`); `MimicLite` reports `18.6 h`, `PartyMimic` uses it in `rp1_dh116s` only, and `UFO`/`TeCH` evaluate full-trajectory tracking on `100-Style` (`3-4k` clips, `18-19 h`).
  - **`MotionDecode`**: `120 Hz` Unitree G1 R2R trajectories (`CMRobot/MotionDecode`, non-commercial test only); consumed by `hhtools` (`--source-fps 120` R2R adapter) and as the held-out evaluation suite in `MimicLite` (`sim2real` leaderboard: `Loco-80`, `Mani-48`, `Ground-60`, `Dance-40`) and `PartyMimic` (`Loco-80`, `Mani-48`, `Dance-40`, `Ground-60`).
  - **`OMOMO` & `OmniContact` (HOI)**: `OMOMO` (`YaojieShen/hhtools_omomo`, `intermimic` mode in `hhtools`, SMPL-X input in `GMR`) and `OmniContact` (`90 Hz` `lightcone02/OmniContact-Dataset`, `intermimic` mode in `hhtools`; also serves as a baseline in `I-BFM`).
  - **`hhtools` 12 Motion Adapters (`Roboparty/human-humanoid-tools` `docs/datasets.md`)**: Supports `AMASS`, `GVHMR`, `LAFAN1`, `100STYLE`, `Motion-X`, `PHUMA`, `SOMA`, `OMOMO`, `OmniContact-Dataset`, `holosoma`, `PARC MS`, and `MotionDecode` (omitting `Parkour Mocap`, `any4hdmi collection`, and `HiPHI`). Ships `30` demo motions only and does not redistribute datasets ([hhtools & Retargeting](../sources/party-os-hhtools-and-retargeting.md)).
- **Party OS Project Hugging Face Datasets & Assets (Outside the 47-Entry Table)**:
  - **`xuewang/UFO-MotionData` (`UFO`, `P-BFM`)**: `50 Hz` retargeted LaFAN collections (`G1`: `40` motions / `862` 10s-clipped clips; `RP1`: `55` motions / `1,166` clips; `RPO`: `56` motions / `1,168` clips). Motion data cannot be shared across robots ([UFO & TeCH](../sources/party-os-ufo-bfm.md), [P-BFM](../sources/party-os-p-bfm.md)).
  - **`HanSj77/I-BFM-166560M-replay-buffer` (`I-BFM`)**: `8` shards (`~210 GiB`) of G1 replay data; six prepared RP1 `.pkl` caches (`1,171,419,979` bytes) remain unbundled from `Roboparty/I-BFM-Code` ([I-BFM](../sources/party-os-i-bfm.md)).
  - **`MasterYip/PredActor_Artifacts` (`PredActor`)**: `152` G1-retargeted ACCAD motions (`~87 MB`), BABEL MotionCLIP embeddings (`g1-model-xyz-clip`, `542.7 MB`), frozen `RLTracker` (`87.4 MB`), and `7,600` Isaac Lab rollout trajectories ([PredActor](../sources/party-os-predactor.md)).
  - **`elijahgalahad/any4hdmi` (`MimicLite` / `any4hdmi`)**: Compact `qpos[T, nq]` float32 `.npz` + `manifest.json` (`wxyz` root quaternion) HF collection including `any4hdmi-rp1-lafan` and `any4hdmi-rp1-lafan-24dof` (excludes gated `bones-studio/seed`; [MimicLite](../sources/party-os-mimic-lite.md)).
  - **`INTACT-JEPA/INTACT` & `DavidSunok/SADL`**: Hugging Face artifact/dataset releases linked from `INTACT-JEPA` and `SADL` ([Party OS Catalog](../sources/party-os-catalog-2026.md)).
  - **`PartyMimic` shipped & training clips (`Roboparty/PartyMimic`)**: Ships `56` MIT-licensed kneeling/crawling clips (`assets/motions/kneel_crawl`, G1 + RP1) and builds a `10,745`-clip (`41 h`, `918` motion types) library adding `635` `KungFuAthlete` (Apache-2.0) and `14` `XtremeMotion` (`Perkins729/OmniXtreme`, Apache-2.0) clips alongside `LAFAN1` and `BONES-SEED` ([PartyMimic](../sources/party-os-party-mimic.md)).
  - **`RoboHome` & `Scene2Sim` Scene/Trajectory Assets**: `RoboHome` (`arXiv:2611.37700`, Noncommercial license) describes a `20K+`-scene / `60K+`-trajectory (`~750 h`, `6` tasks, `3` embodiments: Unitree G1, RoboParty RP1, Gento Luna) funnel from `80,788` RPLAN floorplans (`44,036` valid) and `120K+` assets (`19,795` runtime-qualified), but the Hugging Face release is marked **"Coming soon"** and the furniture asset pool (`RHG_LIBRARY_ROOT`, `RHG_PREPARED_ASSET_POOL`) and trajectory pipeline are unbundled (`Roboparty/RoboHome` ships `scene_workflow.py` + `5` demo floorplans). `Roboparty/Scene2Sim` exports metric Z-up `ras/scene-package/1` bundles (`scene.usda`, `scene.xml`, PBR `.glb`/`.obj`, SHA-256 `manifest.json`) consumed by `RoboHome` and `RoboRAS` ([RoboHome & Scene2Sim](../sources/party-os-robohome-and-scene2sim.md)).
  - **`RoboRAS` Real-Robot Calibration Captures (`Roboparty/RoboRAS`, `arXiv:2612.12589`)**: External `ROBORAS_DATA_DIR` capture bundles (`task.json`, `calibration.json` — e.g., RP1 `33` camera + `24` dynamic trajectory samples, AgileX Piper `137` samples, RPW1/Luna `59` views) and `s2r_artifact_rp1.npz` are unbundled under the `RoboRAS Non-Commercial Research License` ([RoboRAS](../sources/party-os-roboras.md)).
