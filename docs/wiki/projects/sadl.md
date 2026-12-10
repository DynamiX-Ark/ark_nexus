---
title: "Project: SADL (Supply And Demand Loss)"
type: project
status: active
confidence: high
evidence_tier: literature-claim
created: 2026-12-10
updated: 2026-12-10
last_verified: 2026-12-10
verified_at: 2026-12-10
sources_read:
  - "https://github.com/Roboparty/SADL (README.md, RESULTS.md at 90214cd)"
  - "https://github.com/zju3dv/SADL (README.md, RESULTS.md, docs/TRAINING.md, NOTICE.md at 45dc31a)"
  - "https://zju3dv.github.io/SADL/"
  - "https://lab.roboparty.com/en/projects/sadl"
  - "https://arxiv.org/abs/2611.21596"
  - "https://arxiv.org/html/2611.21596"
  - "https://github.com/DavidSunok/CLEAR-LeWM (README.md)"
sources_inaccessible:
  - "https://roboparty.com/documents/party-os?doc=sadl&lang=en (missing doc slug; silent HTTP 200 fallback serving Party OS Introduction)"
  - "https://paperswithcode.co/paper/2611.21596#results (linked badge in zju3dv/SADL README; external leaderboard not fetched)"
  - "Image-classification (arXiv:2611.21596 Section 4.6) and ImageNet-100 mainstream SSL (VICReg/BYOL/MoCo v3/SimCLR in zju3dv/SADL README and zju3dv.github.io/SADL) training code (unshipped in zju3dv/SADL world-model repo)"
maturity: "upstream-fork"
supersedes: []
superseded_by: null
repo_refs: {}
sources:
  - "../sources/party-os-sadl.md"
  - "../sources/party-os-catalog-2026.md"
  - "../sources/paper-sadl.md"
related_adrs: []
relations:
  applies_to:
    - "../projects/humanoid-research-tracks.md"
  depends_on:
    - "../concepts/world-models-bptt-and-bfm.md"
  uses:
    - "../comparisons/humanoid-control-architectures-and-paradigms.md"
  validates: []
  contradicts: []
---

# Project: SADL (Supply And Demand Loss)

> [!NOTE] Code Release Status & Evidence Tier
> **Code Release Status (`upstream-fork`)**: Full PyTorch training (`train.py`), evaluation (`evaluate.py`), Hopper/Blackwell GPU operators (`src/kernels/`), and Hugging Face checkpoints/datasets (`DavidSunok/SADL`) for **INTACT** and **LeWM** world models with SADL are publicly released under the MIT license in external upstream **`zju3dv/SADL`** (`45dc31a`, `2026-11-23`). The RoboParty organization fork **`Roboparty/SADL`** (`90214cd`, `2026-11-19`, `fork=True`) trails upstream by `1` commit (`behind=1`, missing the Papers with Code README badge commit). All claims on this page are **`literature-claim`** compiled strictly from official documentation, READMEs, project pages, and `arXiv:2611.21596v1` without inspecting implementation code or running local training/evaluation.

---

## Provenance, Taxonomy & Relationship to DynamiX Ark

- **Paper Receipt**: [Source Paper: SADL (arXiv:2611.21596v1)](../sources/paper-sadl.md).

- **Authors & Institutions**: Junhan Sun (Zhejiang University CAD&CG), Yigui Feng, Mingzhe Liu, Haoyan Xu, Lei Ye, Ziqi Han (RoboParty Lab), Hanru Bai, Yanzhao Zhang (Alibaba Group), Hao Zhao (RoboParty Lab; Tsinghua AIR, corresponding), and Guofeng Zhang (Zhejiang University CAD&CG; InSpatio, corresponding) (`arXiv:2611.21596v1`, `2026-11-16`).
- **Repository Ownership & Lineage**:
  - **External active upstream**: `https://github.com/zju3dv/SADL` (`fork=False`, `106` stars, MIT License, `HEAD` `45dc31a` on `2026-11-23`).
  - **RoboParty fork**: `https://github.com/Roboparty/SADL` (`fork=True`, `parent=zju3dv/SADL`, `0` stars, MIT License, `HEAD` `90214cd` on `2026-11-19`, `behind=1` vs. `zju3dv:main`). Note `Party_OS` (`update_stars.py`) sums stars across both repositories.
  - **Upstream dependencies**: Derives world-model and evaluation modules from `LeWM` (`lucas-maes/le-wm`), `stable-worldmodel` (`galilai-group/stable-worldmodel`), and `INTACT` (`zju3dv/INTACT-JEPA`), preserving `third_party/LeWM-MIT-LICENSE.txt`.
- **Party OS & Portal Placement**:
  - `lab.roboparty.com/en/projects/sadl`: **System 1** (`System1`, dated `2026-11-16`).
  - `Party_OS/README.md`: **Representation Learning** (`Anti-collapse loss · SADL · NEW`).
  - `roboparty.com/documents/party-os`: **Missing** (`?doc=sadl` silently returns HTTP `200` serving `Party OS Introduction`, as the docs portal snapshot predates SADL).
- **Relationship to DynamiX Ark**: Tracked in [Broader DynamiX Ark Humanoid Research Tracks](humanoid-research-tracks.md) under **Representation Learning & World Models** as an upstream reference fork for preventing representation collapse. There is no local Ark Nexus checkout, no integration with [MimicPortal](mimic-portal.md), and no Lumo/G1/RP1 experiment.

> [!WARNING] Cross-Source Mismatch: `docs/TRAINING.md` vs. `arXiv:2611.21596v1` Table 7 `SIGReg` Weight
> `zju3dv/SADL/docs/TRAINING.md` specifies `SIGReg 0.015, SADL 0.01` for `src/protocol.py`, whereas `arXiv:2611.21596v1` Table 7 and Appendix J list `SIGReg lambda_D = 0.03` (and Table 5 lists `0.0114` / `0.0117` under normalized `lambda_D` scaling). Treat `TRAINING.md` vs. paper table values as separate protocol presets until verified locally.

---

## Problem Formulation & Method Architecture

In Joint-Embedding Predictive Architectures (`H = E_\theta(X) \in \mathbb{R}^{N \times d_H}` and projector endpoint `Z = P_\phi(H) \in \mathbb{R}^{N \times d_Z}`), applying a Demand Regularizer $\mathcal{D}(Z)$ after the projector does not by itself prevent encoder collapse:

1. **Diagnosed Blind Spot (BatchNorm Null Space)**: At initialization, $H$ is dominated by a component shared across inputs (sample variation carries `~0.01%` of energy). A BatchNorm projector subtracts the batch mean, placing uniform shifts $\mathbf{1}c^\top$ in the null space of the projector Jacobian $J_P(H)$ (`~10^-13` Jacobian–vector product). Consequently, $\mathcal{D}(Z)$ and $\mathcal{L}_{\mathrm{task}}$ receive near-zero gradient along that direction (`~10^-10` and `~10^-9`), allowing sample differences in $H$ to collapse while $Z$ still looks well-constrained.
2. **Capacity Measurement Functions**:
   - **Excitation** $F_{\mathrm{exc}}(U) = \frac{\log\det(I + \gamma \Sigma_U / e_U)}{m_U \log(1 + \gamma d_U / m_U)}$ ($e_U = \max\{\|U\|_F^2 / (N d_U), \epsilon\}$): Normalizes centered covariance by uncentered total energy so both dominant shared means and spectral collapse lower the score.
   - **Transmission** $F_{\mathrm{tr}}(H, Z) = \frac{\log\det(I + \gamma K^\top K)}{m \log(1 + \gamma)}$ via regularized canonical correlations $K = A_H^{-1/2} \Sigma_{HZ} A_Z^{-1/2}$ ($A_U = \Sigma_U + \rho \tau_U I$): Measures how much sample variation in $H$ reaches $Z$.
   - **Regularizer Readout** $F_{\mathrm{reg}}(Z) = \operatorname{clip}(1 - \mathcal{D}(Z)/\mathcal{D}(0), 0, 1)$.
3. **One-Sided Supply And Demand Loss (`SADL`)**:
   $$q = \sqrt{q_{\mathrm{reg}}\,q_{\mathrm{exc}}}, \qquad k = \min\{k_{\mathrm{exc}},\,k_{\mathrm{tr}}\}, \qquad \mathcal{S}\bigl(H,\operatorname{sg}(Z)\bigr) = \left[\log\frac{q + \epsilon}{k + \epsilon}\right]_+^2$$
   $$\mathcal{L} = \mathcal{L}_{\mathrm{task}} + \lambda_D\,\mathcal{D}(Z) + \lambda_S\,\mathcal{S}\bigl(H,\operatorname{sg}(Z)\bigr)$$
   where $q_{\mathrm{reg}} = F_{\mathrm{reg}}(\operatorname{sg}(Z))$, $q_{\mathrm{exc}} = F_{\mathrm{exc}}(\operatorname{sg}(Z))$, $k_{\mathrm{exc}} = F_{\mathrm{exc}}(H)$, and $k_{\mathrm{tr}} = F_{\mathrm{tr}}(H, \operatorname{sg}(Z))$. The penalty is identically zero once $k \ge q$, adds **no auxiliary networks**, **no extra trainable parameters**, and **no inference-time architecture changes** ($\alpha=0.5$, $\gamma=9$, $\rho=10^{-3}$, $\epsilon=10^{-6}$, $\lambda_S=0.01$).
4. **Shared-BatchNorm World-Model Implementation (`zju3dv/SADL/docs/TRAINING.md`)**:
   - Uses `ViT-Tiny/14` (`224x224` RGB, CLS token, `192`-d), `192-2048-192` MLP projector with a single synchronized BatchNorm population across a global batch of `256` 8-frame windows (`64` per task across `4` tasks on `4` GPUs; `history=3`, `frameskip=5`), and a shared Transformer core/actor (`BF16` autocast, `FP32` capacity statistics, AdamW `lr=5e-4`, `1` epoch = `22,782` steps multi-task).

---

## Humanoid Physical Grounding

- **Humanoid Embodiment Status**: **None (`literature-claim` gap)**. SADL has **zero** evaluations on humanoid embodiments (`Unitree G1`, `RoboParty RP1`, `RPO`, `Dobot Lumo`, or `SMPL-X`) and reports **no real-robot hardware experiments**.
- **Evaluated Domains**:
  - **Visual Control (4 LeWM tasks)**: `PushT` (Pymunk), `Cube` (OGBench), `Reacher` (DMC), and `TwoRoom` (2D navigation). Evaluation follows the LeWM / INTACT protocol: `224x224` RGB observations, goal `25` primitive steps ahead, max `50` actions, planning/replanning horizon $T_H = R_H = 5$, causal 5-action history (`Direct` or `Guarded A 128x3` for INTACT; `Pure-CEM 300x30` for LeWM), FP32 batch size `1` on RTX 4090.
  - **Image Classification (`arXiv:2611.21596` Section 4.6 & Appendix H)**: Four image-classification datasets (`ImageNet-LT`, `Galaxy10`, `CIFAR-10`, `Imagenette`).
  - **Mainstream SSL (`zju3dv/SADL` `README.md`, `zju3dv.github.io/SADL/`, `lab.roboparty.com/en/projects/sadl`)**: Four SSL baselines on `ImageNet-100` (`VICReg`, `BYOL`, `MoCo v3`, `SimCLR` with `ViT-S/16`; not included in `arXiv:2611.21596v1`).

---

## Benchmarks & Released vs. Unshipped Artifacts

### Collapse Prevention & Representation Diagnostics (`arXiv:2611.21596` Table 1, Epoch 1, 4-Task SIGReg)

| Model & Setting | Official SR (%) | Seed Outcomes (`N/O/D/C`) | $f_H$ (Sample Var. Share) | $\operatorname{erank}(H)$ | $L_{\mathrm{pred}}$ |
| --- | ---: | --- | ---: | ---: | ---: |
| **LeWM** (`Flash, D-only`, 10 seeds) | `31.9 ± 5.7` | `0/0/5/5` (`50%` collapse) | `0.033` | `14.5` | `0.995` |
| **LeWM** (`Flash, + SADL`, 10 seeds) | **`65.0 ± 3.5`** | **`10/0/0/0`** (`0%` collapse) | **`0.986`** | **`52.7`** (`3.6x`) | **`0.017`** |
| **INTACT** (`Flash, D-only`, 3 seeds) | `45.8 ± 2.6` | `0/0/2/1` | `0.046` | `14.8` | `1.007` |
| **INTACT** (`Flash, + SADL`, 3 seeds) | **`95.4 ± 0.2`** | **`3/0/0/0`** | **`0.983`** | **`52.5`** | **`0.017`** |

- **Headline Multi-Task & Multi-Regularizer Results (`arXiv:2611.21596` Tables 4–5)**: Across single-task and 4-task runs, SADL cuts 10-seed collapse from `50%` to `0%`, raises epoch-1 encoder effective rank by `3.4–6.4x`, and reduces latent prediction loss to `1/20–1/303` of baseline. Across `8` Demand Regularizers (including non-Gaussian `VIC moments`, `Sphere`, `Student-t5`, `GMM-Ring`), `INTACT + SADL` achieves `95.03–95.81%` Official Direct SR on `7/8` regularizers (`92.33%` on `Student-t5`), and `LeWM + SADL` `Pure-CEM` reaches `62.81–75.33%` (up from `23.81–47.69%`).
- **Collapsed Checkpoint Rescue (`lambda_S = 0.01`, 1 extra epoch)**: `INTACT` seed `42` recovers from `18.9% -> 68.3%` (replicated `23.1% -> 69.1%`), `INTACT` seed `3072` from `24.4% -> 53.9%` (`+29.5` pts), and `LeWM` seed `21` (epoch `2 -> 4`) from `25.3% -> 46.9%` (`+21.7` pts).

### Released Shared-BatchNorm Checkpoints (`zju3dv/SADL/RESULTS.md` & `DavidSunok/CLEAR-LeWM`)

| Model & Training | Protocol / Planner | PushT | Cube | Reacher | TwoRoom | Macro SR |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| **INTACT 4-task** (`3072–3074`) | Official / `Direct` | `85.67 ± 0.88` | `100.00 ± 0.00` | `93.44 ± 1.71` | `100.00 ± 0.00` | **`94.78 ± 0.35`** |
| **INTACT 4-task** (`3072–3074`) | Official / `Guarded A` | `88.11 ± 0.77` | `99.56 ± 0.38` | `93.11 ± 0.69` | `99.78 ± 0.38` | **`95.14 ± 0.34`** |
| **INTACT 1-task** (`3072–3074`) | Official / `Direct` | `85.11 ± 0.38` | `100.00 ± 0.00` | `94.89 ± 2.04` | `99.67 ± 0.58` | `94.92 ± 0.52` |
| **INTACT 1-task** (`3072–3074`) | Official / `Guarded A` | `89.78 ± 0.19` | `99.56 ± 0.19` | `93.67 ± 3.18` | `99.33 ± 0.88` | `95.58 ± 0.85` |
| **LeWM 4-task / 1-task** | Official / `Pure CEM` | `64.67` / `83.11` | `59.56` / `58.89` | `46.67` / `81.00` | `94.44` / `91.33` | `66.33` / `78.58` |
| **SADL+INTACT 1-task E1** (`CLEAR v1.0.0`) | Moderate / `Direct` | `86.44` | `100.00` | `97.33` | `99.11` | **`95.72 ± 0.67`** |
| **SADL+INTACT 1-task E1** (`CLEAR v1.0.0`) | Strict / `Direct` | `76.00` | `86.44` | `98.44` | `95.22` | **`89.03 ± 0.63`** |
| **SADL+INTACT Joint E1** (`CLEAR v1.0.0`) | Moderate / `Direct` | `86.00` | `100.00` | `96.33` | `99.33` | **`95.42 ± 0.46`** |
| **SADL+INTACT Joint E1** (`CLEAR v1.0.0`) | Strict / `Direct` | `73.89` | `86.33` | `98.11` | `95.33` | **`88.42 ± 0.98`** |

- **Image Classification (`arXiv:2611.21596` §4.6)**: On Imagenette, SADL gains `+8.91` points at epoch `20` and matches final baseline accuracy with `23%` fewer updates (`23.2k -> 17.8k`); on ImageNet-LT it reaches `90%` of baseline accuracy with `10%` fewer updates (`34.8k -> 31.2k`).
- **Mainstream SSL (`zju3dv/SADL` `README.md` & `zju3dv.github.io/SADL/`)**: Under `4x` LR without warmup on `ImageNet-100` (`ViT-S/16`), SADL improves `VICReg` online linear accuracy by `+8.4` points (`52.0% -> 60.4%`) and `BYOL` by `+4.9` points (`48.6% -> 53.5%`).

### Released vs. Unshipped Artifacts

- **Shipped (`zju3dv/SADL` + HF `DavidSunok/SADL`)**: World-model training (`train.py`), evaluation (`evaluate.py`), GPU kernels (`src/kernels/`), `docs/TRAINING.md`, `RESULTS.md`, and Hugging Face checkpoints + 4 HDF5 datasets (`datasets/*.h5`).
- **Unshipped / Missing**: Image-classification and mainstream SSL training code (`ImageNet-LT`, `Galaxy10`, `CIFAR-10`, `Imagenette`, `VICReg`/`BYOL`/`MoCo v3`/`SimCLR`) is absent from `zju3dv/SADL`; `roboparty.com/documents/party-os?doc=sadl` is missing; no humanoid embodiment adapters or hardware runs exist.
