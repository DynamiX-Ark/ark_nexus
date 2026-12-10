---
title: "Project: INTACT (INTACT-JEPA)"
type: project
status: active
confidence: high
evidence_tier: literature-claim
created: 2026-12-10
updated: 2026-12-10
last_verified: 2026-12-10
verified_at: 2026-12-10
sources_read:
  - "https://github.com/Roboparty/INTACT-JEPA (README.md, docs/METHOD.md, docs/RESULTS.md, docs/RELEASE.md, NOTICE.md at 4da43ff)"
  - "https://github.com/zju3dv/INTACT-JEPA (README.md, docs/METHOD.md, docs/RESULTS.md, NOTICE.md at f090746)"
  - "https://zju3dv.github.io/INTACT-JEPA/"
  - "https://roboparty.com/documents/party-os?doc=intact&lang=en"
  - "https://lab.roboparty.com/en/projects/intact"
  - "https://arxiv.org/abs/2607.26056"
  - "https://arxiv.org/html/2607.26056"
  - "https://github.com/DavidSunok/CLEAR-LeWM (README.md)"
sources_inaccessible:
  - "https://api.github.com/repos/Roboparty/INTACT-JEPA/compare/zju3dv:main...Roboparty:main (HTTP 404: No common ancestor between zju3dv:main and Roboparty:main)"
  - "Unshipped ClickBell AgileX Piper simulation dataset, training scripts, and real-robot deployment code (absent from zju3dv/INTACT-JEPA and Roboparty/INTACT-JEPA)"
  - "Companion config.json files inside Hugging Face INTACT-JEPA/INTACT/INTACT/ single-task E1 archives (documented as omitted, blocking direct scripts/eval.sh runs)"
maturity: "upstream-fork"
supersedes: []
superseded_by: null
repo_refs: {}
sources:
  - "../sources/party-os-intact-jepa.md"
  - "../sources/party-os-catalog-2026.md"
  - "../sources/paper-intact-jepa.md"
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

# Project: INTACT (INTACT-JEPA)

> [!NOTE] Code Release Status & Evidence Tier
> **Code Release Status (`upstream-fork`)**: Full PyTorch training, evaluation (`Direct`, `Guarded A`, `Pure CEM`), frozen `paper_runtime/`, and `CLEAR-LeWM` adapter code are publicly released in external upstream **`zju3dv/INTACT-JEPA`** (`f090746`, MIT), with Hugging Face checkpoints at `INTACT-JEPA/INTACT`. The RoboParty organization fork **`Roboparty/INTACT-JEPA`** (`4da43ff`, `fork=True`) is frozen at the `2026-07-30` pre-release preview (`Code-Coming_Soon`) and has diverged with no common ancestor relative to `zju3dv:main`. All claims on this page are **`literature-claim`** compiled strictly from official documentation, READMEs, project pages, and `arXiv:2607.26056v2` without inspecting implementation code or running local simulations.

---

## Provenance, Taxonomy & Relationship to DynamiX Ark

- **Paper Receipt**: [Source Paper: INTACT (arXiv:2607.26056v2)](../sources/paper-intact-jepa.md).

- **Authors & Institutions**: Junhan Sun (Zhejiang University CAD&CG; RoboParty Lab), Hao Zhao (Tsinghua AIR; RoboParty Lab, corresponding), Guofeng Zhang (Zhejiang University CAD&CG; InSpatio; RoboParty Lab, corresponding), and 17 co-authors on `arXiv:2607.26056v2` (`2026-12-03`; `v1` `2026-07-28`).
- **Repository Ownership & Lineage**:
  - **External active upstream**: `https://github.com/zju3dv/INTACT-JEPA` (`fork=False`, `269` stars, MIT License, `HEAD` `f090746` on `2026-12-01`).
  - **RoboParty fork**: `https://github.com/Roboparty/INTACT-JEPA` (`fork=True`, `parent=zju3dv/INTACT-JEPA`, `17` stars, MIT License, `HEAD` `4da43ff` on `2026-07-30`). Note `Party_OS` (`update_stars.py`) counts stars across both repositories.
  - **Upstream dependencies**: Built on `LeWM` (`lucas-maes/le-wm`, MIT preserved in `third_party/LeWM-MIT-LICENSE.txt`) and `stable-worldmodel` (`galilai-group/stable-worldmodel`), and evaluated on both the Official LeWM protocol and the independent `CLEAR-LeWM` evaluator (`DavidSunok/CLEAR-LeWM`, MIT).
- **Party OS & Roadmap Classification**:
  - `lab.roboparty.com/en/projects/intact`: **System 1** (`System1`).
  - `Party_OS/README.md`: **Whole-Body Manipulation Infra** (`JEPA world model`).
  - `roboparty.com/documents/party-os?doc=introduction`: **Direction ③ Whole-Body Manipulation Infrastructure** (`Manipulation · World Model`).
- **Relationship to DynamiX Ark**: Listed in [Broader DynamiX Ark Humanoid Research Tracks](humanoid-research-tracks.md) under **Representation Learning & World Models** as an upstream reference fork for predictive world modeling from goal/action intent. There is no local Ark Nexus checkout, no Lumo/G1/RP1 adapter, and no local `sim-validated` run.

> [!WARNING] Cross-Source Mismatch: `Roboparty/INTACT-JEPA` & Lab Page (`v1`) vs. `zju3dv/INTACT-JEPA` & Docs Portal (`v2`)
> `Roboparty/INTACT-JEPA` (`4da43ff`) and `lab.roboparty.com/en/projects/intact` still report the pre-fix `v1` preview metrics (`95.33%` Direct, `96.86%` Guarded A, `89.39%` Shared E5 Direct, `2.9–5.5 ms` latency) and show code as `Coming Soon`. By contrast, `zju3dv/INTACT-JEPA`, `zju3dv.github.io/INTACT-JEPA/`, `roboparty.com/documents/party-os?doc=intact&lang=en` (`2026-10-20`), and `arXiv:2607.26056v2` (`2026-12-03`) incorporate the `2026-09-14` causal previous-action evaluation fix (`95.61%` Direct, `96.58%` Guarded A, `91.22%` Shared E5 Direct, `3.9–4.8 ms` latency), full open-source code, and the `2026-12-01` SADL training link. Additionally, `zju3dv/INTACT-JEPA` maintains two distinct Actor formats: the current `4`-slot root runtime (`scripts/train.sh`, `scripts/eval.sh`) vs. the frozen `5`-slot `paper_runtime/` for the `72` E5 paper checkpoints.

---

## Problem Formulation & Method Architecture

Conventional latent world models learn a forward predictor $F_\phi(z_t, a_t) \approx z_{t+1}$, forcing deployment to invert $F_\phi$ via expensive online trajectory search (e.g., `CEM 300x30 = 9,000` candidate sequences, ~`1.48–1.65 s` per solve). **INTACT** (**IN**tent-To-**ACT**ion) trains a single conditional action-law operator $G_\eta$ end to end with the JEPA world model from reward-free, action-labeled offline trajectories so deployment maps current and goal observations to actions without search.

### Core Mechanism (`zju3dv/INTACT-JEPA/docs/METHOD.md` & `arXiv:2607.26056v2`)

1. **Isomorphic Four-Slot Input Grammar**: Both local physical transitions and future goal intents pass through the exact same parameter-shared operator $G_\eta$ over $x_s(m) = [z_s;\, m;\, z_s \odot m;\, A_\omega(a_s^-)]$, outputting a diagonal Gaussian action law $p_\eta(a_s \mid z_s, m, a_s^-) = \mathcal{N}(\mu_s(m), \operatorname{diag}(\sigma_s^2(m)))$ with $\log\sigma \in [-5, 2]$:
   - **Local (physical) intent**: $m_s^{\mathrm{local}} = z_{s+1} - z_s$ (gradients attached to both $z_s$ and $z_{s+1}$ to ground physical reachability).
   - **Goal intent**: $m_s^{\mathrm{goal}} = \operatorname{sg}(z_g) - z_s$ (stop-gradient on terminal goal $z_g$; gradients update $z_s$, action embedder $A_\omega$, and $G_\eta$).
2. **Conditional Action Quotient (No Endpoint-Matching Loss)**: INTACT applies **no** pointwise $\lVert m_s^{\mathrm{goal}} - m_s^{\mathrm{local}} \rVert_2$ loss and imposes no globally linear latent dynamics. Instead, supervising both calls against the same demonstrated 5-step action chunk $a_s$ ($B=5$) across all `7` transitions of each `8`-frame clip (`7/7` protocol) aligns intents via the expert action law they induce ($y \sim_z y' \iff p_E^\star(\cdot \mid z, y) = p_E^\star(\cdot \mid z, y')$).
3. **Training Objective**:
   $$\mathcal{L} = 1.0\,\mathcal{L}_{\mathrm{forward}} + \lambda_{\mathrm{sig}}\,\mathcal{L}_{\mathrm{SIGReg}} + 0.10\,\mathcal{L}_{\mathrm{NLL}}^{\mathrm{local}} + 0.05\,\mathcal{L}_{\mathrm{NLL}}^{\mathrm{goal}}$$
   with $\lambda_{\mathrm{sig}} = 0.02$ for single-task `E1` and $0.03$ for shared-encoder `E5` (AdamW, `lr = 5e-4`, weight decay `1e-3`, batch size `256` per task, Math SDPA).
4. **Network Backbone (`18.03M` backbone + `2.91M` action operator)**:
   - **Encoder**: `ViT-Tiny/14` (`224x224` RGB, trained from scratch).
   - **Projector**: 2-layer MLP (hidden `2048`, BatchNorm, latent dimension $d=192$).
   - **Forward Predictor**: 6-layer causal Transformer (`16` heads, head dim `64`, MLP `2048`, dropout `0.1`, history $N=3$).
   - **Action Operator**: 3-layer MLP (width `1024`, LayerNorm, GELU).
   - **Shared-Encoder `E5` Variant**: Shares one ViT encoder and projector across all 4 tasks via cross-GPU gradient averaging while keeping task-specific Forward Predictors, action embedders, prediction projectors, and action operators.
5. **Deployment Modes ($H=5$ blocks, $R_{\mathrm{exec}}=5$ blocks before replanning)**:
   - **Direct (`0` candidates)**: Predicts chunk $\bar{a}_0 = \mu_\eta(z_t, z_g - z_t, a_t^-)$ before any Forward call, rolls out $\tilde{z}_{k+1} = F_\phi(\cdot)$ recurrently for $H=5$ blocks, executes the chunk, re-encodes the real observation, and replans.
   - **Guarded A (`128x3 = 384` candidates)**: Runs local raw-action CEM ($\sigma_0 = 0.25$, top-$k$ `16`) centered on the Direct plan.
   - **Pure CEM / Actor-on CEM (`300x30 = 9,000` candidates)**: Broad-search ablations.

---

## Humanoid Physical Grounding

- **Humanoid Embodiment Status**: **None (`literature-claim` gap)**. INTACT has **zero** evaluations on humanoid platforms (`Unitree G1`, `RoboParty RP1`, `RPO`, `Dobot Lumo`, or `SMPL-X`). No humanoid DoF counts, joint orders, PD actuator models, or control Hz are present in the paper or repository.
- **Simulated Visual-Control Environments** (4 Official LeWM / `stable-worldmodel` benchmarks):
  - `PushT` (2D planar pushing, Pymunk), `Cube` (OGBench `cube_single_expert.h5`, tabletop block manipulation), `Reacher` (DeepMind Control Suite 2-DoF planar arm), and `TwoRoom` (2D continuous navigation).
  - **Observation / Action Contract**: `224x224` RGB current and fixed goal images (`z_t`, `z_g`) plus causal 5-step preceding primitive action history (`rows[t-5:t]`, raw-zero padded only before episode start); simulator state is never fed to the controller. Each action chunk outputs $B=5$ primitive environment steps (goal `25` steps ahead, evaluation budget `50` steps).
- **Hardware Demo Claim (`arXiv:2607.26056v2`, Section IV-F — Non-Humanoid)**:
  - **Platform**: **AgileX Piper dual-arm manipulator** (`ClickBell` visual bell-pressing in unseen real scenes), trained on `16,000` simulated episodes (matching LeWM Cube budget) and deployed zero-shot without real-world fine-tuning.
  - **Inference & Reported Result**: `15–16 ms` planner-side inference on an NVIDIA RTX 5060; achieves `11/20` silver bell (`55%`) and `13/20` blue bell (`65%`) = **`24/40` (`60%`)** overall vs. near zero for LeWM. *(Paper claim on a fixed-base dual-arm robot, not a humanoid and not locally verified.)*

---

## Benchmarks & Released vs. Unshipped Artifacts

### Reported Simulation Benchmarks (`arXiv:2607.26056v2` & `zju3dv/INTACT-JEPA/docs/RESULTS.md`)

All values below are success rates (`%`, mean $\pm$ SD across 3 training seeds $\times$ 3 eval seeds `{0,1,42}` $\times$ 100 episodes on RTX 4090 under the corrected v2 protocol).

| Setting & Model | Inference | Candidates | Latency (ms) | PushT | Cube | Reacher | TwoRoom | Macro SR |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **Task-Specific E1** (seeds `3072–3074`) | `Direct` | `0` | `3.9–4.8` | `87.44 ± 1.26` | `100.00 ± 0.00` | `97.33 ± 0.00` | `97.67 ± 1.20` | **`95.61 ± 0.59`** |
| **Task-Specific E1** (seeds `3072–3074`) | `Guarded A` (`128x3`) | `384` | `203` | `91.56 ± 0.69` | `99.67 ± 0.33` | `97.56 ± 0.51` | `97.56 ± 1.26` | **`96.58 ± 0.44`** |
| **Task-Specific E1** (seeds `3072–3074`) | `Actor-on CEM` (`300x30`) | `9,000` | `1,480` | `93.89 ± 1.58` | `97.67 ± 0.67` | `88.89 ± 1.71` | `98.00 ± 1.45` | `94.61 ± 0.82` |
| **Task-Specific E1** (actor-disabled) | `Pure CEM` (`300x30`) | `9,000` | `1,650` | `88.44 ± 1.17` | `68.44 ± 0.77` | `83.67 ± 0.67` | `82.89 ± 0.84` | `80.86 ± 0.51` |
| **History-Free E1 Ablation** (`0,42,3072`) | `Direct` | `0` | — | `85.33 ± 0.58` | `99.44 ± 0.38` | `93.44 ± 0.38` | `98.78 ± 0.69` | `94.25 ± 0.08` |
| **Shared-Encoder E5** (Goal INTACT) | `Direct` | `0` | — | `86.11 ± 0.96` | `100.00 ± 0.00` | `97.22 ± 0.84` | `81.56 ± 3.67` | **`91.22 ± 0.51`** |
| **Shared-Encoder E5** (Goal INTACT) | `Guarded A` (`128x3`) | `384` | — | `85.44 ± 2.78` | `99.22 ± 0.38` | `97.00 ± 0.88` | `80.44 ± 3.36` | `90.53 ± 0.32` |
| **Shared-Encoder E5** (Goal INTACT) | `Pure CEM` (`300x30`) | `9,000` | — | `78.11 ± 1.17` | `70.33 ± 3.00` | `80.33 ± 2.03` | `51.56 ± 4.53` | `70.08 ± 1.13` |
| **Shared-Encoder E5** (Goal-intent only) | `Direct` | `0` | — | `81.78 ± 0.96` | `100.00 ± 0.00` | `88.67 ± 0.33` | `69.22 ± 7.04` | `84.92 ± 1.86` |
| **Shared-Encoder E5** (Local-intent only) | `Direct` | `0` | — | `36.11 ± 0.19` | `67.56 ± 4.03` | `90.56 ± 1.35` | `78.56 ± 6.68` | `68.19 ± 0.67` |
| **Shared-Encoder E5** (Matched LeWM) | `Pure CEM` (`300x30`) | `9,000` | — | `74.56 ± 3.67` | `67.33 ± 1.86` | `83.11 ± 0.96` | `39.67 ± 8.39` | `66.17 ± 2.67` |

- **CLEAR-LeWM v0.9 Moderate (Task-Specific E1 Direct)**: PushT `88.33%`, Cube `100.00%`, Reacher `98.11%`, TwoRoom `95.44%` (vs. Official LeWM `85.33 / 50.33 / 79.67 / 83.67%`).
- **Representation Diagnostics (15 E1–E5 checkpoints)**: Linear CKA correlates with Direct SR at `r = 0.988`, pointwise action $R^2$ at `r = 0.983`, 15-NN overlap at `r = 0.968`, and `SRS` at `r = 0.940`.

### Released vs. Unshipped Artifacts

- **Shipped (`zju3dv/INTACT-JEPA` + HF `INTACT-JEPA/INTACT`)**:
  - Training/evaluation scripts (`scripts/train.sh`, `scripts/train_multitask.sh`, `scripts/eval.sh`, `clear_eval.py`) and frozen `paper_runtime/`.
  - Hugging Face `INTACT/` (single-task E1 weights for seeds `0, 42, 3072` — note `roboparty.com` docs warn these archives omit `config.json` needed by `scripts/eval.sh`), `INTACT-unified/` (`paper-e5-goal-v1`, `72` E5 checkpoints + SHA-256 manifests), and `INTACT-no-previous-action/` (no eval script).
- **Unshipped / Missing**:
  - `Roboparty/INTACT-JEPA` contains only preview documentation and media (`docs/RELEASE.md`), with no training/eval code or checkpoints.
  - AgileX Piper `ClickBell` simulation dataset, training configs, and real-robot deployment stack are not published.
  - No humanoid embodiment wrappers, checkpoints, or deployment pipelines exist.
