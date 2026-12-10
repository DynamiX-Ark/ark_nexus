# Raw Clipping: Party OS hhtools, GMR & GVHMR (2026-12-10)

Immutable raw clipping compiled strictly from official READMEs, documentation portals, project pages, and arXiv papers (no implementation source code inspected).

## 1. Sources Inspected

- `https://github.com/Roboparty/human-humanoid-tools` (`README.md`, `docs/datasets.md`, `docs/cli.md`, `docs/agent.md`, `docs/gvhmr.md`, `framework.md`, `NOTICE`) — `fork=false`, `306` stars, `Apache-2.0`, default branch `main`, pushed `2026-12-10`.
- `https://roboparty.github.io/human-humanoid-tools/` — HTTP `200` (static project page; highlight videos currently display `Video coming soon` placeholders).
- `https://roboparty.com/documents/party-os?doc=hhtools&lang=en` — HTTP `200` (`353,573` bytes; full English documentation covering Overview, Human to Robot, Robot to Robot, Video to Motion, Batch, and Analysis).
- `https://lab.roboparty.com/en/projects/hhtools` — HTTP `200` (`44,038` bytes; listed under `Infra`).
- `https://github.com/Roboparty/GMR` (`README.md`) — `fork=false` in GitHub API metadata (`32` stars, `MIT`, pushed `2026-05-28`), forked/modified from `YanjieZe/GMR` (`2,867` stars, `MIT`) with `GMR_autoik` (`HUST-3W/GMR_autoik`) and dataset slicing.
- `https://github.com/zju3dv/GVHMR` (`README.md`, `LICENSE`) — external upstream repository (`2,378` stars, ZJU CAD&CG non-commercial research license).
- `https://arxiv.org/abs/2409.06662` & `https://arxiv.org/html/2409.06662v1` — SIGGRAPH Asia 2024 paper *World-Grounded Human Motion Recovery via Gravity-View Coordinates*.
- `https://zju3dv.github.io/gvhmr` — HTTP `200` (GVHMR project page).

## 2. Inaccessible / Missing Targets

- `https://lab.roboparty.com/en/projects/gmr` -> HTTP `404`.
- `https://lab.roboparty.com/en/projects/gvhmr` -> HTTP `404`.
- `https://roboparty.com/documents/party-os?doc=gmr&lang=en` -> HTTP `200` silent fallback returning `Introduction | RoboParty Docs` (`79,308` bytes).
- Highlight video assets on `https://roboparty.github.io/human-humanoid-tools/` (`assets/videos/highlight-01..08*.mp4`) -> placeholder cards marked `Video coming soon`.

## 3. Extracted Facts: `hhtools` (`Roboparty/human-humanoid-tools`)

- **Role & Capabilities**: Open-source motion data toolchain (`~30 s` retargeting per clip) across four modes sharing one core: **WebUI** (`http://127.0.0.1:8009`, `three.js` + FastAPI), **Desktop GUI** (`0.1.6(beta)` installers: Win x64 `.exe`, Linux amd64 `.deb`, macOS arm64 `.dmg`; macOS runs on CPU without Video->Motion), **CLI** (`uv run hhtools ...`), and **Agent** (`uv run hhtools agent` JSON CLI / `hhtools-mcp` stdio MCP server covering H2R, scene-free R2R, and batches).
- **Workflows & Solvers**:
  1. **Motion -> Robot (H2R)**: Supports `mimic` (motion only), `intermimic` (human-object interaction), and `meshmimic` (terrain heightfield).
     - `README.md`, `docs/cli.md`, `docs/agent.md`, and `NOTICE` identify **FRAX** (`StanfordASL/frax`, MIT, adapted with `Beat-in-our-hearts/EMR`, Apache-2.0) as the default solver (plus FRAX scene solver for terrain/objects), with **Newton IK** (adapted from `NVIDIA/SOMA-Retargeter`, Apache-2.0; `newton` + `warp-lang`, CUDA Graph `wp.ScopedCapture`) as fallback/alternative for flat `mimic`, and **MPC/SQP Interaction-Mesh** (Delaunay tetrahedral mesh + Laplacian coordinates + MuJoCo FK/Jacobian + OSQP/L-BFGS-B, adapted from `amazon-far/holosoma`, Apache-2.0) as alternative for `intermimic`/`meshmimic`.
     - By contrast, `framework.md` and `roboparty.com/documents/party-os?doc=hhtools&lang=en` document only the two earlier backends (**Newton IK** and **MPC/SQP Interaction-Mesh**) without mentioning FRAX.
  2. **Robot -> Robot (R2R)**: Runs source URDF FK via `ik_map`, calibrates source-target pair, and solves target trajectory. Supports CSV, PKL, and IsaacLab-convention NPZ (`joint_names`, `joint_pos`, `base_pos_w`, `base_quat_w` in **wxyz**, fallback `50 Hz` when FPS metadata absent; `MotionDecode` requires `--source-fps 120`).
  3. **Video -> Motion (V2M)**: Invokes official `zju3dv/GVHMR` weights in an isolated subprocess (Linux native or Windows Docker; unavailable on macOS) at `30 FPS`, importing `hmr4d_results.pt`.
  4. **Dataset Analysis (WebUI only)**: Computes physical quality score `S_phy = 100 - sum(weight * severity)` (deduction weights: floating `45`, velocity violation `22`, ground penetration `15`, foot sliding `8`, self-collision `5`, jitter `5`; `>=90` `quality_ok`, `70-90` `quality_warn`, `<70` `quality_bad`), dynamic quantiles (`static`, `low_dynamic`, `mid_dynamic`, `high_dynamic`, `burst`), behavior tags, 15-feature UMAP/PCA embeddings, HDBSCAN/KMeans clustering, and subset recommendation (`score = alpha * distance + (1 - alpha) * complexity`, default `alpha = 0.99`, `10%` ratio).
- **Conventions & Built-in Robots**: Internal `Motion` uses meters, `up_axis="Z"`, `forward="+X"`, global quaternions **`xyzw`**; exported CSV columns are `time, root_xyz, root_qxyzw, dof_<joint_name>`. Built-in presets (`scripts/install_builtin_robots.py`): `roboto_01` (RP1, 28 DoF), `g1_29dof` (Unitree G1, 29 DoF), `roboto_origin` (RPO, 23 DoF), `agibot_x2_ultra` (31 DoF), `asimov_1` (23 DoF), `fourier_gr2` (29 DoF), `berkeley_humanoid_lite` (22 DoF). Note `roboparty.com?doc=hhtools` section 2.2 says "6 built-in robots" despite listing 7 in section 1.5.
- **Datasets (`docs/datasets.md`)**: `12` adapters (`AMASS`, `GVHMR`, `LAFAN1`, `100STYLE`, `Motion-X`, `PHUMA`, `SOMA`, `OMOMO`, `OmniContact-Dataset`, `holosoma`, `PARC MS`, `MotionDecode`). Ships 30 demo motions; does not redistribute datasets or MPI SMPL/SMPL-H/SMPL-X weights.

## 4. Extracted Facts: `GMR` (`Roboparty/GMR`)

- **Provenance**: Forked from `YanjieZe/GMR` (`arXiv:2510.02252`, `arXiv:2505.02833`, MIT) with `ik_config_manager` auto-generation (`HUST-3W/GMR_autoik`, MIT), `--save_slice` slicing, `--save_as_pkl` (AMP), and `--save_as_csv` (BeyondMimic). IK solver built on `mink` + `mujoco`.
- **Supported Robots**: `unitree_g1` (29 DoF), `unitree_g1_with_hands` (43 DoF), `Roboparty Origin` (23 DoF: 12 leg + 1 waist + 10 arm). Quaternions in `wxyz` order.
- **Inputs & Benchmark**: SMPL-X (AMASS, OMOMO), BVH (LAFAN1, Nokov), FBX (OptiTrack offline + real-time streaming), PICO (XRoboToolkit TWIST2 streaming), GVHMR `hmr4d_results.pt`. Speed: `60~70 FPS` on AMD Ryzen Threadripper 7960X (24-core); `35~45 FPS` on Intel Core i9-13900K (24-core).

## 5. Extracted Facts: `GVHMR` (`zju3dv/GVHMR`, `arXiv:2409.06662`)

- **Method**: World-grounded monocular HMR predicting SMPL-X (`theta` in `R^{21x3}`, `beta` in `R^10`) in a per-frame **Gravity-View (GV)** coordinate system (`y = g`, `x = y x view`, `z = x x y`) to remove yaw ambiguity and autoregressive drift. Uses a 12-layer Relative Transformer (`8` heads, `512` dim, RoPE, attention mask `L=120`) fusing YOLOv8 bbox, ViTPose 2D keypoints, HMR2.0 ViT features, and relative camera rotation (DPVO / SimpleVO / GT gyro), plus multitask MLPs and stationary joint probabilities (hands, toes, heels) with CCD-IK foot-sliding post-processing.
- **Training & Speed**: Trained from scratch on AMASS, BEDLAM, H36M, 3DPW (`500` epochs, batch `256`, `13 h` on 2x RTX 4090). Runtime on 1430 frames (~45 s) on RTX 4090: `46.0 s` preprocessing (`4.9` YOLOv8 + `20.0` ViTPose + `10.1` ViT + `11.0` DPVO) + `0.28 s` core network (vs `2.0 s` WHAM network, `>6 h` SLAHMR).
- **World-Grounded Benchmarks (Table 1)**: RICH (24 joints): `WA-MPJPE_100 = 78.8`, `W-MPJPE_100 = 126.3`, `RTE = 2.4%`, `Jitter = 12.8`, `Foot-Sliding = 3.0` (vs WHAM+DPVO `109.9 / 184.6 / 4.1 / 19.7 / 3.3`). EMDB-2 (24 joints, w/ DPVO): `WA-MPJPE_100 = 111.0`, `W-MPJPE_100 = 276.5`, `RTE = 2.0%`, `Jitter = 16.7`, `Foot-Sliding = 3.5` (w/ GT gyro: `109.1 / 274.9 / 1.9% / 16.5 / 3.5`).
- **Camera-Space Benchmarks (Table 2)**: 3DPW (14): `PA-MPJPE = 36.2`, `MPJPE = 55.6`, `PVE = 67.2`, `Accel = 5.0`. RICH (24): `39.5 / 66.0 / 74.4 / 4.1`. EMDB-1 (24): `42.7 / 72.6 / 84.2 / 3.6`.
