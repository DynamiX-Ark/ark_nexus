---
title: "Party OS: hhtools, GMR & GVHMR (Retargeting & Video Motion Recovery)"
type: project
status: active
confidence: high
evidence_tier: literature-claim
created: 2026-12-10
updated: 2026-12-10
last_verified: 2026-12-10
verified_at: 2026-12-10
sources_read:
  - "https://github.com/Roboparty/human-humanoid-tools (README.md, docs/datasets.md, docs/cli.md, docs/agent.md, docs/gvhmr.md, framework.md, NOTICE)"
  - "https://roboparty.github.io/human-humanoid-tools/"
  - "https://roboparty.com/documents/party-os?doc=hhtools&lang=en"
  - "https://lab.roboparty.com/en/projects/hhtools"
  - "https://github.com/Roboparty/GMR (README.md)"
  - "https://github.com/zju3dv/GVHMR (README.md, LICENSE)"
  - "https://arxiv.org/abs/2409.06662"
  - "https://arxiv.org/html/2409.06662v1"
  - "https://zju3dv.github.io/gvhmr"
  - "https://arxiv.org/abs/2510.02252"
  - "https://arxiv.org/html/2510.02252v1"
  - "https://arxiv.org/html/2510.02252v1/sections/images/user_study_results.png"
  - "https://arxiv.org/html/2505.02833v1"
  - "https://arxiv.org/html/2505.02833v1/rl+bc_v2.png"
  - "https://arxiv.org/html/2505.02833v1/bar_chart_v2.svg"
sources_inaccessible:
  - "https://lab.roboparty.com/en/projects/gmr (404)"
  - "https://lab.roboparty.com/en/projects/gvhmr (404)"
  - "https://roboparty.com/documents/party-os?doc=gmr&lang=en (200 silent fallback to Introduction)"
  - "https://roboparty.github.io/human-humanoid-tools/ highlight videos (Video coming soon placeholders)"
maturity: "upstream-fork"
supersedes: []
superseded_by: null
repo_refs: {}
sources:
  - "../sources/party-os-hhtools-and-retargeting.md"
  - "../sources/party-os-catalog-2026.md"
  - "../sources/paper-gmr.md"
  - "../sources/paper-twist.md"
  - "../sources/paper-gvhmr.md"
related_adrs: []
relations:
  applies_to:
    - "../embodiments/unitree-g1-and-rp1.md"
    - "../embodiments/lumo-29dof.md"
  depends_on:
    - "../concepts/motion-retargeting-methods.md"
    - "../datasets/humanoid-motion-and-manipulation-corpora.md"
  uses:
    - "../projects/motion-studio.md"
  validates: []
  contradicts: []
---

# Party OS: hhtools, GMR & GVHMR (Retargeting & Video Motion Recovery)

> [!NOTE] Code Release Status & Evidence Scope
> **Code shipped (`maturity: upstream-fork`)**: Public code repositories exist for all three components (`Roboparty/human-humanoid-tools` first-party `fork=false`, `Roboparty/GMR` modified copy of `YanjieZe/GMR`, and external `zju3dv/GVHMR`), plus desktop installers (`0.1.6(beta)`) for `hhtools`. All claims, equations, speeds, and accuracy metrics on this page are compiled strictly from documentation, READMEs, `arXiv:2510.02252` (GMR), `arXiv:2505.02833` (TWIST), and `arXiv:2409.06662` (GVHMR) (`evidence_tier: literature-claim`; implementation source code was not inspected).

---

## 1. Provenance, Party OS Placement & DynamiX Ark Relationship

| Component | Repository & Provenance | Stars / License | Party OS System & Portal Status | Relationship to DynamiX Ark |
| --- | --- | --- | --- | --- |
| **`hhtools`** (`Human-Humanoid Tools`) | First-party `Roboparty/human-humanoid-tools` (`fork=false`) | `306`★ / `Apache-2.0` | **Party Infra** (Motion Control Infra: `Retargeting` in `Party_OS` & `?doc=hhtools`; **Infra** `2026-09-24` on `lab.roboparty.com`) | Pinned in [Motion Studio](../projects/motion-studio.md) (`externals/human-humanoid-tools` at `c998001` with local Astro/Lumo edits) as an active retargeting/import backend. |
| **`Roboparty/GMR`** (`General Motion Retargeting`) | RoboParty copy (`fork=false` in GitHub API) modified from `YanjieZe/GMR` (`2,867`★) + `HUST-3W/GMR_autoik` | `32`★ / `MIT` | **Unlisted** in `Party_OS`, `roboparty.com` (`?doc=gmr` silently falls back to `Introduction`), and `lab.roboparty.com` (`/en/projects/gmr` returns `404`) | Studied reference in [Motion Retargeting Methods](../concepts/motion-retargeting-methods.md); upstream paper (`arXiv:2510.02252`) also cited by `RoboHome` for video-to-robot retargeting. |
| **`GVHMR`** | External upstream `zju3dv/GVHMR` (`arXiv:2409.06662`, SIGGRAPH Asia 2024) | `2,378`★ / Non-commercial research (ZJU CAD&CG) | Listed as a **dataset table row** (`mimic`) in `Party_OS/README.md` & `hhtools/docs/datasets.md`; no standalone `lab.roboparty.com` page (`404`) | Integrated optionally by `hhtools` (`Video -> Motion`) via an external CUDA subprocess; referenced under `Ego Humanoid` in [Research Tracks](humanoid-research-tracks.md). |

In the 5-direction DynamiX Ark roadmap, this group belongs to **Party Infra / Motion Control Infra** feeding downstream System 0 whole-body tracking (`MimicLite`, `PartyMimic`, `UFO`, [MimicPortal](mimic-portal.md)).

---

## 2. Problem Formulation & Method Architecture

### `hhtools` (`Roboparty/human-humanoid-tools`)
`hhtools` unifies human-to-robot (`H2R`), robot-to-robot (`R2R`), monocular video-to-motion (`V2M`), batch retargeting, and dataset curation behind four interfaces sharing one core: **WebUI** (`127.0.0.1:8009`, `three.js` + FastAPI), **Desktop GUI** (Electron wrapper around local Python), **CLI** (`uv run hhtools`), and **Agent** (`hhtools agent` JSON CLI + `hhtools-mcp` stdio MCP server for H2R, scene-free R2R, and ordered batches).

- **Calibration & Scaling**: One-time per-reference-pose calibration (`retarget_calibration_<ref>.yaml`) aligns robot zero pose and link scaling (`HumanToRobotScaler`) against `SMPL`, `SMPL-X`, `GVHMR`, `LAFAN BVH`, `SOMA BVH`, `mocap BVH`, `Xsens (100STYLE)`, or `GLB`. `R2R` runs forward kinematics on the source URDF via `ik_map` to treat the source robot as a canonical human skeleton, saving per-pair calibrations.
- **Retargeting Solvers**:
  - **FRAX & FRAX Scene Solver** (`StanfordASL/frax` + `Beat-in-our-hearts/EMR`, documented in `README.md`, `docs/cli.md`, `docs/agent.md`, `NOTICE`): Default solver for plain `mimic`, scene clips (`intermimic`/`meshmimic`), and scene-free `R2R` using orientation-bounded floor support points, bounding capsules, CBF constraints, convex-part HOI collision (`CoACD`), and QP tracking.
  - **Newton IK** (`newton_basic`, adapted from `NVIDIA/SOMA-Retargeter`, `newton` + `NVIDIA Warp`): GPU-accelerated per-frame IK (`wp.ScopedCapture` CUDA Graph, CPU fallback) with `FeetStabilizer`, `IKSmoothJointFilter`, and `JointLimitClamper`.
  - **MPC/SQP Interaction-Mesh** (`interaction_mesh`, adapted from `amazon-far/holosoma`): Builds a Delaunay tetrahedral mesh over human joints and sampled object/terrain vertices ($\delta^*_f = L \cdot V_f$), solving trust-region QP steps over MuJoCo FK/Jacobians with `OSQP` (non-penetration and contact inequalities, L-BFGS-B fallback) and terrain `heightfield` compilation.
- **Dataset Analysis (WebUI only)**: Scores clips via `S_phy = 100 - sum(weight * severity)` (deduction weights: floating `45`, velocity violation `22`, ground penetration `15`, foot sliding `8`, self-collision `5`, jitter `5`; `>=90` `quality_ok`, `70-90` `quality_warn`, `<70` `quality_bad`), tags dynamics/behavior (`static`..`burst`, `in_place`/`locomotion`, `has_object`, `has_terrain`), embeds 15 hand-crafted features (UMAP/PCA + HDBSCAN/KMeans), and recommends subsets via `score = alpha * distance + (1 - alpha) * complexity` (default `alpha = 0.99`, `10%` ratio).

> [!WARNING] Documentation Divergence Inside `hhtools`
> `README.md`, `docs/cli.md`, `docs/agent.md`, and `NOTICE` designate **FRAX** as the default solver across `mimic`, `intermimic`/`meshmimic`, and `R2R`, whereas `framework.md` and `roboparty.com/documents/party-os?doc=hhtools&lang=en` still describe only the two earlier backends (**Newton IK** and **MPC/SQP Interaction-Mesh**). Likewise, `roboparty.com?doc=hhtools` section 2.2 refers to "6 built-in robots" even though section 1.5 lists `7`.

### `GMR` & `TWIST` (`YanjieZe/GMR`, `Roboparty/GMR`, `arXiv:2510.02252`, `arXiv:2505.02833`)
`Roboparty/GMR` is a modified fork of `YanjieZe/GMR` (`arXiv:2510.02252`, `arXiv:2505.02833`) adding `ik_config_manager` auto-generation (from `HUST-3W/GMR_autoik`: optimizes `human_scale` and `pos/quat_offset` from T-pose JSON/BVH/SMPL-X) and `--save_slice` dataset slicing (`--save_as_pkl` for AMP, `--save_as_csv` for BeyondMimic). It converts SMPL-X (AMASS, OMOMO), BVH (LAFAN1, Nokov), FBX (OptiTrack offline & real-time streaming), PICO XRoboToolkit streaming (`TWIST2`), and GVHMR `hmr4d_results.pt` into `(root_pos, root_rot, joint_pos)`.

- **GMR Five-Step Formulation (`arXiv:2510.02252`, Sec. IV)**:
  1. **Key Body Matching**: Define source-to-target key body correspondence $\mathcal{M}$ (torso, head, legs, feet, arms, hands) from XML/URDF descriptions with per-body position and orientation weights.
  2. **Rest Pose Alignment**: Apply orientation offsets (and optional local position offsets to avoid artifacts such as H2O's toed-in stance) so human rest-pose link frames match target robot frames.
  3. **Non-Uniform Local Scaling**: Combine a global human height ratio $h / h_{\text{ref}}$ with per-body local scale factors $s_b$ to compute Cartesian target positions while keeping root translation uniformly scaled to prevent foot sliding:
     $$\mathbf{p}_{b}^{\text{target}} = \frac{h}{h_{\text{ref}}} s_{b}\left(\mathbf{p}_{j}^{\text{source}} - \mathbf{p}_{\text{root}}^{\text{source}}\right) + \frac{h}{h_{\text{ref}}} s_{\text{root}}\mathbf{p}_{\text{root}}^{\text{source}}, \qquad \mathbf{p}_{\text{root}}^{\text{target}} = \frac{h}{h_{\text{ref}}} s_{\text{root}}\mathbf{p}_{\text{root}}^{\text{source}}$$
  4. **Stage 1 IK (All Body Orientations + End-Effector Positions)**: Solve for $\mathbf{q}$ (initialized from $\mathbf{p}_{\text{root}}^{\text{target}}$ and root yaw) over $\mathcal{M}$ and end-effectors $\mathcal{M}_{\text{ee}}$ (hands and feet) subject to tightened joint limits $[\mathbf{q}^-, \mathbf{q}^+]$:
     $$\min_{\mathbf{q}} \sum_{(i,j)\in\mathcal{M}} (w_1)^R_{i,j}\|R_i^h \ominus R_j(\mathbf{q})\|_2^2 + \sum_{(i,j)\in\mathcal{M}_{\text{ee}}} (w_1)^p_{i,j}\|\mathbf{p}_i^{\text{target}} - \mathbf{p}_j(\mathbf{q})\|_2^2 \quad \text{s.t. } \mathbf{q}^- \le \mathbf{q} \le \mathbf{q}^+$$
     where $R_i \ominus R_j := \exp(R_i^{-1} R_j) \in \mathfrak{so}(3)$. Solved via **Mink** (`mujoco` differential IK) integrating generalized velocities $\dot{\mathbf{q}}$ via $\min_{\dot{\mathbf{q}}} \|e(\mathbf{q}) + J(\mathbf{q})\dot{\mathbf{q}}\|_W^2$ s.t. $\mathbf{q}^- \le \mathbf{q} + \dot{\mathbf{q}}\Delta t \le \mathbf{q}^+$ until cost change $< 0.001$ or max `10` iterations.
  5. **Stage 2 Fine-Tuning & Height Post-Processing**: Warm-started from Stage 1, Stage 2 minimizes orientation and position residuals across **all** mapped bodies $(i,j)\in\mathcal{M}$ with updated weights $(w_2)^R_{i,j}, (w_2)^p_{i,j}$ (same Mink stopping criterion). Sequences warm-start each frame from the prior frame, then subtract the global minimum body height computed via FK to remove floating and ground penetration.
- **TWIST Pipeline: MoCap -> Online Retargeting -> RL+BC Imitation (`arXiv:2505.02833`, Sec. 3)**:
  1. **Hybrid Offline + In-House Online Data**: Combines `>15,000` offline AMASS/OMOMO clips (`~42 h`, stair climbing filtered; PHC-style key-body optimization + temporal smoothness) with `150` random in-house MoCap clips (`~0.5 h`) retargeted online via Mink IK jointly optimizing **3D joint positions and orientations** (rather than orientations alone) to bridge calibration drift and occlusion noise.
  2. **Two-Stage Teacher-Student RL+BC Controller (IsaacGym)**: Privileged PPO teacher $\pi_{\text{tea}}$ observes **`2 s` of future reference frames** and tracks joint positions and root velocities in the **robot's local frame** ($r_{\text{tea}} = r_{\text{track}} + r_{\text{penalty}}$; tracking weights: keybody pos `2.0`, joint pos `0.6`, joint vel `0.2`, root pose `0.6`, root vel `1.0`; penalties: feet air time `5.0`, feet slipping `-0.1`, action rate `-0.01`, feet contact `-5e-4`, joint vel `-1e-4`). The deployable proprioceptive single-frame student $\pi_{\text{stu}}$ minimizes:
     $$L(\pi_{\text{stu}}) = L_{\text{RL}}(\pi_{\text{stu}}) + \lambda D_{\text{KL}}(\pi_{\text{stu}} \parallel \pi_{\text{tea}})$$
     with decaying $\lambda$ and domain randomization including **`[0, 20] N` end-effector force pushes** (plus base mass `[-3, 3] kg`, friction `[0.1, 2.0]`, motor strength `[0.8, 1.2]`, gravity `[-0.1, 0.1] m/s²`, base push `[-0.1, 0.1] m/s`) so contact-rich manipulation avoids stationary jitter.

> [!WARNING] Paper Scope vs. `Roboparty/GMR` README Discrepancies
> - `arXiv:2510.02252` (*Retargeting Matters*) evaluates **only** offline retargeting on `21` non-interactive **LAFAN1 BVH** clips for **Unitree G1 (`29` DoF)** in simulation (`IsaacSim` + `MuJoCo/ROS` `sim2sim`) with **no physical hardware runs**, and does not benchmark AMASS, GVHMR video recovery, `G1-with-hands` (`43` DoF), `Roboparty Origin` (`23` DoF), or `HUST-3W/GMR_autoik`.
> - Conversely, `Roboparty/GMR`'s README highlights `60–70 FPS` / `35–45 FPS` CPU throughput, `GMR_autoik`, `GVHMR`, and `PICO/TWIST2` streaming while omitting the failure modes documented in `arXiv:2510.02252` (fixed IK weights causing sudden waist roll/pitch jumps on `Dance 5` -> `51%` `sim2sim`; start-frame sensitivity dropping `Walk 2` from `100%` to `64%` at frame `0`) and in `arXiv:2505.02833` (`~0.9 s` OptiTrack-to-policy teleop lag; G1 motor overheating after `5–10 min` of continuous crouching).

### `zju3dv/GVHMR` (`arXiv:2409.06662`)
Predicts world-grounded SMPL-X local poses ($\theta \in \mathbb{R}^{21 \times 3}$), shape ($\beta \in \mathbb{R}^{10}$), camera-frame trajectory, and gravity-aware world trajectory from monocular video without autoregressive drift:
- **Gravity-View (GV) Coordinates**: Per-frame frame defined by gravity $\vec{y}=\vec{g}$ and camera view $\overrightarrow{view}=[0,0,1]^T$ ($\vec{x}=\vec{y}\times\overrightarrow{view}$, $\vec{z}=\vec{x}\times\vec{y}$). Estimating orientation $\Gamma_{GV}^t$ in GV resolves yaw ambiguity; frame-to-frame rotations $R_{\Delta GV}^t$ reduce to 1-DoF rotation around gravity using camera relative rotations $R_\Delta^t$ (DPVO, SimpleVO, or GT gyro).
- **Relative Transformer & Post-Processing**: Early-fuses YOLOv8 bounding boxes, ViTPose 2D keypoints, HMR2.0 ViT image features, and relative camera rotations into 512-d tokens, processed by a 12-layer, 8-head Transformer with Rotary Positional Embedding (RoPE) and receptive-field mask (`L=120`) for arbitrary-length parallel inference. Multitask MLPs output SMPL-X parameters, root velocity, and stationary probabilities (hands, toes, heels), refined via CCD-IK to suppress foot sliding.

---

## 3. Humanoid Physical Grounding

- **Target Embodiments**:
  - `hhtools` installs 7 curated URDF presets (`scripts/install_builtin_robots.py`): `rp1` (ROBOTO 01, `28` DoF; listed as stale `roboto_01` in `roboparty.com?doc=hhtools` §1.5), `g1_29dof` (Unitree G1, `29` DoF), `roboto_origin` (RPO, `23` DoF), `agibot_x2_ultra` (AgiBot X2, `31` DoF), `asimov_1` (`23` DoF), `fourier_gr2` (`29` DoF), and `berkeley_humanoid_lite` (`22` DoF), plus drag-and-drop custom URDF auto-scaffolding (`robot.yaml`).
  - `Roboparty/GMR` lists 3 configured robots: `unitree_g1` (`29` DoF = 12 leg + 3 waist + 14 arm), `unitree_g1_with_hands` (`43` DoF = + 14 hand), and `Roboparty Origin` (`23` DoF = 12 leg + 1 waist + 10 arm). Only **`unitree_g1` (`29` DoF, `1.3 m`)** is validated in `arXiv:2510.02252` (IsaacSim + MuJoCo/ROS `sim2sim` via BeyondMimic) and on physical hardware in **TWIST** (`arXiv:2505.02833`), where OptiTrack streams at **`120 Hz`**, online retargeting and $\pi_{\text{stu}}$ inference (RTX 4090 GPU) run at **`50 Hz`**, and low-level PD actuators run at **`1000 Hz`** (`~0.9 s` total lag: `0.7 s` goal generation + `0.2 s` inference; motors overheat after `5–10 min` continuous crouching). TWIST also evaluates **Booster T1** in IsaacGym-to-MuJoCo sim-to-sim (`literature-claim`).
  - `GVHMR` outputs human SMPL-X meshes/parameters (`30 FPS` when normalized by `hhtools` `Video -> Motion`), which require downstream retargeting (`hhtools` or `GMR`) to map onto robot kinematics.
- **Coordinate, Quaternion & Rate Conventions**:
  - `hhtools` internal `Motion` & exported CSV: meters, `up_axis="Z"`, `forward="+X"`, **global `xyzw` quaternions** (`time, root_xyz, root_qxyzw, dof_<joint_name>`).
  - `hhtools` R2R IsaacLab-convention NPZ input: `base_pos_w` `(F, 3)` Z-up meters, `base_quat_w` `(F, 4)` in **`wxyz`**, `joint_names` `(N,)`, `joint_pos` `(F, N)`; defaults to **`50 Hz`** if `sample_rate`/`fps`/`framerate` is absent (`MotionDecode` 120 Hz G1 CSVs require explicit `--source-fps 120`).
  - `Roboparty/GMR`: `wxyz` quaternion convention for MuJoCo alignment.
- **Simulation vs Hardware Scope**: All three tools produce **kinematic** trajectories (or human pose reconstructions); `hhtools` result diagnostics (`Mean/P95 error`, `Contact agreement`, `Foot slide`) explicitly warn that kinematic diagnostics do not validate dynamic feasibility and require downstream simulation validation before robot execution.

> [!WARNING] Cross-Repo Dataset Parity (`hhtools` vs `Party_OS` vs Ark Nexus)
> `hhtools/docs/datasets.md` provides adapters for `12` motion sources (`AMASS`, `GVHMR`, `LAFAN1`, `100STYLE`, `Motion-X`, `PHUMA`, `SOMA`, `OMOMO`, `OmniContact-Dataset`, `holosoma`, `PARC MS`, `MotionDecode`), omitting `Parkour Mocap` and `any4hdmi` listed in `Party_OS/README.md` (`14`) and `HiPHI` used in Ark Nexus (`15`).

---

## 4. Literature Benchmarks & Released vs Unshipped Artifacts

### Literature Benchmarks (`arXiv:2510.02252`, `arXiv:2505.02833`, `arXiv:2409.06662`, READMEs)

- **`hhtools`**: Retargets a complex clip in `~30 s` (`README.md`, `roboparty.com?doc=hhtools`). No quantitative tracking/policy benchmark table is published in `hhtools` docs.
- **`Roboparty/GMR`** (CPU retargeting throughput, `README.md`): `60~70 FPS` on AMD Ryzen Threadripper 7960X (24-core); `35~45 FPS` on 13th Gen Intel Core i9-13900K (24-core).
- **`GMR` vs `PHC` / `ProtoMotions` / `Unitree` (`arXiv:2510.02252`, BeyondMimic on Unitree G1, 21 LAFAN1 clips, `literature-claim`)**:
  - **Success rates (`sim` 100 rollouts / `sim-dr` 4096 rollouts / MuJoCo-ROS `sim2sim` 100 rollouts)**: Across `14/21` motions, all four methods reach `>=98%` (perfect `100%` across all regimes on `Walk 1`, `Walk (old)`, `Hop around`). Key differentiators across the remaining `7` clips:
    - **PHC**: Fails on long dances (`Dance 1` `118 s`: `0% / 0% / 0%`; `Dance 2` `130.5 s`: `0% / 0.02% / 0%`) due to up to **`60 cm` ground penetration**, and drops on `Walk 2` (`23% / 53.54% / 100%*`), `Turn 1` (`93% / 87.18% / 100%*`), `Hop` (`95% / 92.97% / 100%`), and `Run (stop & go)` (`17% / 20.46% / 74%`).
    - **ProtoMotions**: Drops sharply on `Run (stop & go)` (`20% / 40.26% / 26%`) due to **leg self-intersection**, while staying `>=99%` on the other 20 clips (`99.24%`–`100%`).
    - **GMR**: Achieves `98%–100%` (`sim`), `91.24%–100%` (`sim-dr`), and `100%` (`sim2sim`) on `20/21` clips (including `Dance 1` `100% / 99.46% / 100%`, `Dance 2` `100% / 99.9% / 100%`, `Run (stop & go)` `98% / 91.24% / 100%`), with one failure mode on `Dance 5` (`96% / 92.75% / 51%` due to sudden waist roll/pitch jumps on a `10 s` segment, `<2%` of total dataset duration).
    - **Unitree (closed-source)**: `99%–100%` (`sim`), `99.83%–100%` (`sim-dr`), `99%–100%` (`sim2sim`).
  - **Start-Frame Sensitivity (`sim2sim` MuJoCo/ROS, Table III)**: `Walk 2` frame `0` vs `7` -> GMR `64%` -> `100%` (`PHC/PM/U` `100%`); `Turn 1` frame `0` vs `49` -> PHC `14%` -> `100%`, PM `86%` -> `99%`, Unitree `47%` -> `100%`, GMR `100%` -> `100%`.
  - **User Study ($N=20$, 45 comparisons across 15 clips)**: Users preferred GMR over **PHC** (`74%` vs `18%`, `8%` no preference) and **ProtoMotions** (`63%` vs `23%`, `13%` no preference), and rated GMR near **Unitree** (`25%` prefer GMR, `37%` no preference, `38%` prefer Unitree).

| `arXiv:2510.02252` `sim` Error Statistic (100 rollouts × 21 clips) | `PHC` | `GMR` | `ProtoMotions` | `Unitree` (closed) |
| --- | ---: | ---: | ---: | ---: |
| **$E_{\text{g-mpbpe}}$ (mm) ↓ — Min / Median / Mean / Max** | 71.8 / 111.9 / 247.8 / 1062.3 | 59.9 / 91.2 / 104.1 / 200.0 | 66.0 / 101.9 / 139.7 / 915.6 | **51.1 / 73.4 / 77.2 / 131.4** |
| **$E_{\text{mpbpe}}$ (mm) ↓ — Min / Median / Mean / Max** | 20.9 / 29.9 / 40.2 / 134.4 | **18.1** / 27.6 / 28.1 / 48.0 | 24.1 / 30.4 / 33.2 / 107.9 | 18.2 / **23.1 / 23.2 / 28.9** |
| **$E_{\text{mpjpe}}$ ($10^{-3}$ rad) ↓ — Min / Median / Mean / Max** | 569.5 / 739.8 / 778.5 / 1336.1 | 362.0 / 546.0 / 561.7 / 1044.8 | 499.0 / 599.7 / 641.8 / 1397.9 | **355.5 / 467.2 / 483.0 / 678.5** |

- **`TWIST` 50-Clip Unseen MoCap Ablations (`arXiv:2505.02833`, Figs. 6 & 8, `literature-claim`)**:
  - **Online Retargeter Sum of Tracking Error Metrics**: Joint 3D position + orientation optimization reduces error to **`1.52`** (`w/ MoCap Data`) / **`2.09`** (`w/o MoCap Data`), vs **`2.09`** / **`2.36`** for orientation-only retargeting.
  - **Real-Robot G1 Claims**: Zero-shot physical Unitree G1 teleoperation performs box lifting, trash-can uprighting, soccer/door kicking while holding objects, Waltz dancing, and toe-touch reachability (`literature-claim`; not independently replicated in DynamiX Ark).

| `arXiv:2505.02833` Controller Ablation (50 unseen MoCap clips) | Joint Pos (rad) ↓ | Joint Vel (rad/s) ↓ | KeyBody Pos (m) ↓ | Root Pos / Rot / Vel ↓ | Body-Part Pos Error: Head / Elbow / Knee / Hand / Feet (mm) ↓ |
| --- | ---: | ---: | ---: | --- | --- |
| **`RL+BC` (TWIST)** | **0.083** | **0.576** | **0.016** | **0.255 m / 0.483 rad / 0.101 m/s** | 14.0 / **11.3 / 14.2 / 17.6 / 23.4** |
| `RL` (single-stage) | 0.090 | 0.602 | 0.019 | ~0.270 m / 0.554 rad / 0.115 m/s | **13.9** / 13.0 / 16.7 / 20.6 / 26.5 |
| `RL+BC w/o MoCap Data` | 0.119 | 0.637 | 0.024 | 0.406 m / 0.761 rad / 0.146 m/s | 22.1 / 15.9 / 19.2 / 28.5 / 33.7 |
| `DAgger` | 0.113 | — | — | 0.439 m / 0.889 rad / — | 18.8 / 16.0 / 21.9 / 25.0 / 35.1 |

- **`zju3dv/GVHMR`** (`arXiv:2409.06662`, RTX 4090 runtime on 1430 frames / ~45 s: `46.0 s` preprocessing + `0.28 s` core network; vs WHAM `2.0 s` network, SLAHMR `>6 h`):

| Benchmark & Split | Method | `WA-MPJPE_100` ↓ | `W-MPJPE_100` ↓ | `RTE` (%) ↓ | `Jitter` ↓ | `Foot-Sliding` ↓ | `PA-MPJPE` ↓ | `MPJPE` ↓ | `PVE` ↓ | `Accel` ↓ |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **RICH (24 joints)** | `GVHMR` (DPVO / GT) | **78.8** | **126.3** | **2.4** | **12.8** | **3.0** | **39.5** | **66.0** | **74.4** | **4.1** |
| **RICH (24 joints)** | `WHAM` (DPVO) | 109.9 | 184.6 | 4.1 | 19.7 | 3.3 | 44.3 | 80.0 | 91.2 | 5.3 |
| **EMDB-2 (24 joints)** | `GVHMR` (DPVO / GT) | 111.0 / **109.1** | 276.5 / **274.9** | 2.0 / **1.9** | 16.7 / **16.5** | **3.5** | — | — | — | — |
| **EMDB-2 (24 joints)** | `WHAM` (DPVO / GT) | 135.6 / 131.1 | 354.8 / 335.3 | 6.0 / 4.1 | 22.5 / 21.0 | 4.4 | — | — | — | — |
| **EMDB-1 (24 joints)** | `GVHMR` / `WHAM` | — | — | — | — | — | **42.7** / 50.4 | **72.6** / 79.7 | **84.2** / 94.4 | **3.6** / 5.3 |
| **3DPW (14 joints)** | `GVHMR` / `WHAM` | — | — | — | — | — | 36.2 / **35.9** | **55.6** / 57.8 | **67.2** / 68.7 | **5.0** / 6.6 |

### Released vs Unshipped Artifacts

- **Released**: Full `hhtools` Python package, WebUI, CLI, `hhtools-mcp` server, `0.1.6(beta)` Desktop installers (Win/Linux/macOS), 30 demo motions, and 7 robot preset downloaders; `Roboparty/GMR` code (`ik_config_manager`, retargeting/slicing scripts); `zju3dv/GVHMR` training/inference code and `gvhmr_siga24_release.ckpt` instructions.
- **Not Bundled / External**: Licensed MPI `SMPL` / `SMPL-H` / `SMPL-X` body model weights, full external motion datasets (adapters only), and `GVHMR` runtime/weights (must be installed separately by the user; unsupported in macOS `hhtools`). Highlight videos on `roboparty.github.io/human-humanoid-tools/` are marked `Video coming soon`.

---

## 5. Sources & Provenance

- [Source: Retargeting Matters — General Motion Retargeting (GMR, arXiv:2510.02252)](../sources/paper-gmr.md)
- [Source: TWIST — Teleoperated Whole-Body Imitation System (arXiv:2505.02833)](../sources/paper-twist.md)
- [Source Paper: GVHMR (arXiv:2409.06662v1)](../sources/paper-gvhmr.md)
- [Source: Party OS hhtools, GMR & GVHMR Documentation and Paper Survey](../sources/party-os-hhtools-and-retargeting.md)
- [Source: RoboParty Party OS Catalog & Org Inventory (2026-12-10)](../sources/party-os-catalog-2026.md)
