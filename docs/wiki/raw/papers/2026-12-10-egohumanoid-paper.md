# EgoHumanoid & EgoHumanoid-V2 (OpenDriveLab) + Party OS `Ego Humanoid` Verification — Full Paper Digest (arXiv:2602.10106, arXiv:2609.37181)

Sanitized immutable raw paper digest and cross-source verification compiled on `2026-12-10` from the full arXiv HTML papers (`https://arxiv.org/html/2602.10106`, `https://arxiv.org/html/2609.37181`), arXiv abstract pages (`https://arxiv.org/abs/2602.10106`, `https://arxiv.org/abs/2609.37181`), OpenDriveLab project pages (`https://opendrivelab.com/EgoHumanoid/`, `https://opendrivelab.com/EgoHumanoid-V2/`), GitHub repo metadata (`OpenDriveLab/EgoHumanoid`, `OpenDriveLab/EgoHumanoid-V2`), and official Party OS surfaces (`Roboparty/Party_OS/scripts/build_roadmap.py`, `roboparty.com/documents/party-os?doc=introduction&lang=en`, `lab.roboparty.com`). Implementation source code was not inspected.

---

## 1. Critical Verification: Party OS `Ego Humanoid` vs. OpenDriveLab `EgoHumanoid`

> [!WARNING] Independent External Framework vs. Unshipped Party OS Placeholder
> **Party OS's `Ego Humanoid` roadmap node does NOT link to or cite OpenDriveLab's `EgoHumanoid` (`arXiv:2602.10106`) or `EgoHumanoid-V2` (`arXiv:2609.37181`).**
> - **Party OS (`Roboparty/Party_OS@e89f186` & `roboparty.com`)**: `Party_OS/scripts/build_roadmap.py` lists `"Ego Humanoid · robot-free capture"` (`"无本体数采（Ego Humanoid）"`), and `roboparty.com/documents/party-os?doc=introduction` lists `"human data collection without a robot (ego humanoid)"`. Neither surface links any repository, paper, or OpenDriveLab attribution, and `https://lab.roboparty.com/en/projects/egohumanoid` and `/en/projects/ego-humanoid` both return `HTTP 404`.
> - **Ark Nexus (`roadmap/README.md`, `site/index.html`)**: Lists `Robot-free capture · Ego Humanoid` as a roadmap placeholder pointing only to `#roadmap`.
> - **OpenDriveLab (`arXiv:2602.10106` & `arXiv:2609.37181`)**: Independent research from OpenDriveLab (HKU, Shanghai Innovation Institute, Beihang, Alibaba Group, Fudan, Sichuan Univ, Archon Robotics — zero shared RoboParty affiliation) addressing the exact same problem slot (robot-free egocentric human-to-humanoid transfer on Unitree G1), with shipped public code repositories (`OpenDriveLab/EgoHumanoid` `265`★, `OpenDriveLab/EgoHumanoid-V2` `89`★).

---

## 2. Paper 1: *EgoHumanoid* (arXiv:2602.10106v2, RSS 2026)

### 2.1 Metadata & BibTeX

- **Title**: *EgoHumanoid: Unlocking In-the-Wild Loco-Manipulation with Robot-Free Egocentric Demonstration*
- **arXiv ID & Venue**: `arXiv:2602.10106v2` (`[cs.RO]`; v1 submitted `2026-02-10`, v2 revised `2026-06-04`; RSS 2026)
- **Authors**: Modi Shi*, Shijia Peng*, Jin Chen*, Haoran Jiang, Tianyu Li, Di Huang, Ping Luo, Hongyang Li, Li Chen (*Equal contribution; HKU, Shanghai Innovation Institute, Beihang University)
- **Project Page & Code**: `https://opendrivelab.com/EgoHumanoid/` (`200`), `https://github.com/OpenDriveLab/EgoHumanoid` (`265`★)

```bibtex
@inproceedings{shi2026egohumanoid,
  title     = {Unlocking In-the-Wild Loco-Manipulation with Robot-Free Egocentric Demonstration},
  author    = {Shi, Modi and Peng, Shijia and Chen, Jin and Jiang, Haoran and Li, Tianyu and Huang, Di and Luo, Ping and Li, Hongyang and Chen, Li},
  booktitle = {Robotics: Science and Systems (RSS)},
  year      = {2026},
  eprint    = {2602.10106},
  archivePrefix = {arXiv}
}
```

### 2.2 Hardware, View Alignment & Unified Action Space (Sec. III, Appendix C)

- **Capture Setup**: Portable **PICO VR headset + 5 PICO Motion Trackers** (`24` body keypoints + `26` keypoints/hand at `100` Hz) + head-mounted **ZED X Mini** RGB camera (`20` Hz `960x540 -> 224x224`; wrist cameras intentionally omitted).
- **Robot Platform**: **Unitree G1** (`1.3 m`, `29` DoF + **Dex3** 3-finger hands) teleoperated in lab via PICO VR + **GR00T-WholeBodyControl** low-level controller (NVIDIA non-commercial license).
- **View Alignment (Sec. III-C, App. C1)**:
  1. Predict scale-invariant depth via **MoGe** (`720x1280`, bilinear upsampling).
  2. Transform 3D points downward by `0.25 m` (`±0.05 m` random uniform perturbation during training) to match G1 camera height.
  3. Fill disocclusions via **Stable Diffusion 2.0 Inpainting** (`20` steps, `CFG = 7.5`).
- **Action Alignment (`18-D` Unified Space @ `20 Hz`, App. C1–C2)**:
  - **Upper body (`12-D`)**: Bilateral `6-DoF` delta end-effector poses in pelvis-centric frame (smoothed via Savitzky-Golay `window=11, order=3`, with `SO(3)` tangent-space log/exp filtering; avoids joint-level retargeting).
  - **Lower body (`3-D + 1-D`)**: Discrete constant-velocity commands (`3` bins each for forward/back $x$, lateral $y$, yaw; quantized from smoothed pelvis velocity) + `1-D` `delta_height` (stand/squat).
  - **Gripper (`2-D`)**: Binary open/close $\{0, 1\}$ per hand extracted from average finger curvature $\bar{\kappa}$ across the `26` hand joints.
- **Policy Co-Training (`\pi_{0.5}` VLA)**: Finetuned $\pi_{0.5}$ (`224x224` RGB + language instruction -> `50`-step action chunks; **no proprioception**; `8x A100`, batch `256`, `AdamW lr=5e-5`, `20,000` steps, `bfloat16`; `~130 ms` forward pass on RTX 4090 with linear overlap chunk blending).

### 2.3 Real-World Evaluation & Ablations (Sec. IV, `20` trials/setting)

Four `1–5 m` loco-manipulation tasks (`100` lab robot demos + `300` in-the-wild human demos/task): **Pillow Placement** (bedroom), **Trash Disposal** (outdoor garden), **Toy Transfer** (home cabinet/desk), **Cart Stowing** (convenience store).

- **Headline Co-Training Gains (Fig. 5)**:
  - **In-Domain (Lab)**: Co-training **`78%`** vs. Robot-only **`59%`** (`+19` pts).
  - **Unseen Generalization (Home/Garden/Store)**: Co-training **`82%`** vs. Robot-only **`31%`** (**`+51%`** pts).
- **Table I: Stage-by-Stage Subtask Success (`%`, Locomotion `s1/s3/s4` vs. Manipulation `s2/s3/s4`)**:

| Training Data | Pillow `s1` | Pillow `s2` | Trash `s1` | Trash `s2` | Toy `s1` | Toy `s2` | Toy `s3` | Toy `s4` | Cart `s1` | Cart `s2` | Cart `s3` | Cart `s4` |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Robot-only | 0 | 0 | 65 | 45 | 100 | 50 | 0 | 0 | 100 | 15 | 5 | 5 |
| Human-only | 100 | 95 | 100 | 80 | 100 | 100 | 45 | 35 | 100 | 5 | 0 | 0 |
| **Co-training** | **100** | **95** | **100** | **75** | **100** | **100** | **60** | **55** | **100** | **60** | **50** | **50** |

- **Table II: Human Scene Diversity (Zero-Shot Trash Disposal in Novel Scene, `100` Robot + `300` Human)**: `0` scenes (`57.5%`) -> `1` scene (`75.0%`) -> `2` scenes (`75.0%`) -> `3` scenes (`82.5%`).
- **Table III: Collection Time per Episode (`s`)**:

| Method | Pillow Placement | Trash Disposal | Toy Transfer | Cart Stowing | Average |
| --- | ---: | ---: | ---: | ---: | ---: |
| Robot teleop | 35.7 | 43.1 | 66.2 | 103.5 | **62.1 s** |
| Human demo | 16.2 | 18.3 | 34.5 | 89.9 | **39.7 s** (`~2x` faster on 3/4 tasks) |

- **Key Findings & Limitations (Sec. IV-D/E, Sec. V, App. B)**:
  - **Subskill transfer**: Navigation transfers strongly (`100%` `s1` on Human-only); precision-critical manipulation (`Cart Stowing s2`) collapses under Human-only (`5%`) and needs co-training (`60%`). Optimal `Robot:Human` batch ratio is `1:2` for coarse tasks (Pillow) vs `2:1` for fine tasks (Toy/Cart).
  - **View alignment ablation (Fig. 8)**: Critical on variable-height tasks (Toy Transfer, Cart Stowing).
  - **Limitations**: Delta EE orientation ambiguity without proprioception; `2–3x` more demos needed vs fixed-base tasks due to navigation stopping-pose variance; coarse discrete lower-body commands; requires strict human capture protocols (wrist consistency, stable torso, unoccluded hands).

---

## 3. Paper 2: *EgoHumanoid-V2* (arXiv:2609.37181v1)

### 3.1 Metadata & BibTeX

- **Title**: *EgoHumanoid-V2: Human-to-Humanoid Transfer of Coordinated Whole-Body Skills for Loco-Manipulation*
- **arXiv ID**: `arXiv:2609.37181v1` (`[cs.RO]`, `[cs.AI]`; submitted `2026-09-29`)
- **Authors**: Jin Chen, Yiming Jiang, Chongyang Xu, Modi Shi, Shijia Peng, Li Chen, Tianyu Li, Mu Xu, Yilun Chen, Steven Hoi, Hongyang Li
- **Affiliations**: OpenDriveLab at HKU, Alibaba Group, Shanghai Innovation Institute, Fudan University, Beihang University, Sichuan University, Archon Robotics
- **Project Page & Code**: `https://opendrivelab.com/EgoHumanoid-V2/` (`200`), `https://github.com/OpenDriveLab/EgoHumanoid-V2` (`89`★)

```bibtex
@article{chen2026egohumanoidv2,
  title   = {EgoHumanoid-V2: Human-to-Humanoid Transfer of Coordinated Whole-Body Skills for Loco-Manipulation},
  author  = {Chen, Jin and Jiang, Yiming and Xu, Chongyang and Shi, Modi and Peng, Shijia and Chen, Li and Li, Tianyu and Xu, Mu and Chen, Yilun and Hoi, Steven and Li, Hongyang},
  journal = {arXiv preprint arXiv:2609.37181},
  year    = {2026}
}
```

### 3.2 Coordinated Whole-Body Architecture & Equations (Sec. 3, Appendix A)

EgoHumanoid-V2 moves beyond V1's decoupled controller to **zero-shot transfer of coordinated whole-body skills** (requiring zero target-task robot demos) using a frozen **SONIC** whole-body tracking controller (`Luo et al., 2026`):

- **Hardware & Policy Interface (`50 Hz`, Eq. 1)**: Neck-mounted GoPro + PICO VR (`50` Hz) -> Unitree G1 + head-mounted GoPro + **BrainCo Revo2** dexterous hands (`6-D` each). Per-task $\pi_{0.5}$ (`30k` steps, batch `256`, `lr = 2.5e-5` cosine to `2.5e-6`):
  $$o_t = (\widetilde{I}_t, q_t, \ell), \qquad a_t = (z_t, h_t^{\mathrm{L}}, h_t^{\mathrm{R}})$$
  where $q_t \in \mathbb{R}^{43}$ is the G1 state (supplied by simulation rollout during training), $z_t \in \mathbb{R}^{64}$ is a **SONIC motion token**, and $h_t^{\mathrm{L/R}} \in \mathbb{R}^6$ are Revo2 commands (`76-D` total action).
- **Coarse-to-Fine Offline Action Alignment ($H \to H+K \to H+K+D_s$)**:
  1. **Initialization ($H$)**: Replay raw human body motion through SONIC in sim ($b^0_{1:T} \in \mathbb{R}^{29}$); register palm/sole targets in pelvis-centered yaw-aligned frame $p_t^L = R_z(\psi_t)^\top (p_t^W - p_{\mathrm{pelvis},t}^W)$ (Eq. 5) with human-robot pelvis-height offset.
  2. **Kinematic Reference Correction ($K$, Eq. 2)**: Constrained offline IK (arms/waist for hand tasks; legs for foot tasks) encoded via SONIC's robot encoder $z^0_{1:T} = \mathcal{E}_r(b^{\mathrm{ref}}_{1:T})$.
  3. **Dynamics-Aware Token Refinement ($D$, Eq. 3–4, Eq. 6)**: Predicts execution change from token updates using frozen SONIC control decoder $\mathcal{D}_c$, kinematic Jacobian $J^k$, and a trained **2-layer `64`-width SiLU MLP response model** $\mathcal{R}_\psi$ (trained on `345,080` train / `20,420` val paired perturbed rollouts from `BONES-SEED` G1 trajectories, using `144-D` causal history + `93-D` state + `64-D` token):
     $$\Delta u(z) = \mathcal{D}_c(z, s^k) - \mathcal{D}_c(z^k, s^k), \qquad \widehat{\Delta e}(z) = \mathcal{R}_\psi(J^k \Delta u(z)), \qquad \mathcal{L}_{\mathrm{track}}(z) = \|\widehat{\Delta e}(z) - r^k\|^2$$
     Minimized with joint-preservation weights `(20, 20, 0.1)` (legs, waist, arms) for hand tasks and `(0.1, 20, 20)` for foot tasks (`400` Adam steps/round; `1` $K$ + `7` regular $D$ + `1` conservative $D$ round; `1.49 s/frame` total processing cost).
  4. **Candidate Selection ($D_s$, App. A.4)**: Historically selects best valid replay (`<= 5 cm` pos, `<= 15 deg` ori, `<= 0.10 m` pelvis drop, `<= 25 deg` tilt).
- **Visual Alignment (Sec. 3.4)**: Matching blue gloves + **SAM2** forearm/tracker masking + **DiffuEraser** video inpainting + rendered G1 arms (`Close Drawer` omits arm rendering) + random resized crops, rotation, and photometric jitter.

### 3.3 Real-World Evaluation & Ablations (Sec. 4, Appendices C–D)

Four coordinated whole-body tasks (`20` trials $\times$ `3` binary sequential subtasks, `200` human demos/task, **zero target-task robot demos**): **Close Laptop**, **Open Fridge**, **Pull Curtain** (`1 m`), and **Close Drawer** (foot-toe push).

- **Table 1: Action Alignment Ablation (Sim Errors & Real-World Task Score %)**:

| Alignment | Close Laptop Pos/Ori | Open Fridge Pos/Ori | Pull Curtain Pos/Ori | Close Drawer Pos | Mean Pos/Ori ($\downarrow$) | Laptop Score | Fridge Score | Curtain Score | Drawer Score | Mean Score ($\uparrow$) |
| --- | --- | --- | --- | ---: | --- | ---: | ---: | ---: | ---: | ---: |
| $H$ | 14.08 cm / 29.43° | 13.27 cm / 19.37° | 10.31 cm / 14.86° | 7.17 cm | 11.21 cm / 21.22° | 0.00% | 0.00% | 28.33% | 56.67% | 21.25% |
| $H+K$ | 4.22 cm / 13.84° | 4.24 cm / 14.72° | 3.13 cm / 12.74° | 6.22 cm | 4.45 cm / 13.77° | 46.67% | 31.67% | 51.67% | 58.33% | 47.08% |
| **$H+K+D_s$** | **3.04 cm / 9.50°** | **2.76 cm / 5.77°** | **2.02 cm / 4.85°** | **5.80 cm** | **3.41 cm / 6.71°** | **53.33%** | **38.33%** | **53.33%** | **61.67%** | **51.67%** |

- **Data Scaling & Collection Cost (Q1–Q2)**:
  - Human budget scaling (`25 -> 200` demos/task): Mean score rises `38.33% -> 51.67%`.
  - Human vs. Robot teleop: `200` human demos reach `53.33%` on Close Laptop and Pull Curtain vs `63.33%` and `56.67%` from `50` robot demos, while cutting collection labor from `140.85` to `33.30` person-seconds/episode (**`76.36%` labor reduction**, `2.92x–5.45x` cheaper).
- **Table 2 & Table 3 & 50-Task Validation**:
  - Initialization (Table 2): `SONIC Rollout` (`3.41 cm / 6.71°`, extra yaw `7.18°`) beats `GMR Retargeting` (`3.42 cm / 5.32°`, extra yaw `11.45°`) and `Whole-Body IK` (`3.82 cm / 6.35°`, extra yaw `23.67°`) on motion quality.
  - Learned MLP vs. Unit Response (Table 3): Reduces mean error `4.36 -> 3.41 cm` (`9.18 -> 5.80 cm` on foot-operated Close Drawer).
  - 50-Task / 112-Trajectory Benchmark (Table 9): `17.03 cm / 36.06°` ($H$) -> `5.22 cm / 21.81°` ($H+K$) -> `3.83 cm / 10.85°` ($H+K+D_s$).
- **Table 4: Visual Alignment Ablation (`200` Human Demos/Task, `Mean` across available tasks)**:

| Image Aug | Arm Rendering | Close Laptop | Open Fridge | Pull Curtain | Close Drawer | Mean |
| :---: | :---: | ---: | ---: | ---: | ---: | ---: |
| $\times$ | $\times$ | 31.67% | 16.67% | 35.00% | 50.00% | 33.33% |
| $\times$ | $\checkmark$ | 51.67% | 23.33% | 41.67% | — | 38.89% |
| $\checkmark$ | $\times$ | **61.67%** | 33.33% | 33.33% | **61.67%** | 47.50% |
| $\checkmark$ | $\checkmark$ | 53.33% | **38.33%** | **53.33%** | — | **48.33%** |

- **Why Online IK Fails (Appendix D)**: All `60` online-IK runs under SONIC (`Variants A/B/C` across `4` tasks) exhibit visible instability (`15/15` drawer runs fall at initialization; Variant C logs `10` hand-task falls).
- **Limitations (Sec. 5 & App. B.4)**: Alignment still produces occasional unstable motions; offline IK + repeated rollouts cost `1.49 s/frame`; policies are task-specific (within-task evaluation, no error bars reported); mean score (`51.67%`) measures partial stage completion.
