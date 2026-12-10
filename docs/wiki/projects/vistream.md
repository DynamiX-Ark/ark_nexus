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
  - "https://arxiv.org/html/2610.14067"
  - "https://arxiv.org/html/2610.14067v1"
  - "https://mufanmufan.github.io/hitter-to-player/"
  - "https://roboparty.com/articles/icra-2026-vla"
  - "https://github.com/Roboparty/RP1 (README.md)"
  - "https://api.github.com/repos/Roboparty/RP1/readme"
  - "../raw/papers/2026-12-10-hitter-to-player-paper.md"
sources_inaccessible:
  - "https://lab.roboparty.com/en/projects/vistream (404)"
maturity: "upstream-fork"
supersedes: []
superseded_by: null
repo_refs: {}
sources:
  - "../sources/party-os-vistream.md"
  - "../sources/party-os-catalog-2026.md"
  - "../sources/paper-vistream.md"
  - "../sources/paper-hitter-to-player.md"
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
  - `From Hitter to Player` (`arXiv:2610.14067v1`, detailed below): Targets a **Unitree G1** (`29` actuated joints, `50 Hz` whole-body controller $\pi_L$, `100 Hz` external ball tracker + MoCap human planar $xy$) using a 3-stage hierarchy with a persistent continuous landing-target boundary.
  - `RP_VLA / SNAP-RL` (`roboparty.com/articles/icra-2026-vla`): Bimanual long-horizon VLA manipulation in the ICRA 2026 AgiBot World Challenge using OOD heuristic reset, sparse-anchor GP latent noise guidance (`SNAP-RL`), action-chunk truncation + temporal downsampling, and `5:1` sim:real data ratio.

---

## From Hitter to Player: Competitive Humanoid Table Tennis (`arXiv:2610.14067v1`, `literature-claim`)

*Authors*: Fanrong Dong, Ziyi Sun, Ziqi Han, Junhan Sun, Lei Ye, Zetong Jing, Hao Zhao, Shaoxun Liu, Rongrong Wang (Zhejiang Univ., Ocean Univ. of China, Tongji Univ., Shanghai Innovation Inst., Tsinghua Univ., RoboParty Lab; `2026-10-07`). No public code is released (`"Code Soon"` on project site); all metrics below are `literature-claim` from `arXiv:2610.14067v1` and `mufanmufan.github.io/hitter-to-player/`.

### Strategic-to-Motor Interface & Three-Stage Separation

At stroke event $k$ (in a canonical near-side table frame, with Player B rotated by $R = \operatorname{diag}(-1, -1, 1)$), the strategic policy $\pi_H$ maps stroke-level state $\mathbf{s}_k \in \mathbb{R}^{21}$ to a discrete region $z_k \in \{0, \ldots, 8\}$ and continuous landing target $\mathbf{g}_k \in \mathbb{R}^2$ (m), which is held fixed throughout stroke $k$ and conditions both the model-based strike planner $\mathcal{P}$ and the learned motor controller $\pi_L$ (**Eq. 1**):

$$z_k \sim \pi_H(\cdot \mid \mathbf{s}_k), \qquad \mathbf{g}_k = \mathbf{c}_{z_k} + \boldsymbol{\epsilon}_k$$
$$\mathbf{u}_t = \mathcal{P}(\hat{\mathbf{b}}_t, \mathbf{g}_k), \qquad \mathbf{a}_t = \pi_L(\mathbf{x}_t^L, \mathbf{u}_t, \mathbf{g}_k), \qquad \mathbf{q}_t^{\mathrm{cmd}} = \operatorname{clip}\!\left(\mathbf{q}^{\mathrm{default}} + \boldsymbol{\alpha}_a \odot \mathbf{a}_t\right)$$

Opponent position enters **only** $\pi_H$, maintaining an explicit isolation boundary so $\pi_L$ cannot learn opponent-conditioned placement directly.

1. **Stage I — Landing-Target-Conditioned Motor Control**:
   - **Ball State Estimation**: Planner $\mathcal{P}$ fits velocity by least-squares over **`9` measured positions** from a **`100 Hz`** buffer (`~80 ms` span); $\pi_L$ and $\pi_H$ observations use the **`5` latest positions** (`~40 ms` span, decoupled from the `50 Hz` control rate; padded at reset).
   - **Model-Based Strike Planner $\mathcal{P}$ & Aerodynamics**: Propagates $\hat{\mathbf{b}}_t$ under **gravity and quadratic drag** (explicitly **omits spin and Magnus forces**), includes table bounce, and predicts interception at a **fixed strike plane**. Searches outgoing flight duration $T$ under **net-clearance** and **racket-speed** constraints; an impact model derives desired racket position $\mathbf{p}_r^*$ (m), velocity $\mathbf{v}_r^*$ (m/s), unit normal $\mathbf{n}_r^*$, strike time $t_s^*$ (s), and a **locked stroke base target**. Stage I randomizes ball mass and samples continuous targets across direct, endline-bounce, and sideline-bounce feeds.
   - **Unitree G1 Controller $\pi_L$ & Motor Reward (Eq. 2)**: `50 Hz` observation-normalized MLP with **ELU** hidden widths **`[512, 256, 128]`** mapping a **`130`-D observation** (`x_t^L` proprioception/ball history/prev action, task-relative planner refs `u_t` with time-to-strike and plan validity, direct target `g_k`) to a **`29`-D** dimensionless action $\mathbf{a}_t$. Joint targets apply joint-wise scales $\boldsymbol{\alpha}_a$ (rad) over $\mathbf{q}^{\mathrm{default}}$, clip to $[\mathbf{q}^{\mathrm{soft,min}}, \mathbf{q}^{\mathrm{soft,max}}]$, and track via joint-level **PD control** ($\mathbf{q}$ in rad, $\dot{\mathbf{q}}$ in rad/s; exact numeric $k_p/k_d$ gains, $\boldsymbol{\alpha}_a$, and joint ordering are omitted from the paper). Trained via **Eq. (2)**:
     $$r_t^L = \sum_{G \in \mathcal{G}} \sum_{j \in \mathcal{J}_G} w_j r_{j,t} + \lambda_{\mathrm{AMP}}(n) r_t^{\mathrm{AMP}}$$
     spanning four groups $\mathcal{G} = \{\text{task}, \text{strike}, \text{body}, \text{safety}\}$ plus a scheduled training-only Adversarial Motion Prior ($\mathrm{AMP}$) term (no opponent-position term).
2. **Stage II — Interaction-Driven Motor Self-Play**:
   - Dual-G1 canonical rally simulation (independent dynamics, control, sensing, ball history, and planner state per player; legal handover requires racket contact, net crossing, and first landing on opponent half). Player A trains via PPO against a periodic lagged snapshot of Player A's motor actor and obs normalizer, while landing targets remain **sampled independently of opponent position** to adapt execution to rally-generated launch states without tactical bias.
3. **Stage III — Frozen-Motor Strategic Self-Play**:
   - Freezes $\pi_L$, its observation normalizer, $\mathcal{P}$, and PD control on both sides. $\pi_H$ receives **`21`-D state $\mathbf{s}_k$** (`15`-D for `5` ball positions, `2`-D self base $xy$, `2`-D opponent base $xy$, `2`-D previous target $\mathbf{g}_{k-1}$ including jitter) and outputs a **9-way categorical** region over depths **`{0.35, 0.75, 1.10} m`** $\times$ lateral **`{-0.45, 0, 0.45} m`** (`±0.05 m` depth / `±0.07 m` lateral training jitter; `0` at eval).
   - Event transitions trigger at point reset and at the end of the **first motor step registering opponent racket contact** (samples may straddle contact), linking same-player successor decisions for GAE.
   - **Strategic PPO**: Observation-normalized actor/critic MLPs (`[256, 256, 128]` ELU), `lr = 3e-4`, `γ = 0.99`, GAE `λ = 0.95`, clip `0.2`, `4` epochs, `4` minibatches, `32,768` transitions/update; curriculum starts against Center/Random then lagged learner snapshot refreshed every **`50` PPO updates**. Reward: `+1` win / `-1` loss, `+0.02` legal return, plus `+0.02` in-region legal landing bonus linearly decayed to `0` over the first `2,000` PPO updates (zero handcrafted tactical terms).

### Benchmarks, Ablations & Paper-Reported Hardware Validation (`literature-claim`)

- **Capability Positioning (Table I)**: Unlike `HITTER`, `PACE`, and `SMASH` (which all use whole-body learned WBC with consecutive returns, and only `SMASH` uses onboard vision), `From Hitter to Player` uses external vision/MoCap and uniquely demonstrates **target-conditioned landing** + **learned target strategy**.
- **Continuous Target Realization (RQ1)**: Simulation achieves **`99.2%`** legal first landings, **`94.3%`** within **`30 cm`**, and **`15.0 ± 8.4 cm`** pooled error (mean ± sample SD across `9` targets). On hardware (conditional on legal first opponent-half landings using a **`45 cm`** tolerance, not measuring end-to-end return rate), the project website reports **`69.3%`** within `45 cm` and **`36.7 ± 17.1 cm`** error.
- **Matched-Budget Continuation Ablation (RQ2, `30,000` rallies × `8` seeds, `±1` SEM)**: From the same Stage-I checkpoint with identical PPO updates, steps, rewards, planner, network, and LR schedule, Stage-II interaction-driven self-play achieves consistently higher rally landing accuracy and legal-return rate across stroke depth than both Stage I and matched-budget prescribed continuation.
- **Matched-Execution Strategic Cross-Play (RQ3, `8` seeds × `200` points/pair, $\boldsymbol{\epsilon}_k = \mathbf{0}$)**: Sharing the frozen motor stack, learned $\pi_H$ wins **`88.9 ± 1.4%`** vs. Center ($\mathbf{c}_4 = (0.75, 0)$ m), **`81.9 ± 2.0%`** vs. Random, and **`73.1 ± 4.3%`** vs. opponent-aware Away. Controlled sensitivity interventions (`500` samples/panel, RQ4) shift target choice roughly opposite opponent lateral position and opposite previous target.
- **Paper-Reported Real-World Unitree G1 Play (`literature-claim`, Sec. VII-F)**: Deploying the frozen motor stack + $\pi_H$ with `100 Hz` external ball tracking and motion-captured human planar $xy$ supports complete **11-point games** against a recreational human opponent with multi-stroke forehand and backhand rallies (`11–4`, `11–6`, `11–9` in paper; see warning below).
- **Author-Stated Limitations (Sec. VIII-B)**: External ball tracking & MoCap (no onboard vision); no spin or Magnus forces; `9`-region discretization; planar $xy$ opponent representation (no pose, intent, or persistent opponent model); fixed serve target; real-world tests against only one recreational opponent.

> [!WARNING] Paper vs. Website, `RP1/README.md` & `Party_OS` Discrepancies (`From Hitter to Player`)
> - **Match count & scores**: `arXiv:2610.14067v1` (Sec. VII-F & Fig. 7 caption) reports **three** 11-point human–robot games (`11–4`, `11–6`, `11–9`), whereas the project website (`mufanmufan.github.io/hitter-to-player/`) displays **four** games (`01 11:4`, `02 11:5`, `03 11:6`, `04 11:7`).
> - **Hardware error summary**: The website explicitly prints conditional hardware metrics (`69.3%` within `45 cm`, `36.7 ± 17.1 cm`), whereas the arXiv v1 body text states the `45 cm` tolerance and plots Fig. 3(b) without printing those aggregate hardware numbers in text.
> - **Embodiment & venue attribution in `RP1/README.md`**: `Roboparty/RP1/README.md` lists `From Hitter to Player` under RP1 papers as `*ICRA*`, even though `arXiv:2610.14067v1` (`2026-10-07`) states no accepted venue, deploys on **Unitree G1** (not RP1), omits numeric PD gains/action scales, and keeps code unreleased (`"Code Soon"`).
> - **Portal omission**: Absent from `Roboparty/Party_OS`, `roboparty.com/documents/party-os`, and `lab.roboparty.com`.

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
| **`From Hitter to Player`** *(Paper-only, `literature-claim`)* | Sim `9` targets (`30 cm`), matched frozen-motor cross-play (`8×200` pts), real G1 matches | Sim **`99.2%`** legal / **`94.3%`** `<=30 cm` (**`15.0 ± 8.4 cm`**); website HW **`69.3%`** `<=45 cm` (**`36.7 ± 17.1 cm`**); wins **`88.9 ± 1.4%`** (Center), **`81.9 ± 2.0%`** (Random), **`73.1 ± 4.3%`** (Away) | `arXiv:2610.14067v1` Sec. VII reports **3** 11-pt games (`11–4, 11–6, 11–9`) vs. **4** (`11:4–11:7`) on website; HW accuracy is conditional on legal first landings. |
| **`RP_VLA / SNAP-RL`** *(Article-only)* | ICRA 2026 AgiBot World Challenge (`526` teams) | **2nd overall** in Reasoning-to-Action; **1st** on `Restocking & Organizing Shelves` and `Sorting Packages Continuous` | `roboparty.com/articles/icra-2026-vla`. |

### Released vs. Unshipped Artifacts

- **Released (`VIStream`)**: `core-code-20261014` source package (`core/` with `VIStream`, `lingbot-map`, `DROID-SLAM`, `pypose`, `DPVO`, `native_stage` vendor sources, `evaluation/`, `validate_source.py`) + static website replay data.
- **Unshipped / Excluded**: Model checkpoints, KITTI/EuRoC/TUM-VI/Oxford datasets, precompiled CUDA/native binaries, offline container/environment, precomputed predictions (`VIStream`), public code for `From Hitter to Player`, and public repo/weights for `RP_VLA / SNAP-RL`.

---

## Provenance & Source Cards

- [Source Paper: VIStream (`VIStream-paper.pdf`)](../sources/paper-vistream.md)
- [Source Paper: From Hitter to Player (`arXiv:2610.14067v1`)](../sources/paper-hitter-to-player.md)
- [Source: VIStream & Unlisted RP1/VLA Literature Cross-References](../sources/party-os-vistream.md)
- [Source: RoboParty Party OS Catalog & Org Inventory](../sources/party-os-catalog-2026.md)
