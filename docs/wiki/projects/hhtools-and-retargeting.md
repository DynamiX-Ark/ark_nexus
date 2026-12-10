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
> **Code shipped (`maturity: upstream-fork`)**: Public code repositories exist for all three components (`Roboparty/human-humanoid-tools` first-party `fork=false`, `Roboparty/GMR` modified copy of `YanjieZe/GMR`, and external `zju3dv/GVHMR`), plus desktop installers (`0.1.6(beta)`) for `hhtools`. All claims, speeds, and accuracy metrics on this page are compiled strictly from documentation, READMEs, and `arXiv:2409.06662` (`evidence_tier: literature-claim`; implementation source code was not inspected).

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

### `Roboparty/GMR`
Fork of `YanjieZe/GMR` (`arXiv:2510.02252`, `arXiv:2505.02833`) adding `ik_config_manager` auto-generation (from `GMR_autoik`: optimizes `human_scale` and `pos/quat_offset` from T-pose JSON/BVH/SMPL-X) and `--save_slice` dataset slicing (`--save_as_pkl` for AMP, `--save_as_csv` for BeyondMimic). Uses `mink` differential IK over `mujoco` to convert SMPL-X (AMASS, OMOMO), BVH (LAFAN1, Nokov), FBX (OptiTrack offline & real-time streaming), PICO XRoboToolkit streaming (TWIST2), and GVHMR `hmr4d_results.pt` into `(root_pos, root_rot, joint_pos)`.

### `zju3dv/GVHMR` (`arXiv:2409.06662`)
Predicts world-grounded SMPL-X local poses ($\theta \in \mathbb{R}^{21 \times 3}$), shape ($\beta \in \mathbb{R}^{10}$), camera-frame trajectory, and gravity-aware world trajectory from monocular video without autoregressive drift:
- **Gravity-View (GV) Coordinates**: Per-frame frame defined by gravity $\vec{y}=\vec{g}$ and camera view $\overrightarrow{view}=[0,0,1]^T$ ($\vec{x}=\vec{y}\times\overrightarrow{view}$, $\vec{z}=\vec{x}\times\vec{y}$). Estimating orientation $\Gamma_{GV}^t$ in GV resolves yaw ambiguity; frame-to-frame rotations $R_{\Delta GV}^t$ reduce to 1-DoF rotation around gravity using camera relative rotations $R_\Delta^t$ (DPVO, SimpleVO, or GT gyro).
- **Relative Transformer & Post-Processing**: Early-fuses YOLOv8 bounding boxes, ViTPose 2D keypoints, HMR2.0 ViT image features, and relative camera rotations into 512-d tokens, processed by a 12-layer, 8-head Transformer with Rotary Positional Embedding (RoPE) and receptive-field mask (`L=120`) for arbitrary-length parallel inference. Multitask MLPs output SMPL-X parameters, root velocity, and stationary probabilities (hands, toes, heels), refined via CCD-IK to suppress foot sliding.

---

## 3. Humanoid Physical Grounding

- **Target Embodiments**:
  - `hhtools` installs 7 curated URDF presets (`scripts/install_builtin_robots.py`): `rp1` (ROBOTO 01, `28` DoF; listed as stale `roboto_01` in `roboparty.com?doc=hhtools` §1.5), `g1_29dof` (Unitree G1, `29` DoF), `roboto_origin` (RPO, `23` DoF), `agibot_x2_ultra` (AgiBot X2, `31` DoF), `asimov_1` (`23` DoF), `fourier_gr2` (`29` DoF), and `berkeley_humanoid_lite` (`22` DoF), plus drag-and-drop custom URDF auto-scaffolding (`robot.yaml`).
  - `Roboparty/GMR` lists 3 configured robots: `unitree_g1` (`29` DoF = 12 leg + 3 waist + 14 arm), `unitree_g1_with_hands` (`43` DoF = + 14 hand), and `Roboparty Origin` (`23` DoF = 12 leg + 1 waist + 10 arm).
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

### Literature Benchmarks (Reported in READMEs / `arXiv:2409.06662`)

- **`hhtools`**: Retargets a complex clip in `~30 s` (`README.md`, `roboparty.com?doc=hhtools`). No quantitative tracking/policy benchmark table is published in `hhtools` docs.
- **`Roboparty/GMR`** (CPU retargeting throughput, `README.md`): `60~70 FPS` on AMD Ryzen Threadripper 7960X (24-core); `35~45 FPS` on 13th Gen Intel Core i9-13900K (24-core).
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
