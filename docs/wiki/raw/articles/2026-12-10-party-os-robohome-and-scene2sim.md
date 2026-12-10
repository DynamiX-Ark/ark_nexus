# Raw Clipping: Party OS RoboHome & Scene2Sim (2026-12-10)

Immutable raw clipping compiled strictly from official READMEs, documentation portals, project pages, and `arXiv:2611.37700` (no implementation source code inspected).

## 1. Sources Inspected

- `https://github.com/Roboparty/RoboHome` (`README.md`, `USAGE.md`, `paper_eval/README.md`, `LICENSE`) — first-party `fork=false`, `170` stars, `RoboHome Noncommercial License 1.0`, default branch `main`, pushed `2026-12-10`.
- `https://roboparty.github.io/RoboHome/` — HTTP `200` (`20,266` bytes; official project page).
- `https://lab.roboparty.com/en/projects/robohome` — HTTP `200` (`42,990` bytes; listed under `Infra`, dated `2026-11-27`).
- `https://arxiv.org/abs/2611.37700` & `https://arxiv.org/html/2611.37700v1` — *RoboHome: Whole-Home Simulation Scene and Data Generation for Embodied Long-Horizon Loco-Manipulation* (Haifeng Zhang et al., Qiaozhi Wang corr., Nov 27, 2026).
- `https://github.com/Roboparty/Scene2Sim` (`README.md`, `README_EN.md`, `KNOWN_LIMITATIONS.md`, `docs/example/RESULTS.md`, `public_contract/CAPABILITIES.md`, `LICENSE`) — first-party `fork=false`, `39` stars, default branch `main`, pushed `2026-12-07`. Note: `LICENSE` file is **MIT License** (`Copyright (c) 2026 Roboparty contributors`), while `README.md` and `README_EN.md` badges/text declare **Apache-2.0**.
- `https://huggingface.co/spaces/Wgeorge321/roboparty-real2sim-showcase` — HTTP `200` (`33,126` bytes).

## 2. Inaccessible / Missing Targets & Portal Gaps

- `https://roboparty.com/documents/party-os?doc=robohome&lang=en` -> HTTP `200` (`79,323` bytes) silent fallback serving `Introduction` (`roboparty.com` omits `RoboHome` and still displays legacy `generate`).
- `https://roboparty.com/documents/party-os?doc=scene2sim&lang=en` -> HTTP `200` (`79,326` bytes) silent fallback serving `Introduction`.
- `https://lab.roboparty.com/en/projects/scene2sim` -> HTTP `404`.
- RoboHome Hugging Face dataset & scene release -> marked `Hugging Face: Coming soon` ("after licensing review"); furniture asset pool (`RHG_LIBRARY_ROOT`, `RHG_PREPARED_ASSET_POOL`, `RHG_ROOTFS`, `RHG_RPLAN_SEEDS`) is not bundled in `Roboparty/RoboHome`.

## 3. Extracted Facts: `RoboHome` (`Roboparty/RoboHome`, `arXiv:2611.37700`)

- **Cross-Catalog Positioning**: Listed under `Infra` (`Data generation`, `NEW`) in `Party_OS` (replacing the legacy `generate` label) and `Infra` (`2026-11-27`) on `lab.roboparty.com`; absent from `roboparty.com/documents/party-os` (stale at `2026-10-20`).
- **Scene Generation Method**: Affordance-constrained whole-home layout on normalized real RPLAN floorplans (or floorplan image parsed locally by `Qwen3-VL`, with zero commercial LLM calls for scene generation) using original-scale assets (zero rescaling):
  1. **Semantic-Envelope Pre-Layout** (`5 cm` voxels): DFS with backtracking checks category size constraints (tolerance `epsilon`, min fill `eta`), functional relative offsets, spatial/reserved zones (door swings, windows, furniture fronts, task operating zones), and 2D dilated traversal connectivity `Omega_j^free(r)` from entrance to all rooms/doors (first at carrying radius `(r_c, w_main)`, fallback to walking radius `(r_b=0.175 m, w_min)`).
  2. **Real-Asset Joint Layout** (`0.4 m` grid + rule/wall/corner candidates, up to `80,000` nodes/room): Optimizes soft cost `l` (`L_pri` + `L_wall`, `L_side`, `L_gap`, `L_axis`, `L_face`, plus functional-margin deficiency `L_mar`), enforces hard geometric/mounting/opening/connectivity checks, and selects `argmin L_mar` among visited feasible room layouts.
  3. **Export & Interaction Info**: Post-save readback re-check (`2V/S <= 10 um`, `0-10 mm` wall gap, `r=0.175 m` traversal, physics joint readback) exported as loadable **Isaac Sim** USD + per-object JSON manifest + geometric interaction estimates `T = Phi(S, B)`.
- **Trajectory Generation Method (Not in Released Scene-Gen Code)**: Coding agent (`Claude Opus 5.5`) authors task goals `G`, video prompt, and Python programs over primitive library `L`. Video model (`Seedance 2.0`) renders full-task demonstration from first frame (`T_cam`), recovered via `GenHOI` (`arXiv:2606.12995`) + `GMR` (`arXiv:2510.02252`), segmented into locomotion (planar root path) and manipulation (relative hand path `Delta_t` translated to sim ground-truth `x*`). Executed in **MuJoCo** at **50 Hz** by frozen `PartyMimic` tracking policy (`a_t in R^40` for Unitree G1: root pos+rot, 29 joint angles, 2 hand openings) with save-state, error-compensated rollback (`x* - e`), and deterministic open-loop replay acceptance (rendered in Isaac Sim for visualization).
- **Dataset Construction Funnel (Unshipped / Coming Soon)**: `80,788` RPLAN floorplans -> `44,036` valid (`596/600` shell spot check); `120K+` multi-source assets (HSSD, Objaverse 1.0, ArtVIP, ReplicaCAD, YCB; `3,728` materials) -> `23,221` usable -> `19,795` runtime-qualified -> `20K+` scenes, `60K+` trajectories (`~750 h`) across `6` tasks & `3` embodiments (`Unitree G1`, `RoboParty RP1`, wheeled dual-arm `Gento Luna`).
- **Scene Quality Benchmark (20 RPLAN floorplans x 3 seeds = 60 attempts, 90 min budget)**:
  - Saved / SR: RoboHome **55/60 (91.7%)** vs Holodeck `38/60` (`63.3%`), EmbodiedGen V2 `29/60` (`48.3%`), SceneSmith `0/60`.
  - RoboHome objective scores (%): Functional completeness **91.6** (`C_req=91.7`, `C_func=91.6`), Layout plausibility **93.9** (`R_rel=93.9`), Usability **85.4** (`R_room=97.7`, `R_use=73.2`), Geometric validity **99.1** (`P_col=0.2`, `P_out=0.0`, `S_sup=97.6`).
  - Subjective visual eval (1–5): Judge mean (GPT-6.1 Sol, GPT-6 Astra, Claude Opus 5.5) Aesthetics `2.79+-0.17`, Realism `2.60+-0.23` (vs Holodeck `2.43 / 2.35`); 59 humans: Aesthetics `2.65+-0.48`, Realism `2.53+-0.54` (vs Holodeck `2.56 / 2.26`). Q-Align: Quality `3.97`, Aesthetics `3.13` (vs Holodeck `4.05 / 2.92`).
  - Ablation (20 attempts, seed 42): Full `SR 95.0%` (`839 s` median); `w/o envelope pre-layout` drops `SR` to `40.0%` (`Yield 85%`); `w/o constraint metrics` drops Layout to `42.8%`, Usability to `26.6%`, `SR` to `25.0%`; `w/o expert-annot. assets` drops `SR` to `70.0%`.
- **Unitree G1 Data Generation & Policy Eval (Table 6, 50 demos/task, 20 unseen trials)**:
  - Average pass rate `Y = 87.3%` (`67%–100%`), amortized API cost `C = $0.92`/traj (`~$70`/h across 300 trajectories / ~3.75 h, excluding video/sim/scene compute), avg time `L = 134 s`/traj.
  - Task pass rate / policy success (`ACT` / `pi_0.5` / `GR00T N1.7`): Fruit in basket (`100%`: `15 / 55 / 60%`), Box carrying (`86%`: `5 / 20 / 35%`), Trash disposal (`100%`: `10 / 45 / 75%`), Fridge placement (`67%`: `0 / 15 / 35%`), Switch pressing (`96%`: `20 / 60 / 75%`), Drawer storage (`75%`: `0 / 20 / 40%`).
- **Code Release Scope**: `Roboparty/RoboHome` ships `scene_workflow.py`, `src/`, `paper_eval/`, and `5` demo floor plans on Ubuntu 22.04 (Python 3.10/3.11 + Blender 5.2.1 LTS + CUDA); it notes that a successful generation run is not evidence of task completion, and does not ship the trajectory execution pipeline, furniture asset pool, or dataset.

## 4. Extracted Facts: `Scene2Sim` (`Roboparty/Scene2Sim`)

- **Ecosystem & Interop**: Unlisted in `Party_OS`, `roboparty.com`, and `lab.roboparty.com`. Exports metric, Z-up **`ras/scene-package/1`** bundles (`scene.usda` OpenUSD + `scene.xml` MuJoCo MJCF + PBR `.glb`/`.obj` + SHA-256 `manifest.json`) directly consumed by `RoboRAS` and `RoboHome`.
- **Architecture**: Agent-native Real-to-Sim toolkit governed by `AGENTS.md` + `5` skills (`scene2sim-agent`, `gs-to-pbr-decompose`, `blender-roomkit`, `pi3x-scene-reference`, `real2sim-local-refine`).
  - `scene2sim ingest`: Freezes 7 input modalities (`3dgs`, `single_image`, `multi_view`, `rgbd`, `video`, `measured`, `floorplan`) into `input_manifest.json` with SHA-256 + `scale_evidence`.
  - `scene2sim from-3dgs`: Cleans floaters, RANSAC support alignment to `+Z`, foreground/background split (`hybrid_gs` excised background `.ply` + support mesh, `pbr_mesh`, or `both`), Gaussian-density Marching Cubes + `xatlas` `512x512` `albedo.png`/`roughness.png` baking + **CoACD** concave multi-hull collisions (`group="1"` visual, `group="3"` collision in MJCF), plus `upgrade-asset` external `.glb`/`.obj` hot-swap.
  - `scene2sim sim-verify` / `refine` / `cousins`: CPU geometric/support/PBR/SHA-256 checks + **MuJoCo** gravity-settle (`skipped_engine_unavailable` if absent); base-hash-locked single-domain refinement (`geometry`/`materials`/`physics`); deterministic Digital Cousins generation.
- **Benchmarks & Scope**:
  - Open 3DGS Mip-NeRF 360 (5 scans, MuJoCo 4.0.1, `--scale 0.35 --input-up-axis colmap`): `4.54–12.27 s`, `1–8` objects, `11,726–49,244` visual tris, `12–70` CoACD hulls, `5/5` static PASS, `0.00–2.70 mm` MuJoCo settle displacement, `3/3` Digital Cousins each.
  - Desk1 single-image RGB MAE (`2026-09-30`): `14.48` fg / `15.37` full vs Pi3X (`15.68 / 16.28`) and MoGe-3 (`17.75 / 22.51`). Piper workcell check: Board A RMS `0.399 / 0.394 px`.
  - `KNOWN_LIMITATIONS.md`: Auto-inferred mass/friction/PBR are `assumed`; synthetic task-trace evaluator does not establish real-room manipulation or robot controller success; `quality_v3` and hosted online service are unshipped.
