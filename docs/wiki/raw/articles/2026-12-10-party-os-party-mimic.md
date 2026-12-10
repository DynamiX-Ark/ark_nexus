# PartyMimic — Raw Documentation & Project Page Snapshot (2026-12-10)

Immutable raw snapshot compiled strictly from documentation, project pages, and official comparison/notice markdown (`literature-claim`; no implementation source code inspected).

## 1. Inspected Sources & Access Status

| Surface | URL | Status | Notes |
| --- | --- | --- | --- |
| GitHub README | `https://raw.githubusercontent.com/Roboparty/PartyMimic/main/README.md` | `200` | First-party `Roboparty/PartyMimic` (`fork=False`, MIT license). |
| Third-party notices | `https://raw.githubusercontent.com/Roboparty/PartyMimic/main/THIRD_PARTY_NOTICES.md` | `200` | Upstream derivations (`BlinkMimic`, `supermimic_vibed`, `InstantTrack`) and dataset terms. |
| Party OS comparison | `https://raw.githubusercontent.com/Roboparty/Party_OS/main/docs/mimiclite-vs-partymimic.md` | `200` | Official side-by-side framing of MimicLite vs. PartyMimic. |
| Project page | `https://roboparty.github.io/PartyMimic/` | `200` | Full benchmarks, SuperMimic ablations, 320k long-run guards, sim2real latency, RP1+DH116S. |
| RoboParty Lab page | `https://lab.roboparty.com/en/projects/partymimic` | `200` | Listed under `System0` (`2026-11-07`). |
| Party OS Docs Portal | `https://roboparty.com/documents/party-os?doc=partymimic&lang=en` | `200` *(fallback)* | Dedicated `?doc=partymimic` doc is missing; portal silently returns `Party OS Introduction`. |
| GitHub REST API | `https://api.github.com/repos/Roboparty/PartyMimic` | `403` | Unauthenticated API rate limit. |

## 2. README & Notices Summary (`Roboparty/PartyMimic`)

- **Core claim**: "General humanoid motion tracking in minutes on one GPU. One whole-body tracking policy for a 41 h motion library, trained in about 30 min on a single RTX 4090, that tracks motions it has never seen, on Unitree G1 and RoboParty RP1."
- **Environment & installation**: Linux `x86_64`, NVIDIA GPU with CUDA 12.8 driver, `uv`, `mjlab`, `MuJoCo Warp`, `torch 2.9.0` (CUDA 12.8).
- **Data preparation**:
  - `tools/download_data.sh`: downloads G1 and RP1 models and 40 LAFAN1 G1 clips.
  - `tools/data/build_library.sh g1` builds `10,745` G1 clips (`data/motions/g1_mix`); `HHT=<human-humanoid-tools checkout> tools/data/build_library.sh rp1` builds the same clips on RP1 (`data/motions/rp1_mix`). `BONES-SEED` is gated (`hf auth login`).
- **Key CLI flags**:
  - `--robot g1mj | rp1 | rp1h`, `--ref_enc xattn` (cross-attention reference encoder; `--pi_batch 1024` for 24 GB VRAM), `--interface sparse5` (pelvis, torso, wrist, ankle poses), `--terrain` (per-clip inferred static boxes, seats, stairs, walls), `--pipeline` (two-GPU overlapped execution), `--init <run>/last.pt` (fine-tuning), `tools/export_deploy_onnx.py` (exports `.onnx` + `.yaml`), `SIM2REAL=<sim2real checkout, tools/sim2real.patch applied> bash scripts/eval.sh`.
- **RP1 + DH116S (`--robot rp1h`) contract**:
  - Trained with rigid DH116S hands, `--interface sparse5 --kp_skip --kp_aux 1 --terrain --std_scale 1.0 --act_lag 0,2 --dr_kp 0.8,1.2 --dr_kd 0.8,1.2`.
  - Three-stage training on 1x RTX 4090 (`4096` envs): `200k` it from scratch (`10.8 h`), three `30k`-it `--grip` fine-tunes (`3 x 3.3 h`, or `90k` total), and `15k`-it foot torsional friction stage (`1.6 h`, bringing stance-foot yaw rate at gait start from `1.07` to `0.26 rad/s` at torsion `0.01`).
  - Shipped artifacts: `checkpoints/g1_mlp.pt`, `checkpoints/rp1_mlp.pt`, `checkpoints/rp1_dh116s.{onnx,yaml,pt}`, `assets/rp1_dh116s/` (URDF + training MJCF).
  - ONNX contract (`rp1_dh116s.onnx`, 50 Hz, history $H = 10$): inputs `proprio` `[H*90]` (joint pos - default, joint vel, root ang vel, projected gravity, prev action), `root_quat_hist` `[H*8]` (robot and reference root quaternions), `ref_kp` `[11*6*7]` (world pos + `wxyz` quat of pelvis, torso, wrists, ankles at current + 10 future frames), `hold` `[H]`; outputs `action` `[28]` (28 body joints) and `load_est` `[3]` (`friction / 50 N`, `squeeze / 50 N`, `slip speed m/s`). Fingers are not driven by the policy.
- **License & provenance (`THIRD_PARTY_NOTICES.md`)**:
  - Code: **MIT License**, derived from `fuyichen0725/blinkmimic` (MIT), with portions from `zita-ch/supermimic_vibed` (MIT) and `Huy-Quang-Dao/instantTrack` (MIT).
  - Shipped motion clips: `56` kneeling and crawling clips in `assets/motions/kneel_crawl` (G1 + RP1 retargets) under MIT License.
  - External motion datasets follow their own terms: `LAFAN1` (`lvhaidong/LAFAN1_Retargeting_Dataset`, CC BY-NC-ND 4.0), `BONES-SEED` (gated, BONES-SEED license), `KungfuAthlete` (Apache-2.0), `XtremeMotion` (`Perkins729/OmniXtreme`, Apache-2.0), `MotionDecode` (`CMRobot/MotionDecode`, non-commercial test only), `100STYLE` (CC BY 4.0, used in `rp1_dh116s` only). Checkpoints and videos derived from datasets follow dataset licenses, not MIT.

## 3. Project Page & Lab Page Quantitative Record (`roboparty.github.io/PartyMimic/`, `lab.roboparty.com`)

### Held-Out Benchmark (5 Sets, MuJoCo `sim2real` Leaderboard Evaluator, 2-Seed Means at 12k Iterations)

- **Training mix**: `10,745` clips (`41 h`, `918` distinct motion types across `2,000` 1-s kinematic clusters): `LAFAN1`, `10k` diversity-selected `BONES-SEED` (`36.9 h`, covering all `3,742` content labels and `146` motion types), `56` RoboParty kneeling/crawling clips, `635` `KungFuAthlete` clips, `14` `XtremeMotion` clips.
- **Held-out test sets**: `MotionDecode` `Loco` (`80`), `Mani` (`48`), `Dance` (`40`), `Ground` (`60`), plus `KungFuAthlete` `Extreme` (`308`, held out by source video; `92%` of `Dance` and `85%` of `Extreme` 1-s windows have no close training match).
- **Unitree G1 (body position error mm ↓ / completion % ↑)**:
  - `SONIC` (NVIDIA GEAR official, `21,000 GPU-h`): Mean `55.1` | Loco `28.7` (`100%`) | Mani `45.5` (`100%`) | Dance `48.6` (`99%`) | Ground `65.7` (`86%`) | Extreme `87.0` (`75%`)
  - `Mimic Lite v1.1` (official, `50 GPU-h`): Mean `57.1` | Loco `25.0` (`99%`) | Mani `28.3` (`94%`) | Dance `43.3` (`55%`) | Ground `93.6` (`66%`) | Extreme `95.4` (`47%`)
  - `SuperMimic` (official code on rebuilt `mjlab`, `99 min`): Mean `57.5` | Loco `33.3` (`100%`) | Mani `37.2` (`99%`) | Dance `56.0` (`96%`) | Ground `75.1` (`82%`) | Extreme `85.9` (`71%`)
  - `NablaMimic` (official config, `120 min`): Mean `52.6` | Loco `32.4` (`99%`) | Mani `30.2` (`100%`) | Dance `47.7` (`92%`) | Ground `73.4` (`82%`) | Extreme `79.5` (`68%`)
  - `BlinkMimic` (main preset, `59 min`): Mean `53.5` | Loco `32.4` (`100%`) | Mani `30.6` (`100%`) | Dance `54.6` (`96%`) | Ground `66.4` (`92%`) | Extreme `83.3` (`75%`)
  - `XMimic` (JAX, `50 min`): Mean `53.1` | Loco `33.8` (`99%`) | Mani `30.8` (`100%`) | Dance `54.5` (`98%`) | Ground `63.8` (`89%`) | Extreme `82.8` (`74%`)
  - `PartyMimic, MLP` (`28 min`): Mean `38.4` | Loco `26.0` (`100%`) | Mani `21.4` (`100%`) | Dance `36.2` (`95%`) | Ground `51.5` (`94%`) | Extreme `57.1` (`70%`)
  - `PartyMimic, attention` (`43 min`): Mean `37.4` | Loco `25.1` (`100%`) | Mani `21.7` (`99%`) | Dance `34.7` (`96%`) | Ground `51.0` (`95%`) | Extreme `54.4` (`74%`, strict `74.4%`)
- **RoboParty RP1 (body position error mm ↓ / completion % ↑)**:
  - `SuperMimic` (`99 min`): Mean `59.4` | Loco `35.1` (`100%`) | Mani `34.4` (`100%`) | Dance `53.2` (`99%`) | Ground `93.1` (`83%`) | Extreme `81.1` (`69%`)
  - `BlinkMimic` (`68 min`): Mean `53.6` | Loco `32.1` (`100%`) | Mani `28.0` (`100%`) | Dance `49.8` (`97%`) | Ground `80.9` (`91%`) | Extreme `77.4` (`75%`)
  - `XMimic` (`59 min`): Mean `53.6` | Loco `31.2` (`100%`) | Mani `28.1` (`100%`) | Dance `49.3` (`97%`) | Ground `81.3` (`90%`) | Extreme `78.1` (`76%`)
  - `PartyMimic, MLP` (`29 min`): Mean `39.3` | Loco `22.6` (`100%`) | Mani `16.3` (`100%`) | Dance `33.1` (`97%`) | Ground `71.5` (`90%`) | Extreme `52.8` (`68%`)
  - `PartyMimic, attention` (`43 min`): Mean `38.7` | Loco `22.4` (`100%`) | Mani `16.5` (`100%`) | Dance `31.8` (`97%`) | Ground `71.7` (`92%`) | Extreme `51.3` (`73%`, strict `73.2%`)
  - `PartyMimic, sparse keypoints, MLP` (`31 min`): Mean `42.3` | Loco `23.8` (`100%`) | Mani `19.2` (`100%`) | Dance `36.5` (`99%`) | Ground `76.5` (`88%`) | Extreme `55.4` (`69%`)
  - `PartyMimic, sparse keypoints, attention` (`47 min`): Mean `41.3` | Loco `23.3` (`100%`) | Mani `18.5` (`100%`) | Dance `35.5` (`99%`) | Ground `74.0` (`91%`) | Extreme `55.1` (`73%`)

### Additional Quantitative Results & Recipe Highlights

- **LAFAN-40 speed benchmark (XMimic protocol, 3 seeds, 3,500 it)**: 1 GPU `8.2 it/s`, first return `>= 0.82` in `2.45 min`, final return `0.883`; 2 GPUs (`--pipeline`) `12.7 it/s`, first return `>= 0.82` in `1.66 min`, final return `0.883` (1.6x 1-GPU throughput using bf16 weight transfer over pinned host memory).
- **Full `BONES-SEED` with `--terrain` (1x RTX 4090)**:
  - Unitree G1 (`129,205` clips, `4,902` terrain): flat ground `30k` it (`2.0 h`) `96.96%` overall / `26.4%` terrain; `--terrain` `3k` it (`13 min`) `99.05%` / `89.1%` terrain; `30k` it (`1.3 h`) `99.65%` / `94.8%`; `170k` it (`6.8 h`) `99.80%` / `97.2%` terrain (stairs `71%`, ladders `25%`).
  - RP1 (`127,702` clips, `4,934` terrain): `--terrain` `3k` it (`20 min`) `99.01%` / `83.8%`; `100k` it (`4.3 h`) `99.57%` / `93.5%`.
- **Long-run stability guards (`320k` it)**: `--v_clip 10 --v_clip_raw --wm_guard 5 --v_guard 5 --action_noise 0` eliminates abrupt critic divergence and collection-noise covariate shift across 4/4 seeds (`lib500` `17.9-18.6 mm`).
- **Deployment latency (`--act_lag 1,4`, 5-20 ms)**: Under 10-20 ms action lag and 5-10 ms state delay on RP1 MotionDecode manipulation, defaults cut ankle chatter from `1.40 deg` to `0.39 deg`, joint-target jerk from `109` to `27 rad/s^2`, and foot slip from `3.75` to `1.03 cm/s`.
- **Hidden wrist payload (0-2 kg)**: `--wrist_kernel 0.5 --obs_err kp --wrist_payload 2` reduces 2 kg wrist error from ~`56` to `19 mm` (G1) and ~`57` to `16 mm` (RP1).
- **RP1 + DH116S articulated sim2sim lifting (`24` runs/cell across 6 poses x 2 heights x {1.5, 3 kg})**: Crate `92%` flat (`78%` overall), wider-top crate `96%` flat (`67%` overall), chair `62%` flat (`42%`), drum `71%` flat (`41%`), ball `25%` flat (`22%`), rock `12%` flat (`9%`), ellipsoid `12%` flat (`10%`); overall `53%` flat / `38%` all terrains.
- **System 1 / VLM integration**: Runs as low-level controller under `INTACT` (`RP-SceneReal2Sim` + generated clips, `<10` clips/task, ~`20 min` INTACT training) and under local VLM planners (`Qwen3.6-27B` / `Qwen3.6-35B-A3B`) emitting 50 Hz `sparse5` ZMQ keypoints (`14/20` closed-loop box carry episodes; `17/20` with single-shot target localization).
- **Hardware demo claims**: Project/lab pages show physical robot video demos on Unitree G1 (sit/stand, fine manipulation) and RoboParty RP1 (backflip, teleoperation); no quantitative hardware error tables are reported.
