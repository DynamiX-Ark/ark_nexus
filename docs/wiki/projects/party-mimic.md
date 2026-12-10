---
title: "Project: PartyMimic"
type: project
status: active
confidence: high
evidence_tier: literature-claim
created: 2026-12-10
updated: 2026-12-10
last_verified: 2026-12-10
verified_at: 2026-12-10
sources_read:
  - "https://github.com/Roboparty/PartyMimic (README.md, THIRD_PARTY_NOTICES.md)"
  - "https://github.com/Roboparty/Party_OS/blob/main/docs/mimiclite-vs-partymimic.md"
  - "https://github.com/Roboparty/Party_OS/blob/main/README.md"
  - "https://roboparty.github.io/PartyMimic/"
  - "https://lab.roboparty.com/en/projects/partymimic"
sources_inaccessible:
  - "https://roboparty.com/documents/party-os?doc=partymimic&lang=en (silent 200 fallback to Introduction; ?doc=partymimic page missing)"
  - "https://api.github.com/repos/Roboparty/PartyMimic (HTTP 403 unauthenticated API rate limit)"
maturity: "upstream-fork"
supersedes: []
superseded_by: null
repo_refs: {}
sources:
  - "../sources/party-os-party-mimic.md"
  - "../sources/party-os-catalog-2026.md"
related_adrs: []
relations:
  applies_to:
    - "../embodiments/unitree-g1-and-rp1.md"
  depends_on:
    - "../concepts/world-models-bptt-and-bfm.md"
    - "../datasets/humanoid-motion-and-manipulation-corpora.md"
  uses:
    - "../concepts/sim2real-and-deployment-engineering.md"
  validates: []
  contradicts: []
---

# Project: PartyMimic

> [!NOTE] Literature-Claim & Code Release Status
> **Maturity**: `upstream-fork` (**first-party RoboParty open-source repo shipped** at `Roboparty/PartyMimic`, `fork=False`, MIT License, with training/export code, `56` kneeling/crawling clips, and pretrained `.pt`/`.onnx` checkpoints). All metrics and behaviors on this page are compiled strictly from RoboParty documentation and project pages (`evidence_tier: literature-claim`; no source code inspected here). For Ark Nexus's local `sim-validated` derivative on Dobot Lumo, see [MimicPortal](../projects/mimic-portal.md) and [SuperMimic vs. PartyMimic vs. DobotMimic](../comparisons/supermimic-vs-partymimic-vs-dobotmimic.md).

## Provenance, Party OS Placement & Relation to DynamiX Ark

- **Ownership & Upstream Lineage**: First-party RoboParty repository (`Roboparty/PartyMimic`, `fork=False`, MIT code license), derived from `fuyichen0725/blinkmimic` (MIT) with portions from `zita-ch/supermimic_vibed` (MIT) and `Huy-Quang-Dao/instantTrack` (MIT). Compiled from [PartyMimic Source Card](../sources/party-os-party-mimic.md) and [Party OS Catalog](../sources/party-os-catalog-2026.md). Shipped `56` kneeling/crawling clips carry MIT; external training/test corpora (`LAFAN1`, gated `BONES-SEED`, `KungfuAthlete`, `XtremeMotion`, `MotionDecode`, `100STYLE`) and derived checkpoints retain their dataset licenses.
- **Party OS Taxonomy**: Listed under **System 0** (*Physical Control*, dated `2026-11-07`) on `lab.roboparty.com` and **Motion Control Infra -> Supervised learning (`NEW`)** in `Party_OS` (corresponding to DynamiX Ark's **Motion Control Infra** roadmap track). Missing from the stale `roboparty.com/documents/party-os` portal (`?doc=partymimic` silently returns `Introduction`).
- **Role vs. MimicLite**: `Party_OS/docs/mimiclite-vs-partymimic.md` positions **PartyMimic as the fast-iteration engine** (22 GB VRAM, 7–30 min on 1x RTX 4090) complementing **MimicLite as the deployment baseline** (model-free PPO/ROA).
- **Relation to DynamiX Ark**: [MimicPortal](../projects/mimic-portal.md) (Stage 2 in `../mimic_portal`) tracks upstream `Roboparty/PartyMimic` at commit `0897936` and adapts the BPTT recipe into `DobotMimic` / `Stable DobotMimic` for 29-DoF Dobot Lumo (`lumo_mjlab.xml`). Note that RoboParty's project page reports G1/RP1 results with `PartyMimic`'s own recipe, whereas Ark Nexus's `sim-validated` Lumo evaluation records `MimicPortal` extensions (`DobotMimic` cutting Lumo link RMSE by `60.5%` relative to the synced `0897936` `PartyMimic` baseline).

## Problem Formulation & Method Architecture

PartyMimic trains a single generalist whole-body tracking policy in `mjlab` / `MuJoCo Warp` via **online differentiable world-model backpropagation through time (`BPTT`)** in the SuperMimic / SHAC family (see [Differentiable World Models & BFMs](../concepts/world-models-bptt-and-bfm.md)):

1. **Core Loop**: Collect real simulator transitions -> fit an online MLP world model + reward/termination heads -> unroll the policy for `32` imagined steps inside the frozen world model -> compute analytic tracking rewards plus terminal critic value gradient $\nabla_s V$ -> update actor and critic.
2. **Encoders & Command Modalities**:
   - **Reference encoders**: Default `MLP` (fits 24 GB RTX 4090, 22 GB peak, 28–29 min for 12k iterations) and cross-attention `--ref_enc xattn` (`43 min`, `--pi_batch 1024` on 24 GB cards).
   - **Command interfaces**: Full joint reference (`--interface joint`) and sparse keypoints (`--interface sparse5`: pelvis, torso/head, wrists, ankles at current + 10 future frames).
3. **Key Algorithmic & Systems Choices (Author-Reported Ablations)**:
   - **Optimization**: `Muon` optimizer for policy and world model (`--pi_opt muon --wm_opt muon`, `--muon_wd 0.1`, where removing `Muon` adds `+10.7 mm` error and `+25 mm` on Dance), `--std_scale 0.35`, `--pi_ref_skip` (`+5.6 mm` if removed), `--pi_ema 0.995` (`+3.4 mm` if removed), `--v_gcons 0.5`, `--sil 1`.
   - **Adaptive data & sampling**: Diversity selection over `2,000` 1-s kinematic clusters (`tools/diversity`) + cluster-balanced and failure-share reset allocation (`--div_k 24`, `--reset_alloc lp`, `--start_alloc lp`).
   - **Asymmetric terrain & load (`--terrain`, `--grip`)**: Infers up to `16` static collision boxes per clip (chairs, stairs, boxes, walls, ladders) and passes an $11 \times 5$ pelvis-centered height scan (`-0.45` to `+1.05 m` forward, `±0.3 m` lateral), hidden `0–2 kg` wrist payloads, and a virtual friction-held squeezed object (`0.2–6 kg`, `μ = 0.4–1.0`) to the world model and critic while keeping the policy blind (observing only proprioception, reference, and a binary `hold` flag, plus estimating `(F, N, v)` from proprioceptive history).
   - **Long-run & Sim2Real guards**: `--v_clip 10 --v_clip_raw --wm_guard 5 --v_guard 5 --action_noise 0` prevent critic divergence and noise reliance up to `320k` iterations; `--act_lag 1,4` (`5–20 ms` command delay) plus static DR (`solref`, `armature`, `damping`, floor friction, RP1 `--dr_torsion auto`) suppress deployment ankle chatter and slip.
   - **Two-GPU `--pipeline`**: Overlaps collection/WM fit (GPU 0) with policy/critic updates (GPU 1) using `bf16` weight transfer for `1.6x` 1-GPU throughput.

## Humanoid Physical Grounding

- **Target Embodiments**:
  - **Unitree G1 (`--robot g1mj`)**: 29-DoF MJCF matching `mjlab` BeyondMimic actuator/default-pose setup (note `mjlab` training vs. `sim2real` MuJoCo evaluation).
  - **RoboParty RP1 (`--robot rp1`)**: 28 body joints, retargeted from G1 via `human-humanoid-tools` (`R2R` IK); enables `--dr_torsion auto` (`0.002–0.02 m`) because RP1's training MJCF defaults to `0.2 m` foot torsional friction.
  - **RP1 + DH116S (`--robot rp1h`)**: 28 body joints controlled by the policy (`assets/rp1_dh116s/`); DH116S hands are rigid during `mjlab` training and articulated (`6` active joints per hand driven by an independent `<= 0.6 N·m` PD squeeze when `hold=1`) during MuJoCo sim2sim manipulation tests.
- **Rates & Simulators**: **50 Hz** control and reference frequency (`0.20 s` lookahead = `10` future frames). Trained in `mjlab` / `MuJoCo Warp` (`torch 2.9.0`, CUDA 12.8); evaluated in `MuJoCo` via the `sim2real` leaderboard evaluator (`sim2real.patch`).
- **Exported ONNX Contract (`checkpoints/rp1_dh116s.onnx`, history $H = 10$)**:
  - Inputs: `proprio` `[H·90]` (joint pos - default, joint vel, root ang vel, projected gravity, previous action), `root_quat_hist` `[H·8]` (robot and reference root quaternions), `ref_kp` `[11·6·7]` (world position + `wxyz` quaternion for pelvis, torso, wrists, ankles across current + 10 future frames), `hold` `[H]`.
  - Outputs: `action` `[28]` (body joint targets) and `load_est` `[3]` (`friction / 50 N`, `squeeze / 50 N`, `slip speed m/s`).
- **Sim vs. Hardware Separation**: All quantitative tables below are **simulation metrics** (`MuJoCo` sim2sim evaluator). Physical robot claims (Unitree G1 sit/stand and manipulation; RP1 backflip and teleoperation) rest solely on project-page demonstration videos without quantitative hardware benchmarks (`literature-claim`).

## Benchmarks & Released vs. Unshipped Artifacts

### Held-Out Zero-Shot Tracking (5 Sets, 12k Iterations, 2-Seed Mean, MuJoCo Sim2Sim)

Trained on `10,745` clips (`41 h`, `918` motion types); evaluated on held-out `MotionDecode` (`Loco-80`, `Mani-48`, `Dance-40`, `Ground-60`) and `KungFuAthlete` (`Extreme-308`):

| Robot | Variant / Baseline | Compute | Mean (mm) | Loco | Mani | Dance | Ground | Extreme |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| **G1** | `SONIC` (official) | `21,000 GPU-h` | `55.1` | `28.7` (`100%`) | `45.5` (`100%`) | `48.6` (`99%`) | `65.7` (`86%`) | `87.0` (`75%`) |
| **G1** | `Mimic Lite v1.1` (official) | `50 GPU-h` | `57.1` | `25.0` (`99%`) | `28.3` (`94%`) | `43.3` (`55%`) | `93.6` (`66%`) | `95.4` (`47%`) |
| **G1** | `SuperMimic` (rebuilt `mjlab`) | `99 min` | `57.5` | `33.3` (`100%`) | `37.2` (`99%`) | `56.0` (`96%`) | `75.1` (`82%`) | `85.9` (`71%`) |
| **G1** | `PartyMimic, MLP` (default) | **`28 min`** | `38.4` | `26.0` (`100%`) | **`21.4`** (`100%`) | `36.2` (`95%`) | `51.5` (`94%`) | `57.1` (`70%`) |
| **G1** | `PartyMimic, attention` | `43 min` | **`37.4`** | `25.1` (`100%`) | `21.7` (`99%`) | **`34.7`** (`96%`) | **`51.0`** (`95%`) | **`54.4`** (`74%`) |
| **RP1** | `BlinkMimic` / `XMimic` | `68 / 59 min` | `53.6` | `32.1 / 31.2` | `28.0 / 28.1` | `49.8 / 49.3` | `80.9 / 81.3` | `77.4 / 78.1` |
| **RP1** | `PartyMimic, MLP` | **`29 min`** | `39.3` | `22.6` (`100%`) | **`16.3`** (`100%`) | `33.1` (`97%`) | **`71.5`** (`90%`) | `52.8` (`68%`) |
| **RP1** | `PartyMimic, attention` | `43 min` | **`38.7`** | **`22.4`** (`100%`) | `16.5` (`100%`) | **`31.8`** (`97%`) | `71.7` (`92%`) | **`51.3`** (`73%`) |
| **RP1** | `PartyMimic, sparse5 MLP` | `31 min` | `42.3` | `23.8` (`100%`) | `19.2` (`100%`) | `36.5` (`99%`) | `76.5` (`88%`) | `55.4` (`69%`) |
| **RP1** | `PartyMimic, sparse5 xattn` | `47 min` | `41.3` | `23.3` (`100%`) | `18.5` (`100%`) | `35.5` (`99%`) | `74.0` (`91%`) | `55.1` (`73%`) |

- **Full `BONES-SEED` Terrain Sim**: G1 (`129,205` clips, `4,902` terrain) reaches `99.05%` overall (`89.1%` terrain) in `13 min` (3k it) and `99.80%` (`97.2%` terrain) at 170k it (`6.8 h`); RP1 (`127,702` clips, `4,934` terrain) reaches `99.01%` (`83.8%` terrain) in `20 min` and `99.57%` (`93.5%` terrain) at 100k it (`4.3 h`).
- **Deployment Lag & Payload Sim**: `--act_lag 1,4` cuts RP1 ankle chatter (`1.40° -> 0.39°`), joint-target jerk (`109 -> 27 rad/s²`), and foot slip (`3.75 -> 1.03 cm/s`) under 10–20 ms latency; hidden wrist payload training reduces 2 kg wrist error (`~56 -> 19 mm` G1, `~57 -> 16 mm` RP1).
- **RP1 + DH116S Sim2Sim Lifting & VLM Planner**: Across 7 objects x 5 terrains (`24` runs/cell), lifts `92%` flat crates (`96%` wider-top) and `38%` overall; under `Qwen3.6-27B` / `Qwen3.6-35B-A3B` VLM planners via 50 Hz `sparse5` ZMQ, achieves `14/20` closed-loop box pick-and-place episodes (`17/20` single-shot localization). Also runs as the low-level controller under `INTACT`.

### Released vs. Unshipped Artifacts

- **Released in `Roboparty/PartyMimic`**: Training/eval/ONNX-export code (MIT), `56` kneeling/crawling clips (MIT), `assets/rp1_dh116s/`, and pretrained checkpoints (`checkpoints/g1_mlp.pt`, `checkpoints/rp1_mlp.pt`, `checkpoints/rp1_dh116s.{onnx,yaml,pt}`).
- **External / Unbundled Dependencies**: External motion corpora (`BONES-SEED` gated HF, `LAFAN1`, `KungFuAthlete`, `XtremeMotion`, `MotionDecode`, `100STYLE`) must be fetched/retargeted separately (`human-humanoid-tools` required for RP1 retargets); sim2sim evaluation and deployment require an external `sim2real` checkout patched with `tools/sim2real.patch`. No dedicated `roboparty.com` `?doc=partymimic` guide or standalone academic PDF/arXiv paper is published.
