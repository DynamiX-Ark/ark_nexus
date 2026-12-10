---
title: "Project: PredActor (Predictive Action Diffusion)"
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
  - "https://github.com/Roboparty/PredActor (master@ffabd76, README.md)"
  - "https://github.com/MasterYip/PredActor (master@ffabd76, README.md, docs/training.md, PredActor/diffusion_deploy/doc/DEPLOYMENT.md)"
  - "https://masteryip.github.io/predactor.github.io/"
  - "https://roboparty.com/documents/party-os?doc=predactor&lang=en"
  - "https://lab.roboparty.com/en/projects/predactor"
  - "https://arxiv.org/abs/2609.24840"
  - "https://arxiv.org/html/2609.24840"
sources_inaccessible:
  - "https://huggingface.co/MasterYip/PredActor_Artifacts (artifact weights/datasets referenced in docs, not downloaded locally)"
supersedes: []
superseded_by: null
repo_refs: {}
sources:
  - "../sources/party-os-predactor.md"
  - "../sources/party-os-catalog-2026.md"
  - "../sources/paper-predactor.md"
related_adrs: []
relations:
  applies_to:
    - "../embodiments/unitree-g1-and-rp1.md"
  depends_on:
    - "../projects/humanoid-research-tracks.md"
  uses:
    - "../datasets/humanoid-motion-and-manipulation-corpora.md"
    - "../concepts/rl-locomotion-and-imitation.md"
    - "../concepts/sim2real-and-deployment-engineering.md"
  validates: []
  contradicts: []
---

# Project: PredActor (Predictive Action Diffusion)

> [!NOTE] Code Release & Evidence Status
> **Release status (`maturity: upstream-fork`)**: Public code is released under the **MIT License** at `MasterYip/PredActor` (`master@ffabd76`, mirrored `0/0` by `Roboparty/PredActor`), covering browser MuJoCo evaluation, IsaacLab collection, MotionCLIP dyeing, BC training, and experimental C++ deployment (`PredActor/diffusion_deploy/`), with checkpoints/motions hosted on Hugging Face (`MasterYip/PredActor_Artifacts`); **DAgger (`[ ]`) remains unreleased**. All claims and metrics below are compiled from project documentation and `arXiv:2609.24840v3` (`evidence_tier: literature-claim`); none have been locally reproduced or validated in DynamiX Ark.

## Role in Party OS & DynamiX Ark

- **Paper Receipt**: [Source Paper: PredActor (arXiv:2609.24840v3)](../sources/paper-predactor.md).

- **Provenance & Ownership**: Developed by Lei Ye, Haibo Gao, Yitang Li, Peng Xu, Zetong Jing, Junhan Sun, Fanrong Dong, Ziqi Han, Xue Wang, Jianhua Sun, Cewu Lu, Hao Zhao, and Liang Ding across Harbin Institute of Technology, Shanghai Innovation Institute, RoboParty Lab, Tsinghua University, Shanghai Jiao Tong University, HexLab, and SFTR. `Roboparty/PredActor` (`6` stars) is a `fork=True` identical (`ahead=0, behind=0`) mirror of `MasterYip/PredActor` (`121` stars).
- **Party OS System & Track**: Categorized under **System 0** (*Physical Control*) -> **Motion Control Infra** (*Action-level diffusion policy*) in `Roboparty/Party_OS` (`e89f186`) and `lab.roboparty.com`.
- **Relationship to DynamiX Ark**: Listed in [Broader Research Tracks](../projects/humanoid-research-tracks.md) as an external motion-generation/diffusion-control reference (`Motion Generation` track) alongside `Kimodo` and `MotionBricks`. Unlike DynamiX Ark's core [MimicPortal](../projects/mimic-portal.md) BPTT tracker (which tracks explicit reference trajectories), PredActor eliminates the separate deployment-time tracker via joint state–action diffusion; no local DynamiX Ark checkout or Lumo port exists.

> [!WARNING] Cross-Source Documentation Drift (`roboparty.com` vs. GitHub `master@ffabd76`)
> `roboparty.com/documents/party-os?doc=predactor&lang=en` (dated ~`2026-10-20`) states that *"DAgger data aggregation and real-robot deployment code are not yet released."* On `2026-10-23`, `PredActor@ffabd76` added `PredActor/diffusion_deploy/` (C++ LibTorch/SDK2 runtime and `DEPLOYMENT.md`), leaving only `[ ] DAgger` unchecked in the repository checklist.

## Problem Formulation & Method Architecture

PredActor resolves the tension between hierarchical generator–tracker pipelines (whose kinematic references may violate dynamics/tracker support) and action-only diffusion policies (which lack an explicit future-state trajectory for test-time steering):

1. **Joint Predictive Denoising**: Conditioned on `4` steps of proprioceptive history $\mathbf{o}_{t-\ell+1:t}$ and optional `512-D` MotionCLIP task embedding $\mathbf{z}$, a Transformer decoder (`2` layers, `4` heads, `256-D` hidden size) with interleaved state–action tokens and Diffuse-CLoC asymmetric self-attention (state queries attend only to states; action queries attend causally to both states and actions) jointly denoises `h=20` future steps of states $\hat{\mathbf{s}}^0$ and actions $\hat{\mathbf{a}}^0$ while cross-attending to encoded condition memory $\mathbf{C}$.
2. **Internal States, Direct Actions**: Predicted future states remain strictly internal for guidance; deployment initializes the state stream from Gaussian noise without requiring external full-body state estimation, and only the selected joint action is issued to the PD controller.
3. **Dual Steering (CFG + CG)**:
   - **CFG** mixes conditional and null predictions to strengthen learned text-conditioned behaviors (`stand`, `walk`, `jog`, `run`, `squat down`, `jump up`, `raise hand`, `kick`) and enables continuous semantic interpolation.
   - **CG (Whole-Body Guidance, WBG)** backpropagates differentiable test-time objectives (target `vx`, `vy`, `wz`, pelvis height, or destination tracking) onto predicted states $\hat{\mathbf{s}}^0$ prior to the reverse step (`1` backbone pass per DDIM step; `2` passes total).
4. **Data & Training**: A frozen `RLTracker` teacher executes `152` G1-retargeted ACCAD motions in **Isaac Sim 4.5.0 / Isaac Lab v2.1.0** under observation noise, OU action noise (`sigma=0.2`), and pushes (`7,600` episodes). Trajectories are labeled with BABEL-trained MotionCLIP (`g1-model-xyz-clip`) and trained with joint action, action-difference ($\Delta \mathbf{a}$), and future-state reconstruction losses. Paper Section 3.2 additionally describes DAgger-style isolated teacher trajectory shooting (`𝒟_{j+1}`), which is unshipped in the public repo.
5. **Rolling Onboard Inference**: Uses `2`-step deterministic **NS-DDIM** ($\eta=0$) with a schedule-matched `(K, h)` per-position reuse matrix, linearly interpolating adjacent clean action slots via delay coordinate $u = (n_{\mathrm{obs}}-1) + \delta/\Delta t$, paired with `all-QKV` packing, condition caching, DDIM schedule precomputation, stacked-axis WBG, and LibTorch inference mode.

## Humanoid Physical Grounding

| Aspect | Specification (Literature / Docs) |
| --- | --- |
| **Target Embodiment** | **Unitree G1** (`29` actuated DoFs, `30` rigid bodies; `lab.roboparty.com` states PredActor has **not** been tested or deployed on RoboParty RP1). |
| **Control & Horizon Rates** | `50 Hz` (`20 ms` control period); `h=20` future steps (`0.4 s`). Released Web UI config (`g1prdp_cond_diffuse.yaml` / `PDP051`) uses `5` DDIM steps; Jetson Orin NX deployment profile uses `2`-step NS-DDIM, `FP32`, `use_fk: false`. |
| **Deployable Observation (`96-D` × `4` history)** | `29` joint positions, `29` joint velocities, `3` projected gravity, `3` base angular velocity, `29` previous action, `3` base linear velocity (`+ 512-D` MotionCLIP embedding -> `608-D` condition in `g1_prdp_standard_cond`). |
| **Internal Physical State (`192-D` -> `384-D`)** | `90` local body positions (`30x3`), `90` local body linear velocities (`30x3`), `3` root pos, `3` root rot, `3` root lin vel, `3` root ang vel; mapped via fixed random+identity emphasis projection $E$. |
| **Action Contract** | `29-D` joint-controller commands converted to PD targets; C++ runtime executes Passive–Ready–Running FSM with fall/torque-fault fallback. |
| **Simulators** | **Isaac Sim 4.5.0 / Isaac Lab v2.1.0** (data collection); **MuJoCo** / `unitree_mujoco` (architecture benchmarks, Web UI, sim2sim). |

## Benchmark Numbers & Artifact Inventory (`literature-claim`)

### Simulation Benchmarks (`arXiv:2609.24840v3` Table 2, Calibrated MuJoCo, 3 Seeds)

| Method | Jerk RMS ($10^3\,\text{s}^{-3}$) $\downarrow$ | RTX 4090 Latency (ms, $B=5$) $\downarrow$ | Push Survival (100–500 N) $\uparrow$ | Dest. Arrival ($\le 0.6$ m) $\uparrow$ | Dest. Last Err. (m) $\downarrow$ | Text Survival $\uparrow$ | Text Retrieval $\uparrow$ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **PredActor** | `16.810 ± 1.409` | `1.321 ± 0.011` | `0.511 ± 0.030` | **`0.978 ± 0.038` (`44/45`)** | **`0.605 ± 0.029`** | `0.888 ± 0.068` | **`0.539 ± 0.075`** (`119/135`) |
| **PredActor w/o TextCFG** | **`11.849 ± 0.899`** | `1.310 ± 0.006` | **`0.579 ± 0.012`** | `0.822 ± 0.139` | `0.983 ± 0.301` | N/A | N/A |
| **PredActor w/o state** | `12.448 ± 0.675` | **`1.050 ± 0.004`** | `0.487 ± 0.033` | N/A | N/A | `0.778 ± 0.145` | `0.397 ± 0.023` (`98/135`) |
| **DiffuseLoco w TextCFG** | `15.899 ± 6.870` | `12.141 ± 0.145` | `0.563 ± 0.009` | N/A | N/A | **`0.947 ± 0.047`** | `0.424 ± 0.159` (`126/135`) |
| **CLoC+FK w TextCFG** | `101.682 ± 2.110` | `8.788 ± 0.141` | `0.296 ± 0.020` | `0.333 ± 0.067` | `2.217 ± 0.450` | `0.782 ± 0.033` | `0.416 ± 0.106` (`103/135`) |

### Onboard Jetson Orin NX Timing & Physical Unitree G1 Trials (Tables 3–4)
- **Jetson Orin NX Offline Callback** (`B=1`, `FP32`, `NS-DDIM2`, WBG on, zero actuation): Frozen actor `E_0` achieves **`13.175 ms` p50 / `13.400 ms` p95** (vs `21.461 ms` baseline); complete callback-to-host `E_2` measures **`16.790 ms` p50 / `19.383 ms` p95**, with **`593/600` calls `<= 20 ms`** (`< 1.073e-6` optimization output drift).
- **Physical Unitree G1 Trials** (`5` trials/setting, Table 3): `Stand -> Walk` (`5/5`), `Walk -> Jog` (`5/5`), `Stand -> Squat` (`5/5`), `Squat -> Stand` (`4/5`), `Stand push` (`4/5`), `Walk push` (`4/5`). Outdoor steering demo enables `wz` with `vx`/`vy` disabled.

### Released vs. Unshipped Artifacts
- **Released (`MasterYip/PredActor` & `MasterYip/PredActor_Artifacts`)**: Browser MuJoCo Web UI (`predactor-eval`), IsaacLab v2.1.0 collection & MotionCLIP dyeing scripts, BC training (`train.py`), `PredActor/diffusion_deploy/` C++ LibTorch/SDK2 runtime, `PDP051` checkpoint (`49.2 MB`), `g1-model-xyz-clip` (`542.7 MB`), `RLTracker` teacher (`87.4 MB`), `152` G1 motions (`~87 MB`), and pre-exported deployment bundle.
- **Unshipped**: DAgger interactive aggregation pipeline (`[ ] DAgger` in README); RP1 / non-G1 robot configs or weights; compositional natural-language generalization beyond the 152-motion library; sustained multi-contact skills (climbing/crawling).
