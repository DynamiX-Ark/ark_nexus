# MimicLite — Raw Documentation, Technical Report & Ecosystem Snapshot (2026-12-10)

Immutable raw snapshot compiled strictly from documentation, project pages, and `mimic-lite.pdf` (`literature-claim`; no implementation source code inspected).

## 1. Inspected Sources & Access Status

| Surface | URL | Status | Notes |
| --- | --- | --- | --- |
| `Roboparty/MimicLite` README & `.gitmodules` & `LICENSE` | `https://github.com/Roboparty/MimicLite` (`main`) | `200` | Meta-repo (`fork=False`, `GPL-3.0-or-later`) with SSH submodules for `active-adaptation`, `mimic-lite`, `sim2real`. |
| `mimic-lite.pdf` Technical Report | `https://github.com/Roboparty/MimicLite/raw/main/mimic-lite.pdf` | `200` | `19` pages (`23.99 MB`), dated `July 16, 2026`. |
| `EGalahad/mimic-lite` README & checkpoints doc | `https://github.com/EGalahad/mimic-lite` (`README.md`, `docs/checkpoints.md`) | `200` | Actual training/export repo; notes independent clone into `active-adaptation/projects/mimic-lite`. |
| `Agent-3154/active-adaptation` README | `https://github.com/Agent-3154/active-adaptation` (`main`) | `200` | Shared RL environment & launcher infrastructure (`mjlab` / `IsaacLab`). |
| `EGalahad/any4hdmi` README & docs | `https://github.com/EGalahad/any4hdmi` (`README.md`, `docs/dataset_format.md`, `docs/pipeline.md`) | `200` | Compact `qpos` motion format + `hf://` loading + persistent FK cache. |
| `EGalahad/sim2real` README, docs & leaderboard | `https://github.com/EGalahad/sim2real`, `https://egalahad.github.io/sim2real/leaderboard/` | `200` | Modular ONNX/MuJoCo/G1 deployment stack + `MotionDecode` cross-codebase benchmark (`2026-09-15`). |
| Party OS Comparison & Docs Portal (`en` / `zh`) | `Party_OS/docs/mimiclite-vs-partymimic.md`, `roboparty.com/documents/party-os?doc=mimiclite&lang={en,zh}` | `200` | Full user guide + `MimicLite` (deployment baseline) vs. `PartyMimic` (fast-iteration engine) framing. |
| RoboParty Lab Page | `https://lab.roboparty.com/en/projects/mimiclite` | `200` | Listed under `System0` (`2026-07-16`). |
| GitHub REST APIs & Drive bundles | `api.github.com/repos/{Roboparty/MimicLite,EGalahad/mimic-lite}`, Google Drive links | `403` / External | API rate-limited (`403`); Drive checkpoint/artifact folders not downloaded locally. |

## 2. Meta-Repo + External Ecosystem Structure

`Roboparty/MimicLite` is a landing meta-repository (`GPL-3.0-or-later`) pinning three SSH submodules (`git@github.com:...` in `.gitmodules`):
1. **`EGalahad/mimic-lite`**: Tracking tasks, rewards, PPO / PPO-ROA / SAC algorithms, playback, and ONNX+YAML export (`projects/mimic-lite` inside `active-adaptation`; note `EGalahad/mimic-lite` README states `Active Adaptation` no longer embeds `mimic-lite` as a submodule, so users clone both independently).
2. **`Agent-3154/active-adaptation`**: Simulation backends (`mjlab` default, pinning `mujoco<3.8` for `mujoco_warp`; optional `IsaacLab`), distributed DDP launching (`launch_ddp.sh`), and project discovery (`aa-discover-projects`, `aa-project enable mimic_lite`).
3. **`EGalahad/any4hdmi`**: Motion conversion (`lafan`, `sonic` [BONES-SEED], `axellwppr` [100STYLE]), visualization, `hf://` dataset loading (`elijahgalahad/any4hdmi` HF collection; excludes gated `bones-studio/seed`), storing `manifest.json` (`wxyz` root quat, `hf://` MJCF ref) + `motions/**/*.npz` (`qpos[T, nq]` float32) with one-time persistent FK caching.
4. **`EGalahad/sim2real`** (succeeded in C++ by `EGalahad/boltrt`): Modular observation/YAML ONNX deployment (`--extra inference-cpu | inference-gpu`, `--robot-io inline | zmq`, `CycloneDDS 0.10.x`), MuJoCo (`base_sim.py` + `mjviser` + Elastic Band), PICO teleop (`venv/pico`, `XRoboToolkit`), and cross-codebase `MotionDecode` evaluation (`HEFT`, `HoloMotion v1.4.0`, `SONIC`, `GRIT v0.0.1`, `ScaleBFM`, `BFM-Zero`, `TeleopIT`, `Humanoid-GPT`, `TWIST2`). Includes Codex skills `.agents/skills/adapt-policy-to-sim2real` (~10 min adaptation claimed on `lab.roboparty.com`) and `.agents/skills/configure-g1-sim2real`.

## 3. `mimic-lite.pdf` Technical Report Quantitative & Method Record (`2026-07-16`)

- **Method & Observation/Action Interface (`50 Hz` reference contract, `0.08 s` lookahead)**:
  - Actor observes `policy` (root angular velocity, projected gravity, joint pos, joint vel, recent actions) + `command` (`4` future frames = `0.08 s` at `50 Hz`, vs. `0.12 s` BFM-Zero, `0.90 s` SONIC, `0.18 s` SONIC low-latency, `0.20 s` HoloMotion).
  - Critic additionally observes `priv` (applied torques, body height, direct tracking errors); in **PPO-ROA** (`Train -> Adapt -> Finetune`), the teacher receives `priv` + `+task/patches=teacher_future_t16` (`16` future frames = `0.32 s`), adapted to a deployable student (`0.08 s` lookahead), then fine-tuned directly with PPO.
  - Action targets are scaled by joint-specific action ranges, passed through randomized delays, and interpolated before low-level PD torque conversion.
  - **Root-drift truncation (`0.4 m`)**: Truncates rollouts exceeding `0.4 m` horizontal root displacement *while retaining value-function bootstrapping*, rather than hard failure termination (which hurts LAFAN progress and local error) or unconstrained drift.
- **Training Efficiency & Ablations (`mimic-lite.pdf` Tables 1-2, Figures 6-15)**:
  - `MimicLite-Small` (`[128,128,128]`, `4 x 8192` envs, `4000` it, RTX 4090): `3 h 00 min` (`11.88 GPU-h`).
  - `MimicLite-Base` (`[256,256,256]`, `8 x 8192` envs, `4000` it, RTX 4090): `2 h 57 min` (`23.60 GPU-h`).
  - `MimicLite-Huge` (`[1024,1024,1024]`, `32 x 8192` envs, `4000` it, RTX 4090): `3 h 30 min` (`111.85 GPU-h` vs. `SONIC` `21,000 GPU-h`, ~`1/188`; `lab.roboparty.com` states `~1/500` of SONIC compute / `8 H200 GPUs ~2 hours`).
  - **Throughput (`8 GPUs x 4096 envs`, Huge-aligned)**: `mjlab` hits `82.3 kFPS/GPU` (`RTX 4090`, `3.2x` vs. `IsaacLab` `25.4`) and `91.8 kFPS/GPU` (`H200`, `3.4x` vs. `IsaacLab` `26.7`) via `mjlab` batching, `torch.compile` body-transform/quaternion fusion, and disjoint FP16 rank-sharded motion loading.
  - **Scale ablations**: Fixed `4096` total envs (`1x4096` .. `8x512`) preserves PPO dynamics; fixed `8` GPUs favors `8 x 8192`; width scaling improves final evaluation; added depth (`base-deep`, `large-deep`, 5 layers) increases action std exploration noise with no consistent benefit.
- **Motion Libraries (`mimic-lite.pdf` Figure 2)**: `LAFAN` (`2.45 h`), `100STYLE` (`18.6 h`), `SONIC` / `BONES-SEED` (`288.3 h`), `Real` PICO-captured (`946 s`).
- **Hardware Claims & Honest Limits**: Physical **Unitree G1** demonstrations (Figures 1 & 5) show PICO teleoperation (walking, turning, side-stepping, shuttle running, squatting, single/double-knee kneeling, hands-down recovery) and dynamic tracking (cartwheel, aerial backflip, tiger-jump-to-shoulder-roll, spinning kick). Section 6 explicitly cautions that hardware evidence is **primarily qualitative** and lacks standardized real-world trials, disturbance tests, and systematic failure analysis.

## 4. Released Checkpoints & `sim2real` `MotionDecode` Leaderboard (`2026-09-15`)

- **Released Checkpoints (`EGalahad/mimic-lite/README.md` & `docs/checkpoints.md`)**:
  - `MimicLite-PPO` (G1, `[1024]^3`, `16 x 16,384`, W&B `4234dd57`): `92.3 GPU-h` (`92.321` exact in provenance JSON).
  - `MimicLite-ROA` (G1, `[1024]^3`, `16 x 16,384`, W&B `9287d8e0`): `173.2 GPU-h` (`173.208` exact).
  - `MimicLite v1.1` (G1, `[512]^3` ROA student, `8 x 8,192`, `4000/1000/2000` Train/Adapt/Finetune + student-only ref noise): `50.106 GPU-h` (`35.33 + 2.87 + 11.90`).
  - Additional Drive bundles (`finetune.pt` without optimizer state, `policy.onnx`, `policy.yaml`, `training-config.yaml`): `H2` (`1024x3`), `A3` (`8 x 4,096`, `512x3`, `36,530` clips / `112.802 h`, `67/72` native motions without base failure, long-motion root drift, **ONNX/sim2real unverified**), `RP1 28-DoF` (`8 x 8,192`, `512x3`, `any4hdmi-rp1-lafan`), `RP1 24-DoF` (`8 x 8,192`, `512x3`, `any4hdmi-rp1-lafan-24dof`). (`atom` listed in `task/robot=` selector without checkpoint.)
- **`sim2real` Leaderboard (G1, CPU ONNX Runtime, `MotionDecode` `Locomotion-80` + `Manipulation-48` headline)**:
  - `#1 Mimic Lite v1.1` (`50.1 GPU-h`): Body Pos `26.68 mm` (`Loc 25.11`, `Man 28.25`), Body Ori `0.088 rad` (`0.081 / 0.095`), Global Root `0.303 m` (`Loc`), Wrist Pos `22.86 mm` (`22.15 / 23.57`), Tracking Return `1.852`, Progress `96.5%` (`Loc 99.3%`, `Man 93.6%`). (`sim2real/README.md` also lists secondary sets: `Ground-60` `65.542%` / `144.66 mm`, `Dance-40` `55.837%` / `43.13 mm`.)
  - `#2 MimicLite-ROA` (`173.2 GPU-h`): Body Pos `31.98 mm` (`Loc 29.22`, `Man 34.74`), Global Root `0.261 m`, Wrist Pos `33.21 mm`, Progress `96.6%`.
  - `#3 MimicLite-PPO` (`92.3 GPU-h`): Body Pos `32.92 mm` (`Loc 31.52`, `Man 34.32`), Global Root `0.255 m`, Wrist Pos `35.96 mm`, Progress `97.6%` (`Loc 100.0%`, `Man 95.2%`).
  - Cross-source note: `Party_OS/docs/mimiclite-vs-partymimic.md` cites `26.7 mm` (`Loc/Man`) for `MimicLite` vs. `23.6 mm` for `PartyMimic`, while `PartyMimic` evaluates `Mimic Lite v1.1` across 5 sets including `Ground` (`93.6 mm`) and `Extreme` (`95.4 mm`) for a `57.1 mm` 5-set mean.
