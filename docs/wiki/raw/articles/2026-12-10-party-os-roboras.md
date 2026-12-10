# Raw Clipping: Party OS RoboRAS (2026-12-10)

Immutable raw clipping compiled strictly from `Roboparty/RoboRAS` README/LICENSE and `arXiv:2612.12589` (no implementation source code inspected).

## 1. Sources Inspected

- `https://github.com/Roboparty/RoboRAS` (`README.md`, `LICENSE`) — first-party `fork=false`, `2` stars, `RoboRAS Non-Commercial Research License`, default branch `main`, pushed `2026-12-10`.
- `https://arxiv.org/abs/2612.12589` & `https://arxiv.org/html/2612.12589v1` — *RoboRAS: A Unified Calibration and Domain Randomization System for Zero-Shot Sim-to-Real* (Zengxiang Huang*, Zhexiong Wang*, ..., Haifeng Zhang†, Qiaozhi Wang†; Dec 8, 2026).

## 2. Inaccessible / Missing Targets & Portal Status

- `https://lab.roboparty.com/en/projects/roboras` -> HTTP `404`.
- `https://roboparty.com/documents/party-os?doc=roboras&lang=en` -> HTTP `200` (`79,320` bytes) silent fallback serving `Introduction | RoboParty Docs`.
- Unlisted in `Roboparty/Party_OS` (`README.md` / `build_roadmap.py`), though `Scene2Sim` explicitly references `RoboRAS` via its `ras/scene-package/1` interchange contract.
- Unbundled external artifacts required to run dataset-backed calibration or live hardware checks: raw real-robot capture datasets (`ROBORAS_DATA_DIR` with `task.json`, `calibration.json`), RP1 experiment module (`ROBORAS_RP1_EXP_DIR`), RP1 SAEP artifact `s2r_artifact_rp1.npz` (`ROBORAS_RP1_OUT_DIR`), and robot SDK / robot-side `ras` interface (`python-can`, `piper_sdk`, `pyrealsense2`).

## 3. Extracted Facts: `RoboRAS` (`Roboparty/RoboRAS`, `arXiv:2612.12589`)

- **License**: `RoboRAS Non-Commercial Research License` (Copyright 2026 Zengxiang Huang; free for non-commercial academic, educational, and research purposes; commercial use requires prior written permission from RoboParty / Tongji authors).
- **Problem & Architecture**: *Robot Reality-Alignment System* (R2S2R) aligning physics simulators with arbitrary tree-structured robots using only onboard sensors and low-cost planar ChArUco/calibration boards (no external metrology).
  1. **Real-to-Sim Calibration (Static–Dynamic Bipartite Factor Graph)**:
     - Splits unknowns `eta = (eta_s, eta_dyn)` at the joint-command interface into static subgraph `G_s` (`eta_geom`: base/joint-zero, link tolerances, backlash, gravitational compliance; `eta_sens`: mean camera mounts, bracket deflection, intrinsics; `nu`: board poses/deformation, inter-session shifts, fingertip-marker poses) on product manifold `M = (S^1)^{n_a} x SE(3)^{n_g} x R_{>0}^{n_+} x R^{n_euc}`, and dynamic subgraph `G_d` (command-shaping pre-filter `eta_ctrl,A` including discrete control-cycle delay + servo actuation `eta_ctrl,B` including rotor inertia).
     - **Posterior Collapse Elimination**: Separates per-pixel homography noise `R_i` from shared pose-level systematic biases `Sigma_hat_{b,c}` via one-shot method-of-moments + positive-definite cone projection, computing two-level **Godambe sandwich covariance** `V_s = A^{-1}(B + I_P)A^{-1}` validated by a held-out chi-square scale test (`kappa_{max,c} = max(1, kappa_hat_{hi,c})` at 95% UCB). Explains why naive independent-noise posteriors (`I_eta^{-1}`) collapse by shrinking with tens of thousands of corners rather than tens of independent physical poses.
     - **Dynamic Identification**: Outer loop enumerates integer control-cycle delays; inner loop optimizes continuous pre-filter/actuator parameters over a log-bounded domain, with block-jackknife covariance `Sigma_hat_dyn`.
  2. **Sim-Admissible Equivalent Projection (SAEP) & Tuning-Free DR**:
     - Partitions `eta_s` into simulator-tunable `theta in R^d` (base, joint-zero, mean camera-mount) vs fixed hardware `psi in R^{d_psi}`. Solves workspace-weighted least squares `K = H_theta^{-1} <G_theta^T W G_psi>` to fold `psi` into `theta_hat_eff = theta_hat + K mu_psi` with covariance `Sigma_hat_eff`, and absorbs unmappable orthogonal camera residuals `Sigma_hat_{rem,c}` into camera extrinsic bias `b_c`.
     - Derives a Clopper–Pearson + chi-square geometric lower bound `S_LB^geom(gamma)` on expected real-world success, showing `gamma = kappa_bar = 1` is uniquely optimal without manual DR tuning or real-world rollouts.
- **Platforms & Grounding**:
  - **Dual-Arm AgileX Piper**: `73 -> 16` dim SAEP (left/right), 10 arms (`137` samples). Also used for real-world ACT policy pick-and-place validation (`100` trials/scheme).
  - **Tri-Camera Wheeled-Arm RPW1 / Luna**: `213 -> 52` dim SAEP (`59` views).
  - **Humanoid RoboParty RP1**: `140 -> 22` dim SAEP, fingertip-tag calibration with self-occlusion visibility filtering (`rp1/rp1_ft2.py`, `rp1/s2r_fold_rp1_v3.py`), `33` camera samples + `24` dynamic trajectory samples.
- **Benchmarks (`arXiv:2612.12589`, Tables 1–3 & Fig. 1)**:
  - **Static Calibration (Table 1, Wrist px / Head px / Flange 3D mm)**:
    - Piper: `4.73 px / 6.58 px / 5.93 mm` (vs OpenCV hand-eye `12.91 / 15.32 / 14.52 mm`, FIGAROH `6.72 / 11.11 / 14.14 mm`).
    - Luna: `0.72 px / 0.25 px / 8.28 mm` (vs OpenCV `17.28 / 0.79 / 46.53 mm`).
    - RP1: `7.53 px / 2.36 px / 6.87 mm` (vs OpenCV `58.22 / 242.68 / 13.07 mm`, `robot_calibration` `9.32 / 2.51 / 6.92 mm`, conventional joint LS `8.73 / 2.49 / 6.38 mm`). Cuts visual reprojection error by `27%–84%` over open-source tools.
  - **Dynamic Tracking**: `1.0–2.6 mrad` joint tracking error (`1.03 mrad` on RP1 vs `57.3–263.6 mrad` for nominal/baseline actuator models), reducing closed-loop 3D flange error from `68.52 -> 7.34 mm`.
  - **Held-Out 90% Coverage / Error-to-Std Ratio (Table 2, ideal ratio = 1)**: Indep.-noise posterior `0.0% (104.9)` Piper, `1.7% (5.18)` Luna, `0.0% (18.4)` RP1 camera, `0.0% (15.03)` RP1 dynamics (`<2%` overall) -> RoboRAS `91.2% (1.01)` Piper, `98.3% (0.78)` Luna, `97.0% (0.92)` RP1 camera, `87.5% (1.16)` RP1 dynamics (`93.3%` overall).
  - **SAEP Workspace Mismatch (Table 3, Var. Captured / Direct Trunc. mm & mrad / SAEP mm & mrad)**: Piper left (`73->16`): `70.5%`, `5.01/12.31` -> `2.48/4.70`; Piper right (`73->16`): `62.5%`, `4.71/20.46` -> `4.11/6.75`; Luna (`213->52`): `70.8%`, `6.62/36.79` -> `4.95/7.88`; RP1 (`140->22`): `95.2%`, `13.72/39.33` -> `5.42/11.25` (`62%–79%` orientation mismatch reduction).
  - **Zero-Shot Real-World Pick-and-Place (Piper, ACT, 100 trials/scheme)**: `88%` zero-shot success with RoboRAS SAEP (`gamma = 1`) without manual DR tuning.
- **Released Modules**: `core/` (`r2s_common.py`, `nh.py`, `s2lib.py`, `pnp_planar.py`, `ftvis.py`), `piper/`, `rpw1/` (`model_p.py`, `fit_p.py`, `cov_rpw.py`, `s2r_fold/manifold_core.py`), `rp1/` (`rp1_ft2.py`, `s2r_fold_rp1_v3.py`), `dr_collect/c2_dr.py` (16-D DR sampler), and `daily_check/` (CLI + passive read-only web UI).
