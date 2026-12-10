---
title: "Party OS: RoboRAS (Unified Calibration & SAEP Domain Randomization)"
type: project
status: active
confidence: high
evidence_tier: literature-claim
created: 2026-12-10
updated: 2026-12-10
last_verified: 2026-12-10
verified_at: 2026-12-10
sources_read:
  - "https://github.com/Roboparty/RoboRAS (README.md, LICENSE)"
  - "https://arxiv.org/abs/2612.12589"
  - "https://arxiv.org/html/2612.12589v1"
sources_inaccessible:
  - "https://lab.roboparty.com/en/projects/roboras (404)"
  - "https://roboparty.com/documents/party-os?doc=roboras&lang=en (200 silent fallback to Introduction)"
  - "Unbundled capture datasets, s2r_artifact_rp1.npz, RP1 experiment module, and robot SDK / ras interface packages"
maturity: "upstream-fork"
supersedes: []
superseded_by: null
repo_refs: {}
sources:
  - "../sources/party-os-roboras.md"
  - "../sources/party-os-catalog-2026.md"
  - "../sources/paper-roboras.md"
related_adrs: []
relations:
  applies_to:
    - "../embodiments/unitree-g1-and-rp1.md"
  depends_on:
    - "../concepts/sim2real-and-deployment-engineering.md"
    - "../concepts/embodiment-dynamics-and-actuator-modeling.md"
  uses:
    - "../projects/simulation-and-deployment.md"
  validates: []
  contradicts: []
---

# Party OS: RoboRAS (Unified Calibration & SAEP Domain Randomization)

> [!NOTE] Code Release Status & Evidence Scope
> **Code shipped (`maturity: upstream-fork`)**: `Roboparty/RoboRAS` is a public first-party (`fork=false`) GitHub repository releasing the calibration solver, two-level Godambe covariance, SAEP projection, 16-D DR sampler, and passive daily-check UI (`README.md` / `arXiv:2612.12589`, Dec 8, 2026), while raw calibration captures, RP1 pre-fitted artifacts, and robot SDK / `ras` runtime packages are external. All claims and numbers below are compiled from documentation and `arXiv:2612.12589` (`evidence_tier: literature-claim`; implementation source code was not inspected).

---

## 1. Provenance, Party OS Placement & DynamiX Ark Relationship

- **Paper Receipt**: [Source Paper: RoboRAS (arXiv:2612.12589v1)](../sources/paper-roboras.md).

- **Repository & Ownership**: First-party `Roboparty/RoboRAS` (`fork=false`, `2`★, pushed `2026-12-10`), companion code for `arXiv:2612.12589` (Zengxiang Huang*, Zhexiong Wang*, ..., Haifeng Zhang†, Qiaozhi Wang†).
- **License**: **RoboRAS Non-Commercial Research License** — free for non-commercial academic, educational, and research use; commercial products, services, paid consulting, or for-profit internal deployment require prior written permission.
- **Party OS & Portal Status**: **Unlisted** in `Roboparty/Party_OS` (`README.md` / `build_roadmap.py`), `roboparty.com/documents/party-os` (`?doc=roboras` silently returns `Introduction`), and `lab.roboparty.com` (`/en/projects/roboras` returns `404`). Conceptually sits in **Party Infra** (`Real2Sim2Real` / `sim2real & real2sim` roadmap track), pairing directly with `Roboparty/Scene2Sim` via its `ras/scene-package/1` bundle format and robot-side `ras` calibration interface.
- **Relationship to DynamiX Ark**: Upstream Real-to-Sim-to-Real calibration and domain-randomization reference covering **RoboParty RP1** (a reference embodiment in [Unitree G1 & RP1](../embodiments/unitree-g1-and-rp1.md)). Currently not integrated into local [RL Deploy](simulation-and-deployment.md) or [MimicPortal](mimic-portal.md).

---

## 2. Problem Formulation & Method Architecture

RoboRAS (*Robot Reality-Alignment System*) connects Real-to-Sim calibration and Sim-to-Real domain randomization (DR) without external metrology, using only onboard cameras/encoders and low-cost planar ChArUco boards:

1. **Command-Decoupled Real-to-Sim Calibration**:
   - **Static–Dynamic Partitioning**: Partitions a bipartite factor graph at the joint-command interface into a static visual subgraph $\mathcal{G}_s$ and a dynamic trajectory subgraph $\mathcal{G}_d$.
   - **Static Manifold MAP ($\mathcal{G}_s$)**: Optimizes $\bm{\eta}_s = (\bm{\eta}_{\mathrm{geom}}, \bm{\eta}_{\mathrm{sens}}, \bm{\nu})$ on product manifold $\mathcal{M} = (S^1)^{n_a} \times SE(3)^{n_g} \times \mathbb{R}_{>0}^{n_+} \times \mathbb{R}^{n_{\mathrm{euc}}}$, jointly fitting base/joint-zero offsets, link tolerances, backlash, gravitational compliance, camera mounts, bracket deflection, intrinsics, and board/fingertip-marker nuisances via tangent-space retraction.
   - **Bias-Separated Godambe Sandwich Covariance**: Independently estimates per-pixel homography noise $\bm{R}_i$ vs shared pose-level systematic biases $\hat{\bm{\Sigma}}_{b,c}$ (method-of-moments + positive-definite projection), producing $\bm{V}_s = \bm{A}^{-1}(\bm{B}+\bm{I}_P)\bm{A}^{-1}$ scaled by a held-out $\chi^2$ test ($\kappa_{\max,c} = \max(1, \hat{\kappa}_{\mathrm{hi},c})$ at 95% UCB). This eliminates posterior collapse where naive independent-noise posteriors $\bm{I}_\eta^{-1}$ shrink with tens of thousands of corners instead of tens of physical poses.
   - **Dynamic Identification ($\mathcal{G}_d$)**: Resolves phase-lag aliasing between discrete control-cycle delays (outer integer search) and continuous command-shaping pre-filter $\bm{\eta}_{\mathrm{ctrl,A}}$ + servo/rotor-inertia parameters $\bm{\eta}_{\mathrm{ctrl,B}}$ (inner log-bounded solve), with block-jackknife covariance $\hat{\bm{\Sigma}}_{\mathrm{dyn}}$.
2. **Sim-Admissible Equivalent Projection (SAEP) & Tuning-Free DR**:
   - Splits $\bm{\eta}_s$ into simulator-tunable parameters $\bm{\theta}\in\mathbb{R}^d$ (base, joint-zero, mean camera-mount) vs non-tunable hardware terms $\bm{\psi}\in\mathbb{R}^{d_\psi}$.
   - Solves workspace-weighted least squares $\bm{K} = \bm{H}_\theta^{-1}\langle \bm{G}_\theta^\top \bm{W} \bm{G}_\psi\rangle$ to fold $\bm{\psi}$ into $\hat{\bm{\theta}}_{\mathrm{eff}} = \hat{\bm{\theta}} + \bm{K}\bm{\mu}_\psi$ and $\hat{\bm{\Sigma}}_{\mathrm{eff}}$, while absorbing unmappable orthogonal camera residuals $\hat{\bm{\Sigma}}_{\mathrm{rem},c}$ into camera extrinsic bias $\bm{b}_c \sim \mathcal{N}(\bm{0}, \kappa_{\max,c}^2\hat{\bm{\Sigma}}_{b,c} + \hat{\bm{\Sigma}}_{\mathrm{rem},c})$.
   - Derives a Clopper–Pearson + $\chi^2_d$ geometric lower bound $S_{\mathrm{LB}}^{\mathrm{geom}}(\gamma)$ showing scale $\gamma=\bar{\kappa}=1$ is optimal without manual DR bounds or real-world policy rollouts.

---

## 3. Humanoid Physical Grounding

- **Platforms Evaluated**:
  - **Dual-Arm AgileX Piper**: `73 -> 16` SAEP reduction (left/right), 10 arms (`137` held-out samples). Used for **zero-shot real-world ACT policy pick-and-place** (`100` trials/scheme).
  - **Tri-Camera Wheeled-Arm RPW1 / Luna**: `213 -> 52` SAEP reduction (`59` views).
  - **Humanoid RoboParty RP1**: `140 -> 22` SAEP reduction (`rp1/rp1_ft2.py`, `rp1/s2r_fold_rp1_v3.py`), using fingertip-tag calibration with self-occlusion visibility filtering (`core/ftvis.py`), evaluated on `33` held-out camera samples and `24` dynamic trajectory samples.
- **Simulation vs Hardware Scope**: Humanoid **RP1** is validated in static reprojection/flange calibration, dynamic trajectory tracking (`1.03 mrad`), held-out 90% uncertainty coverage, and SAEP workspace projection, whereas the closed-loop zero-shot manipulation trials (`88%`) were conducted on **AgileX Piper**, not on humanoid RP1.

---

## 4. Literature Benchmarks & Released vs Unshipped Artifacts

### Literature Benchmarks (`arXiv:2612.12589`, Tables 1–3 & Fig. 1)

- **Static Calibration (Table 1 — Wrist / Head reprojection RMS [px] & Flange 3D error [mm])**:
  - **Piper**: RoboRAS **`4.73 px / 6.58 px / 5.93 mm`** (vs OpenCV hand-eye `12.91 / 15.32 / 14.52 mm`, FIGAROH `6.72 / 11.11 / 14.14 mm`, Empirical Bayes `5.03 / 6.77 / 6.02 mm`).
  - **Luna (RPW1)**: RoboRAS **`0.72 px / 0.25 px / 8.28 mm`** (vs OpenCV `17.28 / 0.79 / 46.53 mm`, Config-dependent kinematics `0.71 / 0.25 / 9.23 mm`).
  - **Humanoid RP1**: RoboRAS **`7.53 px / 2.36 px / 6.87 mm`** (vs OpenCV `58.22 / 242.68 / 13.07 mm`, `robot_calibration` `9.32 / 2.51 / 6.92 mm`, conventional joint LS `8.73 / 2.49 / 6.38 mm`; open-source `FIGAROH` reports `8.25 / 2.14 / 10.56 mm`).
  - **Cross-Platform Visual Reduction**: Reduces visual reprojection error by `27%–84%` over open-source tools on **Piper and Luna** (up to `84%` across platforms per the abstract), while outperforming external calibration tools in 3D flange accuracy across all three embodiments.
- **Dynamic Tracking**: Joint tracking error `1.0–2.6 mrad` across platforms (`1.03 mrad` on RP1 vs `57.3–263.6 mrad` for nominal/baseline actuator models), reducing closed-loop 3D flange error from `68.52 -> 7.34 mm`.
- **Held-Out 90% Coverage & Error-to-Std Ratio (Table 2, ideal ratio = `1`)**:
  - Indep.-noise posterior: Piper `0.0%` (`104.9`), Luna `1.7%` (`5.18`), RP1 camera `0.0%` (`18.4`), RP1 dynamics `0.0%` (`15.03`), `<2%` overall.
  - RoboRAS: Piper `91.2%` (`1.01`), Luna `98.3%` (`0.78`), RP1 camera `97.0%` (`0.92`), RP1 dynamics `87.5%` (`1.16`), **`93.3%` overall**.
- **SAEP Workspace Mismatch (Table 3, Variance Captured & mm / mrad vs Direct Truncation)**:
  - Piper left (`73->16`): `70.5%` var, **`2.48 / 4.70`** (vs `5.01 / 12.31`).
  - Piper right (`73->16`): `62.5%` var, **`4.11 / 6.75`** (vs `4.71 / 20.46`).
  - Luna (`213->52`): `70.8%` var, **`4.95 / 7.88`** (vs `6.62 / 36.79`).
  - RP1 (`140->22`): `95.2%` var, **`5.42 / 11.25`** (vs `13.72 / 39.33`). Cuts orientation mismatch by `62%–79%`.
- **Zero-Shot Real-World Pick-and-Place (Piper, ACT, 100 trials/scheme)**: **`88%`** success with RoboRAS SAEP ($\gamma=1$) without manual DR tuning (outperforming no DR, hand-tuned DR, collapsed posterior, and direct truncation).

### Released vs Unshipped Artifacts

- **Released**: Core calibration & covariance solver (`core/nh.py`, `s2lib.py`, `pnp_planar.py`, `ftvis.py`), product-manifold / SAEP library (`rpw1/s2r_fold/manifold_core.py`), platform scripts (`piper/`, `rpw1/`, `rp1/`), 16-D posterior-guided DR sampler (`dr_collect/c2_dr.py`), and offline covariance/daily-check CLI + passive read-only web UI (`daily_check/`).
- **Unbundled / External**: Real-robot calibration capture datasets (`ROBORAS_DATA_DIR`), RP1 experiment module (`ROBORAS_RP1_EXP_DIR`), `s2r_artifact_rp1.npz` (`ROBORAS_RP1_OUT_DIR`), and robot SDK / robot-side `ras` interface (`python-can`, `piper_sdk`, `pyrealsense2`).
