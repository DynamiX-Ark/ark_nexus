# Raw Audit: VIStream & Unlisted Research Papers (`From Hitter to Player`, `RP_VLA / SNAP-RL`)

Collected on `2026-12-10` from `CN-MingZheLiu/vistream` README/docs/website JSONs/PDF text, `arXiv:2610.14067`, `roboparty.com/articles/icra-2026-vla`, and `Roboparty/RP1/README.md`. No implementation source files (`.py`, `.cpp`, `.cu`) were inspected.

## 1. Cross-Source Listing & Release Status

| Item | Upstream / Source | Code Status | Where Listed vs. Missing |
| --- | --- | --- | --- |
| **VIStream** | `CN-MingZheLiu/vistream` (`3` stars, `license: null` in GitHub metadata; third-party notices in `core/licenses/`) | **Source-only release** (`core-code-20261014`, `core/` dir); excludes checkpoints, datasets, offline environment, compiled CUDA/native libs, and precomputed trajectories | Linked in `Roboparty/RP1/README.md` (`Mingzhe Liu. *ICRA*`); **absent** from `Party_OS/README.md` & `roboparty.com/documents/party-os`; `https://lab.roboparty.com/en/projects/vistream` returns **`404`**. |
| **From Hitter to Player** | `arXiv:2610.14067` (Fanrong Dong et al., Oct 2026, incl. RoboParty Lab; `https://mufanmufan.github.io/hitter-to-player/`) | **Paper-only** (no public code repo linked) | Linked in `Roboparty/RP1/README.md`; **absent** from `Party_OS/README.md` & `lab.roboparty.com`; maps conceptually to `HOI (high-dynamic: ball sports)` roadmap node. |
| **RP_VLA / SNAP-RL** | `https://roboparty.com/articles/icra-2026-vla` (June 2026) | **Article/page-only** (no public repo shipped) | Official RoboParty news/tech article; maps conceptually to `VLA / WAM` roadmap node in `Party_OS` (`RP_VLA` repo unreleased). |

## 2. VIStream Architecture, Inputs & Numbers (`VIStream-paper.pdf`, Website, `core/README.md`, `reproduction-guide.txt`)

- **Problem & Architecture**: Augments a frozen streaming visual geometric foundation model (`LingBot-Map`, providing camera-to-world pose `B_t = [R^v_t, p^v_t]`, depth `D^v_t`, intrinsics `K_t`, confidence) with a frozen monocular-inertial expert (`ORB-SLAM3` with loop closure off in primary runs). No retraining of either upstream model.
  1. *Calibrate*: Body-to-camera transform `T^e_{WC,t} = T^e_{WB,t} T_{BC}`; depth-ratio metric scale `l_{tj} = log D^v_t(u_{tj}) - log z^e_{tj}`, `s_t = exp(median_j l_{tj})` across `>=32` bilinear-supported pixels (confidence `>= 1.5`), accepted if MAD `<= log 1.5`; first accepted `s_0` defines persistent `g_0 = 1/s_0`.
  2. *Admit motion*: Rotation admitted if angular rate `<= 8 rad/s`; translation admitted if fixed scale initialized and `||d_e|| / (z^e_med * dt) <= 5 s^-1` (`>=5` positive depths).
  3. *Integrate & continue*: Admits valid expert increments `[R_e, s_0 d_e]`, falling back component-wise to visual increments `[R_v, d_v]` during interruptions/resets; optional frozen-depth 3D readout `P_t(u) = R_t(g_0 D^v_t(u) K^-1 u_bar) + g_0 p_t`.
- **Sensor & Hardware Context**: Monocular RGB + synchronized IMU (`a, omega`) on EuRoC (`11` seqs), TUM-VI (`6` rooms), Oxford Spires (`3` seqs, `3,840` arrivals at `~20 Hz`, `193 s`, 95th-pct gyro `36.23 / 41.93 / 37.38 deg/s`), and KITTI `00-10` (stride-6+last; seq `03` has no matching IMU). Validated runtime used Ubuntu `22.04` x86_64, NVIDIA `H20-3e` GPUs, driver `550.127.08`, `Torch 2.8.0+cu128`. Instrumented shared-H20 throughput: `1.527 / 1.531 / 1.557` first outputs/s (`2,515 / 2,508 / 2,467 s` for `193 s` Oxford sequences — non-real-time vs `20 Hz` input).
- **Reported Benchmark Results (`paper-cohort.json`, `VIStream-paper.pdf`, `kitti-results.json`)**:
  - *Primary 17-sequence cohort* (`11` EuRoC + `6` TUM-VI x `3` reps = `51` inertial runs, `126,045` common GT frames): mean Sim(3) ATE drops from `2.0764 m` (`LingBot-Map`) to `0.7274 m` (`VIStream`), **`64.97%` reduction** (`95%` CI `[-2.1605, -0.6574] m`; improves `15/17` seq means and `46/51` runs; EuRoC `2.6974 -> 0.6322 m`, TUM-VI `0.9379 -> 0.9021 m`).
  - *Persistent vs. epoch-local scale* (`51` runs): `1.2396 -> 0.7274 m` (**`41.32%` reduction**, `95%` CI `[-0.9932, -0.1406] m`, improves `43/51` runs and `16/17` seqs).
  - *Same-expert SE(3) & RPE* (`51` runs, metric-published support): SE(3) ATE `3.5149 -> 1.0779 m` (**`69.33%` reduction**); adjacent t-RPE `0.187749 -> 0.016901 m` (**`91.00%` reduction**).
  - *Oxford 3-seq metric SE(3) ATE* (`Christ Church 02 / Keble 04 / Observatory 01`): Visual `30.722 / 31.230 / 39.218 m` vs VIStream `1.920 / 28.863 / 29.603 m`.
  - *KITTI `00-10` separate offline repair rerun* (`2026-10-12`, `11` seqs / `132` stages, `kitti-results.json`): `LingBot-Map` `32.49 m` (`32.4867`) -> `VIStream loop off` `15.25 m` (`15.2491`, `-53.06%`) -> `VIStream loop on` `9.10 m` (`9.0951`, `-72.00%`), status `PASS` / `NOT_REPRODUCED` vs earlier repaired `15.08 / 10.41 m` and distinct from paper Table III archived ORB (`16.52 / 9.53 m`).
  - *Web demo caveat*: Interactive browser demos (`EuRoC MH05`, `V2_03`, `KITTI 06`) replay recorded JSON trajectories and do not run live inference.

## 3. Non-Code Cross-References in `RP1` / `roboparty.com`

- **`From Hitter to Player` (`arXiv:2610.14067`)**: 3-stage competitive humanoid table tennis on **Unitree G1** using continuous ball landing target as interface: (1) target-conditioned whole-body motor policy (model-based strike planner + learned controller), (2) closed-loop rally motor self-play (opponent-independent targets), (3) frozen motor stack + competitive stroke-level target-selection self-play. Wins **`89%`**, **`82%`**, and **`73%`** of points vs. center, random, and away-from-opponent baselines; supports complete **11-point games** on real G1 hardware against a recreational human opponent (forehand & backhand).
- **`RP_VLA / SNAP-RL` (`roboparty.com/articles/icra-2026-vla`)**: End-to-end VLA entry winning **2nd overall** out of `526` teams (`27` countries) in ICRA 2026 AgiBot World Challenge Reasoning-to-Action track, and **1st place** on `Restocking & Organizing Shelves` and `Sorting Packages Continuous` (plus `Serving Popcorn`, `Clearing the Desk`). Uses OOD heuristic task reset, `SNAP-RL` sparse-anchor GP latent noise guidance over Flow-VLA, action-chunk truncation + temporal downsampling, and `5:1` sim:real mixed training ratio.
