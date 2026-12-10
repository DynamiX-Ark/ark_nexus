---
title: "Project: VIStream (with RP1/VLA Paper Cross-References)"
type: project
status: active
confidence: high
evidence_tier: literature-claim
created: 2026-12-10
updated: 2026-12-10
last_verified: 2026-12-10
verified_at: 2026-12-10
sources_read:
  - "https://github.com/CN-MingZheLiu/vistream (README.md, core/README.md, assets/reproduction-guide.txt)"
  - "https://cn-mingzheliu.github.io/vistream/ (website, assets/paper-cohort.json, assets/kitti-results.json)"
  - "https://cn-mingzheliu.github.io/vistream/assets/VIStream-paper.pdf"
  - "https://arxiv.org/abs/2610.14067"
  - "https://arxiv.org/html/2610.14067v1"
  - "https://roboparty.com/articles/icra-2026-vla"
  - "https://github.com/Roboparty/RP1 (README.md)"
sources_inaccessible:
  - "https://lab.roboparty.com/en/projects/vistream (404)"
maturity: "upstream-fork"
supersedes: []
superseded_by: null
repo_refs: {}
sources:
  - "../sources/party-os-vistream.md"
  - "../sources/party-os-catalog-2026.md"
related_adrs: []
relations:
  applies_to:
    - "../embodiments/unitree-g1-and-rp1.md"
  depends_on:
    - "../projects/humanoid-research-tracks.md"
  uses: []
  validates: []
  contradicts: []
---

# Project: VIStream (with RP1/VLA Paper Cross-References)

> [!IMPORTANT] Code Release & Evidence Status
> **Maturity**: `upstream-fork` (external repository `CN-MingZheLiu/vistream` with no local Ark Nexus checkout; `evidence_tier: literature-claim` compiled strictly from READMEs, project website data, `VIStream-paper.pdf`, `arXiv:2610.14067`, and `roboparty.com/articles/icra-2026-vla` without inspecting `.py`, `.cpp`, or `.cu` source code).
> - **VIStream (`CN-MingZheLiu/vistream`)**: **Source-only release** (`core-code-20261014` in `core/`). Checkpoints, datasets, offline environment, compiled CUDA/native libraries (`ORB-SLAM3`, `OpenCV`, `Pangolin`, `DPVO`/`DROID-SLAM`), and precomputed trajectories are **excluded**. Browser demos replay static JSON trajectories.
> - **Cross-referenced non-code works**: `From Hitter to Player` (`arXiv:2610.14067`, linked in `RP1/README.md`) is **paper-only** (no public code); `RP_VLA / SNAP-RL` (`roboparty.com/articles/icra-2026-vla`) is **article-only** (no public repo).
> - **Party OS portal discrepancy**: `VIStream` is linked in `Roboparty/RP1/README.md` (`Mingzhe Liu. *ICRA*`) but **absent** from `Roboparty/Party_OS` and `roboparty.com/documents/party-os`, and `lab.roboparty.com/en/projects/vistream` returns **`404`**.

---

## Role in DynamiX Ark & Party OS Mapping

| Dimension | Classification & Provenance |
| --- | --- |
| **Ownership & License** | **External academic repository** (`CN-MingZheLiu/vistream`, `3` stars, `license: null` in GitHub metadata; `core/licenses/` retains third-party notices for `LingBot-MAP`, `ORB-SLAM3`, `DPVO`, `DROID-SLAM`, `PyPose`, `OpenCV`, `Pangolin` without adding a blanket license grant). |
| **Party OS Division & Roadmap Track** | **System 2 (`Agentic Humanoid` -> `Scene Semantics & Navigation`)** and **System 0 (`Interaction & Perception Infra`)** for metric visual–inertial SLAM/odometry; unlisted in `Party_OS`. Cross-referenced papers correspond to **System 0 (`HOI: High-dynamic ball sports`)** (`From Hitter to Player`) and **System 1 (`VLA / WAM`)** (`RP_VLA / SNAP-RL`). |
| **DynamiX Ark Relationship** | Candidate metric localization / perception building block alongside [Unitree G1 & RoboParty RP1](../embodiments/unitree-g1-and-rp1.md) (`RP1` perception head carries D435i + 3D LiDAR + 6-axis IMU) and [Broader Research Tracks](../projects/humanoid-research-tracks.md). Not integrated into `motion_studio`, `mimic_portal`, or `rl_deploy`. |

---

## Problem Formulation & Method Architecture

Streaming visual geometric foundation models (e.g., `DUSt3R`, `VGGT`, `LingBot-Map`) recover rich local 3D geometry from RGB streams, but their camera trajectories drift and lack a persistent metric scale across tracking interruptions. `VIStream` augments frozen streaming visual geometry with a frozen monocular-inertial expert (`ORB-SLAM3` with loop closure disabled in primary runs) **without retraining either model**:

1. **Physical Frame & Persistent Metric Scale Calibration**:
   - Maps expert body poses to the calibrated camera center via `T^e_{WC,t} = T^e_{WB,t} T_{BC}` (retaining lever arm).
   - Computes per-frame visual-to-expert scale `s_t = exp(median_j (log D^v_t(u_{tj}) - log z^e_{tj}))` using `>=32` bilinear-supported pixels with visual confidence `>= 1.5`, admitting an observation when median absolute log deviation `<= log 1.5`. The first accepted `s_0` fixes persistent scale `g_0 = 1 / s_0` across subsequent tracking epochs/resets.
2. **Component-Wise Motion Admission & Visual Continuation**:
   - Within adjacent frames of the same map epoch, rotation `R_e` is admitted if angular rate `<= 8 rad/s`, and scaled translation `s_0 d_e` is admitted if fixed scale is initialized and `||d_e|| / (z^e_med * dt) <= 5 s^-1` (`>= 5` positive depths).
   - Rejected or unavailable expert components fall back independently to visual increments `[R_v, d_v]` (`B_t = B_{t-1} [R^Delta_t, d^Delta_t]`).
   - An optional frozen-depth 3D readout places local geometry via `P_t(u) = R_t(g_0 D^v_t(u) K^-1 u_bar) + g_0 p_t`.

---

## Humanoid & Sensor Physical Grounding

- **VIStream Sensor Contract**: Monocular RGB + synchronized 6-axis IMU (`a, omega`), NOT a whole-body humanoid joint controller (`nq`/`nv`/`nu` N/A). Evaluated on EuRoC (`11` seqs), TUM-VI (`6` rooms), Oxford Spires (`3` seqs, `3,840` arrivals at `~20 Hz`, `193 s`, 95th-pct gyro `36.23 / 41.93 / 37.38 deg/s`), and KITTI `00-10` (stride-6+last sampling; seq `03` lacks IMU). Reported throughput on shared `NVIDIA H20` (`Ubuntu 22.04`, `Torch 2.8.0+cu128`) is **`1.527–1.557` first outputs/s** (`2,467–2,515 s` for `193 s` Oxford sequences), which is **not real-time** relative to `20 Hz` sensor input.
- **Cross-Referenced Humanoid / Manipulation Systems (Paper/Article-Only)**:
  - `From Hitter to Player` (`arXiv:2610.14067`): Targets a real **Unitree G1** humanoid in competitive table tennis using a 3-stage hierarchy (target-conditioned motor policy -> closed-loop rally motor self-play -> frozen motor stack + stroke-level strategic target-selection self-play).
  - `RP_VLA / SNAP-RL` (`roboparty.com/articles/icra-2026-vla`): Bimanual long-horizon VLA manipulation in the ICRA 2026 AgiBot World Challenge using OOD heuristic reset, sparse-anchor GP latent noise guidance (`SNAP-RL`), action-chunk truncation + temporal downsampling, and `5:1` sim:real data ratio.

---

## Benchmark Numbers & Released vs. Unshipped Artifacts

### Reported Literature Metrics (Paper & Reproduction Guide)

| Benchmark / Cohort | Protocol & Support | Reported Result | Source & Caveats |
| --- | --- | --- | --- |
| **EuRoC (11) + TUM-VI (6) Paper Cohort** | `17` seqs x `3` reps (`51` inertial runs, `126,045` common GT frames), independent Sim(3) ATE RMSE | `LingBot-Map` **`2.0764 m`** -> `VIStream` **`0.7274 m`** (**`-64.97%`**, `95%` CI `[-2.1605, -0.6574] m`) | `VIStream-paper.pdf` / `paper-cohort.json`. Improves `15/17` seqs, `46/51` runs; TUM-VI CI crosses zero (`0.9379 -> 0.9021 m`). |
| **Persistent vs. Epoch-Local Scale** | Same `51` inertial runs, Sim(3) ATE RMSE | Epoch-local `1.2396 m` -> Persistent **`0.7274 m`** (**`-41.32%`**, `95%` CI `[-0.9932, -0.1406] m`) | `VIStream-paper.pdf` Sec. IV-C. Improves `43/51` runs, `16/17` seqs. |
| **Same-Expert SE(3) & RPE** | Same `51` runs, `117,874` metric-published frames | Direct+completion SE(3) ATE `3.5149 m` -> **`1.0779 m`** (**`-69.33%`**); adj. t-RPE `0.187749 -> 0.016901 m` (**`-91.00%`**) | `VIStream-paper.pdf` Sec. IV-G. |
| **Oxford Spires (3 seqs)** | Metric SE(3) ATE (`3,666 / 3,609 / 3,738` frames) | Visual `30.722 / 31.230 / 39.218 m` -> VIStream **`1.920 / 28.863 / 29.603 m`** | `VIStream-paper.pdf` Table IV (`Keble 04` direct expert `1.341 m`). |
| **KITTI `00-10` Repaired Rerun (`2026-10-12`)** | `11` seqs, `132` stages, offline whole-seq consistency | `LingBot-Map` `32.49 m` -> `loop off` **`15.25 m`** (`-53.06%`) / `loop on` **`9.10 m`** (`-72.00%`) | `kitti-results.json` / `core/README.md`. Status **`NOT_REPRODUCED`** vs. earlier `15.08 / 10.41 m` and separate from paper Table III (`16.52 / 9.53 m`). |
| **`From Hitter to Player`** *(Paper-only)* | Matched-execution strategic self-play + real G1 matches | Wins **`89%`**, **`82%`**, **`73%`** of points vs. center, random, away baselines; complete **11-point games** vs. human | `arXiv:2610.14067` abstract (hardware demo with forehand & backhand returns). |
| **`RP_VLA / SNAP-RL`** *(Article-only)* | ICRA 2026 AgiBot World Challenge (`526` teams) | **2nd overall** in Reasoning-to-Action; **1st** on `Restocking & Organizing Shelves` and `Sorting Packages Continuous` | `roboparty.com/articles/icra-2026-vla`. |

### Released vs. Unshipped Artifacts

- **Released (`VIStream`)**: `core-code-20261014` source package (`core/` with `VIStream`, `lingbot-map`, `DROID-SLAM`, `pypose`, `DPVO`, `native_stage` vendor sources, `evaluation/`, `validate_source.py`) + static website replay data.
- **Unshipped / Excluded**: Model checkpoints, KITTI/EuRoC/TUM-VI/Oxford datasets, precompiled CUDA/native binaries, offline container/environment, precomputed predictions (`VIStream`), public code for `From Hitter to Player`, and public repo/weights for `RP_VLA / SNAP-RL`.
