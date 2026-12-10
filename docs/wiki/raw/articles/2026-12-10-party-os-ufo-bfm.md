# UFO & TeCH — Raw Documentation, Project Page & Technical Reports Snapshot (2026-12-10)

Immutable raw snapshot compiled strictly from documentation, project pages, and PDF technical reports (`literature-claim`; no implementation source code inspected).

## 1. Inspected Sources & Access Status

| Surface | URL | Status | Notes |
| --- | --- | --- | --- |
| GitHub `UFO` README (`main`) | `https://raw.githubusercontent.com/Roboparty/UFO/main/README.md` | `200` | First-party `Roboparty/UFO` (`fork=False`, `CC BY-NC 4.0`, RPO `CERN-OHL-W-2.0`). |
| GitHub `UFO` LICENSE | `https://raw.githubusercontent.com/Roboparty/UFO/main/LICENSE` | `200` | Creative Commons Attribution-NonCommercial 4.0 International. |
| GitHub `UFO` docs (`main`) | `docs/{ARCHITECTURE,TRAIN_INFERENCE,ROBOT_ADAPTATION}.md` | `200` | Updated `mjlab` `ufo/` package layout (`2026-10-15` refactor). |
| GitHub `UFO` README (`deploy`) | `https://raw.githubusercontent.com/Roboparty/UFO/deploy/README.md` | `200` | G1-only ONNX/ZMQ/CycloneDDS sim2sim & onboard sim2real stack. |
| UFO Project Page | `https://roboparty.github.io/UFO/` | `200` | Overview, `2026-10-15` H20 benchmarks, TeCH & multi-robot demos. |
| `UFO.pdf` Technical Report | `https://roboparty.github.io/UFO/assets/UFO.pdf` | `200` | `24` pages (`10.89 MB`), dated `July 14, 2026`; covers `UFO-FB` & `UFO-TeCH`. |
| Party OS Docs Portal (`ufo`) | `https://roboparty.com/documents/party-os?doc=ufo&lang=en` | `200` | User guide; still documents legacy `humanoidverse/` layout & `MJLab 1.4.0`. |
| RoboParty Lab (`ufo`) | `https://lab.roboparty.com/en/projects/ufo` | `200` | Listed under `System0` (`2026-07-14`); folds `TeCH` into `UFO`. |
| TeCH Article | `https://roboparty.com/articles/tech` | `200` | Chinese article mirroring `TECH.pdf`. |
| `TECH.pdf` Technical Report | `https://assets.roboparty.com/web/documents/articles/tech/TECH.pdf` | `200` | `10` pages (`6.29 MB`), anonymous review Paper-ID 18 (`IsaacLab` experiments). |
| GitHub REST API | `https://api.github.com/repos/Roboparty/UFO` | `403` | Unauthenticated API rate limit. |
| TeCH dedicated doc/lab URLs | `roboparty.com?doc=tech`, `lab.roboparty.com/en/projects/tech` | Absent / `404` | `?doc=tech` silently falls back to `Introduction`; `lab` folds TeCH into `UFO`. |

## 2. `Roboparty/UFO` (`main` & `deploy` Branches) Documentation Summary

- **2026-10-15 Update**: Replaced legacy `humanoidverse/` package layout with `ufo/` (`mjlab 1.6.0` / `MuJoCo 3.11.0`, `PyTorch 2.7.1 / CUDA 12.8`, `NCCL 2.26.5`), unified `g1` / `rp1` / `rpo` and `fb` / `tech` CLI (`./run_train.sh --robot g1|rp1|rpo --agent fb|tech`), fixed reset-boundary observations and contact-force sign, and released `xuewang/UFO-MotionData` + `xuewang/ufo-g1-policy`.
- **8x NVIDIA H20 192M-step FB / `mjlab` runs (`BF16`, `1024` envs/GPU, batch `1024`, 6 residual layers, shared critic, 16 updates/step)**:
  - `G1: original DR + original reward`: `12,440 FPS`, Last EMD `0.6655`, `4 h 45 min`.
  - `G1: extended DR + original reward`: `12,467 FPS`, Last EMD `0.7406`, `~4 h 51 min`.
  - `G1: extended DR + updated reward`: `12,217 FPS`, Last EMD `0.7554`, `4 h 55 min`.
  - `RP1: baseline`: `12,485 FPS`, Last EMD `0.7139`, `4 h 48 min`.
- **Robot Defaults (`docs/TRAIN_INFERENCE.md`)**:
  - `G1` (`configs/robots/g1_29dof.yaml`): `29` controlled joints, `FP32 + TF32`, `192M` global steps, save every `3.2M`, `newest-first` history.
  - `RP1` (`configs/robots/rp1_3.yaml`): `24` controlled joints, `BF16` mixed precision (`FP32` params/losses), `384M` global steps, save every `16.384M`, `oldest-first` history. Uses RoboParty DC motor envelope; deployment uses `Roboparty/roboparty_deploy` (because `UFO/deploy` branch rejects `oldest-first` history and targets G1 only).
  - `RPO` (`configs/robots/rpo.yaml`): `23` controlled joints, `BF16` mixed precision, `768M` global steps, `FB` only (**`TeCH` not validated on RPO**).
  - Shared defaults: `1024` envs/GPU, replay buffer `5,120,000`/GPU, `--update-z-every-step 100` (FB) / `10` (TeCH), `16` updates/trigger (FB) / `128` (TeCH), `1024`-wide shared-critic trunk (FB) vs. `2048`-wide separate auxiliary critic (TeCH).
- **Datasets (`xuewang/UFO-MotionData`, `50 Hz`)**: `G1` `40` LaFAN motions (`862` 10s-clipped clips); `RP1` `55` motions (`1,166` clips); `RPO` `56` motions (`1,168` clips). Data cannot be shared across robots.
- **Inference & Deploy Contract (`deploy` branch, G1)**:
  - Modes: `tracking` (FB & TeCH), `goal` (FB & TeCH), `reward` (FB only via rank-0 replay; non-G1 restricted to `move-ego-*` / `rotate-z-*`), `teleop` (PICO -> `GMR` retargeting 50 Hz -> ZMQ `28701/28702/28703/28711` -> `backward_encoder.onnx` -> `FBcprAuxModel.onnx` on CPU ORT -> Unitree SDK2 / CycloneDDS). Safety confirmation gate: `UFO_REAL_ROBOT_OK=1`.
  - **Released G1 policy (`xuewang/ufo-g1-policy`)**: ~`192M`-step G1 FB checkpoint + ONNX (`FBcprAuxModel.onnx`, `.meta.json`, `.deploy.yaml`, `backward_encoder.onnx`) + precomputed tracking/goal/reward `z` (`dance1_subject2`, goal reaching, `0.7 m/s` forward walking). Excludes optimizer state and replay buffer.
  - **Explicit Hardware Caveats**: `README.md` states **"The RP1 TeCH policy has not been tested on the physical robot."** `roboparty.com` Section 5.9 notes ordinary Sim2Real and onboard PICO teleop run on real G1, while systematic fault injection, long-duration free walking, and impact-limit tests remain uncompleted.
- **Docs Portal Drift (`roboparty.com?doc=ufo`)**: Still documents legacy `humanoidverse/` entrypoints and `MJLab 1.4.0 / MuJoCo 3.8`, lagging behind the `2026-10-15` `ufo/` refactor on `main`.

## 3. `UFO.pdf` Technical Report Quantitative Record (`2026-07-14`)

- **POMDP Formulation (`29`-DoF G1)**: Action $a \in \mathbb{R}^{29}$ (PD targets); privileged state $s \in \mathbb{R}^{463}$; observable proprioception $o_t = \{q_t - \bar{q}, \dot{q}_t, \omega_t^{\text{root}}/4, g_t\} \in \mathbb{R}^{64}$; history $o_{t,H} \in \mathbb{R}^{93\cdot H + 64}$.
- **Table 1 — Training Efficiency (G1, LaFAN-40)**:
  - `BFM-Zero` (`1x H200`, `1024` envs): `45 h`, `763.6 FPS`
  - `UFO-FB` (`1x H200`, `1024` envs): `21 h`, `993.4 FPS` (`~1.3x` BFM-Zero)
  - `UFO-FB` (`8x H200`, `8x 1024` envs): `6 h`, `4,824.7 FPS`
  - `UFO-FB` (`8x RTX 4090`, `8x 512` envs): `14 h`, `1,284.0 FPS`
- **Table 2 — Policy Performance (G1, LAFAN-40 / 21 stable poses $H=500$ / 24 reward functions)**:
  - `BFM-Zero` (`H200`, `1024`): `EMD 0.731` | `E_track_mae 0.1510` | `E_goal_mae 0.139` | `Return 207.3`
  - `UFO-FB` (`H200`, `1024`): `EMD 0.668` | `E_track_mae 0.1266` | `E_goal_mae 0.130` | `Return 243.0`
  - `UFO-FB` (`8x H200`, `8x 1024`): `EMD 0.639` | `E_track_mae 0.1178` | `E_goal_mae 0.115` | `Return 240.8`
  - `UFO-FB` (`8x RTX 4090`, `8x 512`): `EMD 0.693` | `E_track_mae 0.1254` | `E_goal_mae 0.124` | `Return 232.2`
- **Table 3 — `UFO-FB` & `UFO-TeCH` vs. Baselines (Full Trajectories without Early Termination, `200 Hz` sim / `50 Hz` control)**:
  - `SONIC` (full): LAFAN1 `0.2916 ± 0.1887` | 100-Style (`3-4k` clips, `18-19 h`) `0.1522 ± 0.1049`
  - `SONIC (TER.)` (pre-termination only): LAFAN1 `0.1081 ± 0.0213` | 100-Style `0.1355 ± 0.0351`
  - `BFM-Zero` (full): LAFAN1 `0.1510 ± 0.0255` | 100-Style `0.1674 ± 0.0459`
  - `UFO-FB` (full): LAFAN1 `0.1178 ± 0.0575` | 100-Style `0.1278 ± 0.0403`
  - `UFO-TeCH` (full): LAFAN1 `0.1272 ± 0.0582` | 100-Style `0.1385 ± 0.0392`
- **Multi-Robot & Skill Injection**: Evaluated in simulation on `Unitree G1`, `Unitree H1`, `Booster K1`, `RoboParty RP1`, `RoboParty RPO`, and `AgiBot X2`. Fixed-ratio `0.95 / 0.05` LaFAN + cartwheel mixing prevents non-finite divergence seen at `14-28M` steps under naive prioritized merging and stays stable to `384M` steps.
- **Hardware Teleop Limitations (Section 7.2)**: Demonstrates physical G1 teleop (running, squat, kneel, roll, rapid stand-up, box hugging/receiving/kicking, recovery under pushes/pulls/kicks), while explicitly noting backward/sideways walking instability, global drift, and latency from the large backward mapping network.

## 4. `TECH.pdf` Standalone Paper Record (`roboparty.com/articles/tech`)

- **Method**: Adapts contrastive `TLDR` (`Bae et al., 2024`) to avoid FB's linear MDP assumption: constructs pseudo-goals via temporal rolling $g_t = \text{roll}(s_{t+1})$, optimizes shared encoder $\phi_\psi$ with $L_{TE}(\psi, \lambda) = -J_{dist}(\phi_x, \phi_g) + \lambda C_{step}(\phi_x, \phi_y)$, rewards progress via $r_{tldr}(s_t, s_{t+1}, z) = \|z - \bar{z}(s_t)\|_2 - \|z - \bar{z}(s_{t+1})\|_2$, and updates three critics (`Q_REP`, style `Q_D`, auxiliary `Q_R`) with reachability-weighted mixed goal sampling (`random`, `online reachable`, `expert`).
- **Simulation Setup & Table I (`IsaacLab`, `200 Hz` sim / `50 Hz` control, single GPU, LAFAN1 `40` clips)**:
  - `TeCH` (full): LAFAN1 `0.1318 ± 0.0329` | 100-Style `0.1474 ± 0.0405` (vs. `BFM-Zero` `0.1510 / 0.1674`, `SONIC` `0.2916 / 0.1522`, `SONIC (TER.)` `0.1081 / 0.1355`).
- **Ablations**: Latent dim sweep $D \in \{32, \dots, 1024\}$ saturates at $D = 256$; encoder LR sweep selects `lr = 8e-7`; latent refresh sweep selects `update-z-every = 10` (`EMD ~ 0.70` at `110M` steps vs `0.78` at `50` and `0.81` at `100`).
- **Real-Robot Behavioral Note**: Qualitative G1 tests show autonomous stand-up from falls, while noting TeCH acts more directly/aggressively (sometimes less smooth) than `BFM-Zero` because temporal-distance optimization prioritizes minimal transition steps over mocap-style smoothness.
