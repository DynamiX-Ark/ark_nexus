---
title: "Party OS: RoboHome & Scene2Sim (Whole-Home & Real-to-Sim Scene Generation)"
type: project
status: active
confidence: high
evidence_tier: literature-claim
created: 2026-12-10
updated: 2026-12-10
last_verified: 2026-12-10
verified_at: 2026-12-10
sources_read:
  - "https://github.com/Roboparty/RoboHome (README.md, USAGE.md, paper_eval/README.md, LICENSE)"
  - "https://roboparty.github.io/RoboHome/"
  - "https://lab.roboparty.com/en/projects/robohome"
  - "https://arxiv.org/abs/2611.37700"
  - "https://arxiv.org/html/2611.37700v1"
  - "https://github.com/Roboparty/Scene2Sim (README.md, README_EN.md, KNOWN_LIMITATIONS.md, docs/example/RESULTS.md, public_contract/CAPABILITIES.md, LICENSE)"
  - "https://huggingface.co/spaces/Wgeorge321/roboparty-real2sim-showcase"
sources_inaccessible:
  - "https://roboparty.com/documents/party-os?doc=robohome&lang=en (200 silent fallback to Introduction; generate still listed)"
  - "https://roboparty.com/documents/party-os?doc=scene2sim&lang=en (200 silent fallback to Introduction)"
  - "https://lab.roboparty.com/en/projects/scene2sim (404)"
  - "RoboHome Hugging Face dataset & 20K/60K assets (Coming soon; furniture pool & RPLAN seeds unbundled)"
maturity: "upstream-fork"
supersedes: []
superseded_by: null
repo_refs: {}
sources:
  - "../sources/party-os-robohome-and-scene2sim.md"
  - "../sources/party-os-catalog-2026.md"
  - "../sources/paper-robohome.md"
related_adrs: []
relations:
  applies_to:
    - "../embodiments/unitree-g1-and-rp1.md"
  depends_on:
    - "../concepts/sim2real-and-deployment-engineering.md"
  uses:
    - "../projects/humanoid-research-tracks.md"
  validates: []
  contradicts: []
---

# Party OS: RoboHome & Scene2Sim (Whole-Home & Real-to-Sim Scene Generation)

> [!NOTE] Code Release Status & Evidence Scope
> **Code shipped (`maturity: upstream-fork`)**: Both `Roboparty/RoboHome` and `Roboparty/Scene2Sim` are public first-party (`fork=false`) GitHub repositories. However, `RoboHome` ships only the **scene-generation pipeline** (and 5 demo floor plans) without its `120K+` furniture asset pool, RPLAN floorplans, `20K+` / `60K+` Hugging Face dataset (`Coming soon`), or trajectory-execution pipeline. All claims and metrics below come strictly from READMEs, docs, project pages, and `arXiv:2611.37700` (`evidence_tier: literature-claim`; implementation source code was not inspected).

---

## 1. Provenance, Party OS Placement & DynamiX Ark Relationship

- **Paper Receipt**: [Source Paper: RoboHome (arXiv:2611.37700v1)](../sources/paper-robohome.md).

| Component | Repository & Provenance | Stars / License | Party OS System & Portal Status | Relationship to DynamiX Ark |
| --- | --- | --- | --- | --- |
| **`RoboHome`** | First-party `Roboparty/RoboHome` (`fork=false`, `arXiv:2611.37700`) | `170`★ / `RoboHome Noncommercial License 1.0` | **Party Infra** (`Data generation`, `NEW` in `Party_OS`; **Infra** `2026-11-27` on `lab.roboparty.com`). **Missing** on `roboparty.com` (replaces `generate` on GitHub while `roboparty.com` still shows `generate`). | Upstream whole-home data-generation reference; paper uses `PartyMimic` (upstream of [MimicPortal](mimic-portal.md)) as its frozen 50 Hz tracker and `GMR` for retargeting. |
| **`Scene2Sim`** | First-party `Roboparty/Scene2Sim` (`fork=false`) + HF showcase (`Wgeorge321/roboparty-real2sim-showcase`) | `39`★ / `LICENSE` file is **MIT** (`README.md` / `README_EN.md` badge says **Apache-2.0**) | **Unlisted** in `Party_OS`, `roboparty.com` (`?doc=scene2sim` falls back to `Introduction`), and `lab.roboparty.com` (`/en/projects/scene2sim` is `404`). Maps to **Party Infra / Real2Sim2Real**. | Upstream Real-to-Sim asset/scene pipeline exporting metric Z-up `ras/scene-package/1` bundles consumed by `RoboRAS` and `RoboHome`. Not integrated locally in Ark Nexus. |

> [!WARNING] Cross-Source & License Discrepancies
> 1. **`generate` vs `RoboHome` vs `Kimodo`**: `Party_OS` GitHub replaced `generate` with `RoboHome`, whereas `roboparty.com/documents/party-os?doc=introduction` (stale at `2026-10-20`) still displays `generate`, and Ark Nexus [Research Tracks](humanoid-research-tracks.md) previously mapped `generate` to NVIDIA `Kimodo`.
> 2. **`Scene2Sim` License Mismatch**: `Roboparty/Scene2Sim`'s `LICENSE` file (and GitHub API metadata) is **MIT**, whereas `README.md` and `README_EN.md` display an **Apache-2.0** badge and text.

---

## 2. Problem Formulation & Method Architecture

### `RoboHome` (`arXiv:2611.37700`)

1. **Affordance-Constrained Whole-Home Scene Generation** (released in `Roboparty/RoboHome`):
   - **Inputs**: Normalized real RPLAN metric floorplan (or floorplan image parsed locally by `Qwen3-VL`, calling zero commercial models for scene gen), room functions, optional task requirement $Q=(O_q,M_q,I_q,Z_q)$, and embodiment traversal config $\Gamma=(r_b, r_c, h_w, w_{\mathrm{main}}, w_{\min})$ (default $r_b=0.175\text{ m}$). Assets are **never rescaled**.
   - **Stage 1 — Semantic-Envelope Pre-Layout (`5 cm` voxels)**: Depth-first search with backtracking checks size tolerance/fill constraints, functional relative offsets, reserved spatial regions (door swings, windows, furniture fronts, task operating spaces), and 2D dilated free-space connectivity $\Omega_j^{\mathrm{free}}(r)$ from entrance to all rooms/doors (attempted at carrying radius $(r_c, w_{\mathrm{main}})$, falling back to walking radius $(r_b, w_{\min})$).
   - **Stage 2 — Real-Asset Joint Layout (`0.4 m` grid + rule/wall/corner candidates, `<=80,000` nodes/room)**: Jointly searches filtered assets $\mathcal{A}_i^{\mathrm{env}}$ and poses minimizing soft cost $\ell$ over prior deviation plus $L_{\mathrm{wall}}, L_{\mathrm{side}}, L_{\mathrm{gap}}, L_{\mathrm{axis}}, L_{\mathrm{face}}$ and functional-margin deficiency $L_{\mathrm{mar}}$, while enforcing hard boundary/collision/support/connectivity checks; returns $\arg\min L_{\mathrm{mar}}$.
   - **Verification & Export**: Post-save geometry readback ($2V/S \le 10\,\mu\text{m}$, $0\text{–}10\text{ mm}$ wall gap, $r=0.175\text{ m}$ traversal, physics joint motion test) exported as loadable **Isaac Sim** USD + per-object JSON manifest + geometric interaction estimates $\mathcal{T}=\Phi(S,B)$.
2. **Demonstration-Free Long-Horizon Trajectory Generation** (paper pipeline; execution code not bundled in `RoboHome`):
   - A coding agent (`Claude Opus 5.5`) writes goal predicates $\mathcal{G}$, a video prompt, and a Python program over primitive library $\mathcal{L}$.
   - Video generator (`Seedance 2.0`) synthesizes a full-task demonstration from the rendered first frame ($T_{\mathrm{cam}}$); whole-body motion is recovered via `GenHOI` + `GMR` and segmented into locomotion (planar root waypoints) and manipulation (relative hand path $\Delta_t = h_t^{\mathrm{vid}} - h_{\mathrm{end}}^{\mathrm{vid}}$ translated to simulation ground-truth $x^*$, i.e., $h_t = x^* + \Delta_t$).
   - Executed in **MuJoCo** at **50 Hz** by a frozen `PartyMimic` tracking policy $\pi_{\mathrm{trk}}$ with save-state, error-compensated rollback ($x^* - e$), and deterministic open-loop replay acceptance (rendered in Isaac Sim for visualization).

### `Scene2Sim` (`Roboparty/Scene2Sim`)

Agent-native Real-to-Sim pipeline governed by `AGENTS.md` and 5 bundled `.agents/skills/` (`scene2sim-agent`, `gs-to-pbr-decompose`, `blender-roomkit`, `pi3x-scene-reference`, `real2sim-local-refine`):
- **Ingest (`scene2sim ingest`)**: Freezes 7 input modalities (`3dgs`, `single_image`, `multi_view`, `rgbd`, `video`, `measured` [`scene2sim workcell`], `floorplan` [RoboHome interop]) into `input_manifest.json` with SHA-256 hashes and `scale_evidence`.
- **3DGS Decomposition (`scene2sim from-3dgs`)**: Removes floaters, aligns dominant support plane to `+Z` (`z=0`) via RANSAC, splits foreground objects (voxel clustering / 3D boxes / InteriorGS `labels.json`) from clean background (`hybrid_gs` excised `background.ply` + support mesh, `pbr_mesh`, or `both`), reconstructs watertight meshes via Gaussian-density Marching Cubes + `xatlas` `512x512` `albedo.png`/`roughness.png` + **CoACD** concave multi-hull collisions (`group="1"` visual / `group="3"` collision in MJCF), and supports `upgrade-asset` external `.glb`/`.obj` hot-swap.
- **Verification, Refinement & Cousins**: `scene2sim sim-verify` runs CPU penetration/support/PBR/SHA-256 checks + **MuJoCo** gravity-settle (`skipped_engine_unavailable` if MuJoCo is missing); `scene2sim refine` applies base-hash-locked single-domain (`geometry`/`materials`/`physics`) edits; `scene2sim cousins` generates collision-free Digital Cousins; exports `ras/scene-package/1` (`scene.usda` + `scene.xml` + `.glb`/`.obj` + `manifest.json`).

---

## 3. Humanoid Physical Grounding

- **Embodiments**:
  - `RoboHome`: Demonstrates **Unitree G1**, **RoboParty RP1**, and wheeled dual-arm **Gento Luna**. Quantitative trajectory and policy experiments cover **Unitree G1 only** in simulation: **50 Hz** whole-body reference $a_t = (p_t, R_t, q_t, c_t) \in \mathbb{R}^{40}$ (root position + orientation, 29 joint angles, 2 hand openings) tracked by frozen `PartyMimic` in **MuJoCo** (and rendered in **Isaac Sim**). The paper explicitly notes that its default $r_b = 0.175\text{ m}$ traversal check is smaller than the standing footprints of G1, RP1, and Luna (necessary but insufficient for embodiment feasibility).
  - `Scene2Sim`: Metric Z-up OpenUSD + MuJoCo MJCF bundles verified via **MuJoCo 4.0.1** gravity-settle checks; `KNOWN_LIMITATIONS.md` states that auto-inferred mass/friction/PBR priors are marked `assumed` and no robot controller or real-room manipulation success is established.
- **Simulation vs Hardware**: Neither `RoboHome` nor `Scene2Sim` claims physical hardware robot validation (`RoboHome` results are simulation-only; `Scene2Sim` reports static/MuJoCo settle checks and single-image/workcell RGB/reprojection fits).

---

## 4. Literature Benchmarks & Released vs Unshipped Artifacts

### Literature Benchmarks (`arXiv:2611.37700` & `Scene2Sim/README_EN.md`)

- **`RoboHome` Scene Quality** (20 RPLAN floorplans x 3 seeds = 60 attempts, 90 min budget; SceneSmith `0/60`):

| Method | Saved (/60) | Func. Comp. ($C_{\mathrm{req}}/C_{\mathrm{func}}$) ↑ | Layout ($R_{\mathrm{rel}}$) ↑ | Usability ($R_{\mathrm{room}}/R_{\mathrm{use}}$) ↑ | Geom. Val. ($P_{\mathrm{col}}\downarrow / P_{\mathrm{out}}\downarrow / S_{\mathrm{sup}}\uparrow$) | Judge Aes. / Real. (1–5) | Human Aes. / Real. (1–5) |
| --- | ---: | --- | --- | --- | --- | --- | --- |
| **RoboHome** | **55 (91.7%)** | **91.6%** (`91.7 / 91.6`) | **93.9%** (`93.9`) | **85.4%** (`97.7 / 73.2`) | **99.1%** (`0.2% / 0.0% / 97.6%`) | **2.79 / 2.60** | **2.65 / 2.53** |
| **Holodeck** | 38 (63.3%) | 67.7% (`76.3 / 59.1`) | 71.1% (`71.1`) | 75.7% (`95.5 / 55.9`) | 85.6% (`7.1% / 0.8% / 64.6%`) | 2.43 / 2.35 | 2.56 / 2.26 |
| **EmbodiedGen V2** | 29 (48.3%) | 56.9% (`58.9 / 54.9`) | 56.5% (`56.5`) | 61.5% (`70.9 / 52.2`) | 84.9% (`15.9% / 6.3% / 76.9%`) | 2.14 / 2.16 | 2.14 / 2.03 |

- **`RoboHome` Ablation** (20 attempts, seed 42): Full (`SR 95.0%`, `839 s` median); `w/o envelope pre-layout` (`SR 40.0%`, `Yield 85%`); `w/o constraint metrics` (`SR 25.0%`, Layout `42.8%`, Usability `26.6%`); `w/o expert-annot. assets` (`SR 70.0%`).
- **`RoboHome` G1 Data Gen & Policy Eval** (Table 6, 50 demos/task, 20 eval trials; avg pass rate $Y=87.3\%$, amortized program API cost $C=\$0.92$/traj or `~$70`/h across 300 trajectories, avg time $L=134\text{ s}$/traj):
  - Fruit in basket: `Y=100%`, `ACT 15%` / `pi_0.5 55%` / `GR00T N1.7 60%`.
  - Box carrying: `Y=86%`, `ACT 5%` / `pi_0.5 20%` / `GR00T N1.7 35%`.
  - Trash disposal: `Y=100%`, `ACT 10%` / `pi_0.5 45%` / `GR00T N1.7 75%`.
  - Fridge placement: `Y=67%`, `ACT 0%` / `pi_0.5 15%` / `GR00T N1.7 35%`.
  - Switch pressing: `Y=96%`, `ACT 20%` / `pi_0.5 60%` / `GR00T N1.7 75%`.
  - Drawer storage: `Y=75%`, `ACT 0%` / `pi_0.5 20%` / `GR00T N1.7 40%`.
- **`Scene2Sim` Mip-NeRF 360 3DGS Benchmark** (MuJoCo 4.0.1, 5 scans): `4.54–12.27 s` conversion, `1–8` objects, `11,726–49,244` visual tris, `12–70` CoACD hulls, `5/5` static PASS, `0.00–2.70 mm` MuJoCo settle displacement, `3/3` Digital Cousins per scene. Historical Desk1 RGB MAE: `14.48` fg / `15.37` full vs Pi3X (`15.68 / 16.28`) & MoGe-3 (`17.75 / 22.51`); Piper workcell Board A RMS `0.399 / 0.394 px`.

### Released vs Unshipped Artifacts

- **`RoboHome` Released**: Scene-generation CLI (`scene_workflow.py`, `src/`), `paper_eval/`, and 5 demo floor plans (Ubuntu 22.04 + Blender 5.2.1 LTS + CUDA).
- **`RoboHome` Unshipped**: Trajectory-generation execution pipeline, `120K+` furniture asset library (`19,795` runtime-qualified assets), RPLAN floorplans (`44,036` valid / `80,788` source), and the `20K+` USD scenes / `60K+` trajectory dataset (`Hugging Face: Coming soon`, pending licensing review).
- **`Scene2Sim` Released / Unshipped**: Full `scene2sim` CLI/package, 5 Agent skills, and HF showcase Space (`Wgeorge321/roboparty-real2sim-showcase`) are released; proposed `quality_v3` redesign and hosted online/Astra service remain unshipped.
