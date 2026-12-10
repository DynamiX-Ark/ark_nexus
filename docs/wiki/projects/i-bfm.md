---
title: "Project: I-BFM (Interactive Behavioral Foundation Model)"
type: project
status: active
confidence: medium
evidence_tier: literature-claim
created: 2026-12-10
updated: 2026-12-10
last_verified: 2026-12-10
verified_at: 2026-12-10
maturity: "upstream-fork"
sources_read:
  - "https://github.com/Roboparty/I-BFM-Code (main@4f19b33, README.md, ibfm/docs/RP1_TRAINING.md, deploy/g1_carry_box_166m/README.md, LICENSE)"
  - "https://github.com/LeCAR-Lab/BFM-Zero (README.md)"
  - "https://iamhardworking.github.io/I-BFM/"
  - "https://roboparty.com/documents/party-os?doc=i-bfm&lang=en"
  - "https://lab.roboparty.com/en/projects/i-bfm"
  - "https://arxiv.org/abs/2610.06129"
  - "https://arxiv.org/html/2610.06129"
sources_inaccessible:
  - "https://huggingface.co/datasets/HanSj77/I-BFM-166560M-replay-buffer (210 GiB replay shards not downloaded locally)"
  - "Roboparty/I-BFM-Code Git LFS weights (checkpoints/ibfm-166m, ~3.4 GB) and unbundled RP1 caches (1,171,419,979 bytes)"
  - "Vendor LuMo B002 Python protobuf module (LusterFrameStruct_pb2.py) and absent sample CSV (g1_robot_state_sample.csv)"
supersedes: []
superseded_by: null
repo_refs: {}
sources:
  - "../sources/party-os-i-bfm.md"
  - "../sources/party-os-catalog-2026.md"
  - "../sources/paper-i-bfm.md"
related_adrs: []
relations:
  applies_to:
    - "../embodiments/unitree-g1-and-rp1.md"
  depends_on:
    - "../projects/humanoid-research-tracks.md"
    - "../concepts/world-models-bptt-and-bfm.md"
  uses:
    - "../datasets/humanoid-motion-and-manipulation-corpora.md"
    - "../concepts/rl-locomotion-and-imitation.md"
    - "../concepts/sim2real-and-deployment-engineering.md"
  validates: []
  contradicts: []
---

# Project: I-BFM (Interactive Behavioral Foundation Model)

> [!NOTE] Code Release & Evidence Status
> **Release status (`maturity: upstream-fork`)**: First-party RoboParty repository `Roboparty/I-BFM-Code` (`main@4f19b33`, `89` stars, **CC BY-NC 4.0** noncommercial license) ships G1 H200 training code (`MJLab 1.4.0` / `MuJoCo 3.8`), the `166.560M`-step G1 checkpoint (Git LFS), interactive Carry/Push/Kick MuJoCo controllers, a G1 Carry Box real-robot deploy package (`deploy/g1_carry_box_166m/`), and RP1 training configs (`ibfm/docs/RP1_TRAINING.md`), with `210 GiB` replay shards on Hugging Face (`HanSj77/I-BFM-166560M-replay-buffer`). Real-robot deploy for Push/Kick/RP1 and RP1 caches/checkpoints are **not** included. All claims and metrics below are compiled from documentation and `arXiv:2610.06129v1` (`evidence_tier: literature-claim`).

## Role in Party OS & DynamiX Ark

- **Paper Receipt**: [Source Paper: I-BFM (arXiv:2610.06129v1)](../sources/paper-i-bfm.md).

- **Provenance & Ownership**: Authored by Ziqi Han, Yitang Li, Junhan Sun, Fanrong Dong, Yaojie Shen, Lei Ye, Zetong Jing, Yongqi Zhang, Yiming Zhang, Xue Wang, and Hao Zhao (Tongji, Tsinghua, Zhejiang, HIT, ShanghaiTech, and RoboParty Lab). `Roboparty/I-BFM-Code` (`fork=False`) builds on **`LeCAR-Lab/BFM-Zero`** (`arXiv:2511.04131`, `humanoidverse`), with `deploy/g1_carry_box_166m/` derived from `Roboparty/UFO`. Retains upstream **CC BY-NC 4.0** noncommercial license.
- **Party OS System & Track**: Categorized under **System 0** (*Physical Control*) -> **Interaction & Perception Infra** (*Interaction BFM*) in `Roboparty/Party_OS` (`e89f186`) and `lab.roboparty.com`.
- **Relationship to DynamiX Ark**: Referenced in [Broader Research Tracks](../projects/humanoid-research-tracks.md) and [Unitree G1 & RP1](../embodiments/unitree-g1-and-rp1.md) under the **Perception & Interaction Stack** (`In Use` external reference); shares the Forward–Backward (`FB`) lineage summarized in [World Models & BFM](../concepts/world-models-bptt-and-bfm.md) alongside `UFO` and `P-BFM`. No local DynamiX Ark checkout or Lumo port exists.

> [!WARNING] Cross-Source Deployment Scope Drift (`roboparty.com` vs. GitHub `main@4f19b33`)
> `roboparty.com/documents/party-os?doc=i-bfm&lang=en` explicitly states *"The repository does not include real-robot deployment software."* However, `Roboparty/I-BFM-Code` (`main@4f19b33`, `2026-11-19`) subsequently added `deploy/g1_carry_box_166m/` for G1 Carry Box (requiring external **LuMo motion capture** and unbundled `LusterFrameStruct_pb2.py`), while Push Box, Kick Box, and RP1 real-robot deployment code remain unshipped.

## Problem Formulation & Method Architecture

I-BFM extends body-only Forward–Backward (`FB`) behavioral foundation models to contact-rich humanoid–object interaction without task-specific policy retraining or online trajectory replanning:

1. **Coupled Interaction State**: Models $s_t = (s_t^{\mathrm{hum}}, s_t^{\mathrm{obj}}, s_t^{\mathrm{con}}, s_t^{\mathrm{id}})$ combining humanoid proprioception, object pose/velocity/goal displacement/presence indicator, and bilateral hand–object contact indicators, hand positions, and hand-to-object displacement vectors. Carry, push, and kick share the same task ID; pure locomotion samples zero out object and contact fields.
2. **Unsupervised FB + Motion Prior + Aux Pretraining**: Trains forward $F_\phi(s,a,z)$ and backward $B_\psi(s)$ maps over a `256-D` hypersphere ($r = \sqrt{d} = 16$) jointly with a conditional discriminator $Q_D$ and auxiliary interaction critic $Q_{\mathrm{aux}}$ ($\mathcal{L}_{\mathrm{FB}} + \lambda_D \mathcal{L}_D + \lambda_{\mathrm{aux}} \mathcal{L}_{\mathrm{aux}}$) using online exploration mixed with `30%` LaFAN, `40%` OmniRetarget Carry Box, and `30%` OmniRetarget Kick Box priors (`250M` steps scheduled; `166,559,744`-step G1 checkpoint released).
3. **LOGO (Local–Goal Objective Geometry Operator)**: Motivated by `INTACT` (`arXiv:2607.26056`), avoids blurring immediate physical transitions across an 8-step mean $\frac{1}{H}\sum B_\psi(s_{t+k})$. Projects both immediate target $z_{\mathrm{local}} = \mathcal{P}(B_\psi(s_{t+1}))$ and horizon goal $z_{\mathrm{goal}} = \mathcal{P}(B_\psi(s_{t+H}))$ ($H=8$) onto the tangent plane at $z_t$ via spherical log-map $m_t(z_\star) = \operatorname{Log}_{z_t}(z_\star)$, training a single shared actor with $\mathcal{L}_{\mathrm{LOGO}} = \mathcal{L}_{\mathrm{base}} + \beta(\frac{4}{7}\mathcal{L}_{\mathrm{local}} + \frac{3}{7}\mathcal{L}_{\mathrm{goal}})$ ($\beta=0.005$, sphere-log mode `actor`).
4. **Reward Inference & Phase Controllers**: Evaluates downstream phase rewards over replay transitions ($z_r = \mathcal{P}(\frac{1}{N}\sum B_\psi(s_i) r(s_i))$). Task controllers switch pre-inferred phase latents (approach, align, lift, carry, place, recover) in closed loop.

## Humanoid Physical Grounding

| Aspect | Unitree G1 (`g1_29dof`) | RoboParty RP1 (`rp1_28dof_official_pd`) |
| --- | --- | --- |
| **DoFs & Assets** | `29` actuated joints (`g1_mjlab`). | `28` actuated joints (`rp1_3_2` MJCF); official PD mapped from 24-DoF `Roboparty/robolab@45cdc13` (`kp=120/35/25/12.5`, `kd=7.5/2.5/1.5/0.75`). |
| **Control & Physics Rates** | `50 Hz` policy (`20 ms` step); `0.005 s` (`200 Hz`) physics in Paper Appendix A. | Configured in `ibfm/docs/RP1_TRAINING.md` (`rp1_official_pd_250m`). |
| **Observation / Action** | Deployed ONNX actor (`deploy/g1_carry_box_166m/`) accepts **`1,252` inputs** -> **`29` joint actions**; requires external **LuMo MoCap** for robot root & object poses (encoders + IMU alone are insufficient). | Configured with RP1 object geometry, contact observations, and `2 cm / 2 deg` object pose noise. |
| **Training Scale & DR** | `8x H200`, `1,024` envs/GPU, `5.12M` replay/GPU; box `0.7 kg` (`0.5–1.0 kg`), PD `0.75–1.25x`, delay `0–1` step, foot friction `0.4–1.25`. | `8` GPUs, `512` envs/GPU (`BUFFER_DEVICE=cpu` option for 48 GB GPUs), `250M` steps, `3,549` motions (`30/40/30`), box `1.25 kg` (`0.8–1.2x`). |
| **Simulator** | **MJLab 1.4.0 / MuJoCo 3.8** (`PyTorch 2.7`, Python `3.10`). | **MJLab 1.4.0 / MuJoCo 3.8** (`carry-box.mp4` `44 s` sim at step `249,839,616`, 5 deterministic sims passed). |

## Benchmark Numbers & Artifact Inventory (`literature-claim`)

### Simulation Benchmarks (`arXiv:2610.06129v1` Table I, MuJoCo G1, `3 x 100` Episodes)

Protocol: `60 s` max, `0.2 m` goal threshold (`3D` for I-BFM Carry / `OmniContact` Push; `XY` for `LessMimic`), `SR-O` applies `200 N` for `0.2 s` to box (downward Carry; horizontal Push/Kick), `SR-R` applies `2,000 N` downward for `0.3 s` to robot pelvis.

| Method | Carry SR $\uparrow$ | Carry $E_{\mathrm{obj}}$ $\downarrow$ | Carry SR-O $\uparrow$ | Carry SR-R $\uparrow$ | Push SR $\uparrow$ | Push SR-O $\uparrow$ | Push SR-R $\uparrow$ | Kick SR $\uparrow$ | Kick SR-O $\uparrow$ | Kick SR-R $\uparrow$ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **I-BFM (Paper Table I)** | **`94.3 ± 3.1%`** | **`0.15 ± 0.02`** | **`91.0 ± 1.0%`** | **`89.3 ± 1.5%`** | **`75.0 ± 6.6%`** | **`46.0 ± 4.4%`** | **`74.3 ± 5.8%`** | **`70.0 ± 3.6%`** | **`57.3 ± 7.6%`** | **`60.0 ± 8.7%`** |
| **OmniContact** | `92.7 ± 0.6%` | `0.19 ± 0.01` | `60.0 ± 7.0%` | `1.3 ± 2.3%` | `42.0 ± 2.6%` | `40.0 ± 10.5%` | `2.7 ± 1.5%` | `1.3 ± 0.6%` | `0.0 ± 0.0%` | `0.0 ± 0.0%` |
| **PhysHSI** | `37.7 ± 2.3%` | `0.63 ± 0.03` | `1.0 ± 0.0%` | `0.0 ± 0.0%` | – | – | – | – | – | – |
| **LessMimic** | `26.0 ± 1.7%` | `0.79 ± 0.01` | `7.0 ± 2.6%` | `2.7 ± 2.1%` | `1.7 ± 1.5%` | `1.0 ± 1.0%` | `0.7 ± 0.6%` | – | – | – |

- **LOGO Ablation (`arXiv:2610.06129v1` Table II, Carry Box)**: `I-BFM` (`94.3%` SR, `0.15 m` $E_{\mathrm{obj}}$, `1.02` $E_{\mathrm{jpos}}$) vs `I-BFM w/o LOGO` (`51.0%` SR, `0.33 m` $E_{\mathrm{obj}}$, `1.06` $E_{\mathrm{jpos}}$).

> [!WARNING] Reported Number Discrepancies (Paper Table I vs. Prose & Project Website)
> 1. **Push Box & Kick Box**: Project website (`iamhardworking.github.io/I-BFM/`) and `roboparty.com` report **`90.00%` / `85.33%` / `84.67%`** (Push) and **`81.67%` / `79.67%` / `86.67%`** (Kick), differing from `arXiv:2610.06129v1` Table I (`75.0%` / `46.0%` / `74.3%` and `70.0%` / `57.3%` / `60.0%`).
> 2. **Carry Box $E_{\mathrm{obj}}$**: Section V-B prose prints `0.11 m`, whereas Paper Tables I and II and `lab.roboparty.com` report `0.15 m`.

### Real-World Hardware Demos (`literature-claim`)
- **Physical Unitree G1 (`50 Hz`, `0.35 m / 0.7 kg` box, LuMo MoCap)**: Paper Section V-F demonstrates Carry failure recovery, external disturbance recovery, Push, Kick, stylistic box carry/rotation, and `push-carry-place` skill chaining without retraining; no quantitative multi-trial hardware success statistics are reported.

### Released vs. Unshipped Artifacts
- **Released**: G1 training code, `166.560M`-step G1 checkpoint (`~3.4 GB` Git LFS), `210 GiB` Hugging Face replay buffer (`HanSj77/I-BFM-166560M-replay-buffer`), interactive MuJoCo Carry/Push/Kick controllers + latents, `deploy/g1_carry_box_166m/` G1 Carry deploy package, and RP1 28-DoF training configs + `carry-box.mp4`.
- **Unshipped**: Real-robot deployment packages for Push Box, Kick Box, and RP1; RP1 `249.84M`-step checkpoint, latents, and six `.pkl` caches (`1.17 GB`); vendor LuMo protobuf SDK (`LusterFrameStruct_pb2.py`); sample CSV `g1_robot_state_sample.csv`.
