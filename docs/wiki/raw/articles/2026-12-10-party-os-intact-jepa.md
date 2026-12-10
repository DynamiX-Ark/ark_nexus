# Raw Study Receipt: INTACT (INTACT-JEPA)

- **Title**: INTACT: Isomorphic Intent-to-Action Learning for Search-Free World Models
- **Authors**: Junhan Sun (ZJU CAD&CG; RoboParty Lab), Qizhao Geng, Jiawei Du, Haoyan Xu, Yuchen Wang, Mingzhe Liu, Qiaozhi Wang, Guangxin Yang, Zengxiang Huang, Haoyang Luo, Jianjie Chen, Haifeng Zhang, Zhengdong Hong, Jingjing Wang, Yuke Zhu, Yigui Feng, Zhexiong Wang, Fanrong Dong, Hao Zhao (Tsinghua AIR; RoboParty Lab, corresponding), Guofeng Zhang (ZJU CAD&CG; InSpatio; RoboParty Lab, corresponding)
- **Retrieved**: `2026-12-10`
- **Sources Inspected (`literature-claim`)**:
  - Upstream active repo: `https://github.com/zju3dv/INTACT-JEPA` (`README.md`, `docs/METHOD.md`, `docs/RESULTS.md`, `NOTICE.md`; `HEAD` `f090746`, `2026-12-01`)
  - RoboParty fork: `https://github.com/Roboparty/INTACT-JEPA` (`README.md`, `docs/METHOD.md`, `docs/RESULTS.md`, `docs/RELEASE.md`, `NOTICE.md`; `HEAD` `4da43ff`, `2026-07-30`, `fork=True`)
  - Official project page: `https://zju3dv.github.io/INTACT-JEPA/`
  - RoboParty Docs user guide: `https://roboparty.com/documents/party-os?doc=intact&lang=en`
  - RoboParty Lab project page: `https://lab.roboparty.com/en/projects/intact`
  - Paper preprint: `https://arxiv.org/abs/2607.26056` and `https://arxiv.org/html/2607.26056` (`arXiv:2607.26056v2`, `2026-12-03`; `v1` `2026-07-28`)
  - Evaluator reference: `https://github.com/DavidSunok/CLEAR-LeWM` (`README.md`, `v1.0.0`, `2026-12-04`)

---

## 1. Repository Provenance & Cross-Source Divergence

- **`zju3dv/INTACT-JEPA`** (`fork=False`, `269` stars, MIT License): Canonical active upstream repository. Contains full training/evaluation code (`scripts/train.sh`, `scripts/train_multitask.sh`, `scripts/eval.sh`, `clear_eval.py`), frozen `paper_runtime/`, `docs/METHOD.md`, `docs/RESULTS.md`, and links to Hugging Face `INTACT-JEPA/INTACT`.
  - Release timeline (`zju3dv/INTACT-JEPA/README.md`):
    - `2026-07-28`: `v1` paper (`arXiv:2607.26056`), project page, and film.
    - `2026-08-06`: Open-sourced training and evaluation code, single-task and shared-encoder configs, reproducibility tools.
    - `2026-09-14`: Fixed duplicate previous-action insertion during actor-backed evaluation (`95.61 ± 0.59%` Direct macro SR, `96.58 ± 0.44%` Guarded A); released `INTACT-no-previous-action` ablation checkpoints.
    - `2026-12-01` (`f090746`): Added SADL integration note pointing to `zju3dv/SADL` (`28.2% -> 95.6%` Epoch 1 Direct SR with SIGReg + SADL).
    - `2026-12-03`: `arXiv:2607.26056v2` (15 pages, 8 figures; expanded author list, corrected evaluation, and AgileX Piper real-robot transfer).
- **`Roboparty/INTACT-JEPA`** (`fork=True`, `parent=zju3dv/INTACT-JEPA`, `17` stars, MIT License, `HEAD` `4da43ff`, `2026-07-30`):
  - GitHub compare API (`repos/Roboparty/INTACT-JEPA/compare/zju3dv:main...Roboparty:main`) returns `404: No common ancestor between zju3dv:main and Roboparty:main`.
  - Frozen at the `2026-07-30` "public research preview" (`Code-Coming_Soon`, `Models-Coming_Soon`, `docs/RELEASE.md`), reporting the pre-fix `v1` numbers (`95.33 ± 0.58%` Direct, `96.86 ± 0.38%` Guarded A, `89.39 ± 0.77%` Shared E5 Direct, `2.9–5.5 ms` latency).
- **Web Portal Alignment**:
  - `lab.roboparty.com/en/projects/intact` (`System1`) links `Roboparty/INTACT-JEPA` and displays the `v1` numbers (`95.33%`, `96.86%`, `89.39%`, `2.9–5.5 ms`).
  - `roboparty.com/documents/party-os?doc=intact&lang=en` (user guide added `2026-10-20`, listed under `③ Manipulation · World Model`) documents `zju3dv/INTACT-JEPA` and reports the `v2` corrected numbers (`95.61%`, `96.58%`, `91.22%`, `3.9–4.8 ms`), explicitly documenting both root runtime (`4`-slot Actor) and `paper_runtime/` (`5`-slot Actor).
- **Upstream Ecosystem & Licensing**:
  - MIT License (`Roboparty/INTACT-JEPA` and `zju3dv/INTACT-JEPA`). Builds on `LeWM` (`lucas-maes/le-wm`, MIT preserved in `third_party/LeWM-MIT-LICENSE.txt`), `stable-worldmodel` (`galilai-group/stable-worldmodel`), and `CLEAR-LeWM` (`DavidSunok/CLEAR-LeWM`, MIT).

---

## 2. Method Architecture & Problem Formulation

- **Motivation**: Forward JEPA world models (`F_phi(z_t, a_t) -> z_{t+1}`) answer "what happens if I execute `a_t`?", forcing deployment to numerically invert `F_phi` via broad online search (e.g., `CEM 300x30 = 9,000` sequences, ~1.48–1.65 s). INTACT learns a conditional action-law interface `G_eta` jointly with the world model so deployment maps `(z_t, z_g)` to an action chunk directly.
- **Four-Slot Input Grammar & Two Intent Instances**:
  - `x_s(m) = [z_s; m; z_s ⊙ m; A_omega(a_s^-)]`, producing diagonal Gaussian `p_eta(a_s | z_s, m, a_s^-) = N(mu_s(m), diag(sigma_s^2(m)))`, `log sigma in [-5, 2]`.
  - **Local (physical) intent**: `m_s^local = z_{s+1} - z_s` (gradients attached to both `z_s` and `z_{s+1}`).
  - **Goal intent**: `m_s^goal = sg(z_g) - z_s` (`z_g` stop-gradient; `z_s` and operator `G_eta` updated).
  - **No endpoint matching loss**: No `||m^goal - m^local||_2` penalty; both calls are supervised by the same demonstrated 5-step action block `a_s` (`B=5`) via NLL (`7/7` transitions per 8-frame clip). Induces conditional action quotient `y ~_z y' <=> p_E*(a | z, y) = p_E*(a | z, y')`.
- **Objective**: `L = 1.0 * L_forward + lambda_sig * L_SIGReg + 0.10 * L_local_NLL + 0.05 * L_goal_NLL` (`lambda_sig = 0.02` single-task E1; `0.03` shared-encoder E5).
- **Model Components & Parameter Counts**:
  - Visual Encoder: ViT-Tiny/14 (`224x224` RGB from scratch).
  - Projector: 2-layer MLP (hidden 2048, BatchNorm, `d=192`).
  - Forward Predictor: 6-layer causal transformer (16 heads, head dim 64, MLP 2048, dropout 0.1, history `N=3`).
  - Action Operator: 3-layer MLP (width 1024, LayerNorm, GELU).
  - Parameters: `18.03M` backbone (encoder + projector + forward + action embedder) + `2.91M` action operator.
  - Shared-encoder E5 setup: Shares ViT encoder + projector across all 4 tasks via synchronized multi-GPU gradient averaging; retains task-specific Forward Predictor, action embedding, prediction projector, and action operator.
- **Inference Interfaces** (`H=5` action blocks, `R_exec=5` before replanning):
  - `Direct` (`0` candidates, `3.9–4.8 ms` planner latency): Uses Actor mean + Forward recurrence for `H=5` blocks, executes chunk, re-encodes real observation.
  - `Guarded A` (`128 x 3 = 384` candidates, top-k `16`, `sigma_0 = 0.25`, `203 ms`): Local CEM initialized on Direct plan.
  - `Pure CEM` / `Actor-on CEM` (`300 x 30 = 9,000` candidates, `1,650 ms` / `1,480 ms`): Broad-search ablations.

---

## 3. Evaluation Domains, Grounding & Reported Numbers

- **Embodiment & Grounding Scope**:
  - **Humanoid status**: Not evaluated on any humanoid embodiment (`Unitree G1`, `RP1`, `RPO`, `Dobot Lumo`, or `SMPL-X`); no humanoid DoFs or control frequencies specified.
  - **Simulated Visual-Control Domains (Official LeWM / `stable-worldmodel`)**:
    1. `PushT` (2D planar pushing, Pymunk; `pusht_expert_train.h5` -> `.lance`).
    2. `Cube` (OGBench `cube_single_expert.h5`, tabletop cube manipulation).
    3. `Reacher` (DeepMind Control Suite / DMC 2-DoF planar arm).
    4. `TwoRoom` (2D continuous-room navigation).
    - Input: `224x224` RGB current observation + fixed RGB goal image + causal 5-step preceding primitive action history (`rows[t-5:t]`, zero-padded only before episode start); no simulator state fed to controller.
  - **Non-Humanoid Real-Robot Demo (`arXiv:2607.26056v2`, Section IV-F)**:
    - **Platform**: **AgileX Piper dual-arm platform** (`ClickBell` visual bell-pressing task).
    - **Training & Inference**: Trained on 16,000 simulated episodes (matching LeWM Cube budget), deployed zero-shot to unseen real scenes on an RTX 5060 (`15–16 ms` planner-side inference).
    - **Reported Result**: `11/20` silver bell (`55%`) + `13/20` blue bell (`65%`) = **`24/40` (`60%`)** overall vs near zero for LeWM.
- **Task-Specific E1 Results (Official LeWM, v2 corrected protocol, seeds `{3072,3073,3074}` x eval `{0,1,42}` x 100 eps)**:
  - `Direct` (`0` candidates, `3.9–4.8 ms`): PushT `87.44 ± 1.26`, Cube `100.00 ± 0.00`, Reacher `97.33 ± 0.00`, TwoRoom `97.67 ± 1.20`, Macro **`95.61 ± 0.59%`**.
  - `Guarded A` (`384` candidates, `203 ms`): PushT `91.56 ± 0.69`, Cube `99.67 ± 0.33`, Reacher `97.56 ± 0.51`, TwoRoom `97.56 ± 1.26`, Macro **`96.58 ± 0.44%`**.
  - `Actor-on CEM` (`9,000` candidates, `1,480 ms`): Macro `94.61 ± 0.82%`.
  - `Pure CEM` (actor-disabled, `9,000` candidates, `1,650 ms`): Macro `80.86 ± 0.51%`.
  - `History-free E1 ablation` (seeds `{0,42,3072}`): Direct Macro `94.25 ± 0.08%`.
- **Shared-Encoder E5 Results (Official LeWM, v2, seeds `{0,42,3072}`)**:
  - `Goal-displacement INTACT (Direct)`: PushT `86.11 ± 0.96`, Cube `100.00 ± 0.00`, Reacher `97.22 ± 0.84`, TwoRoom `81.56 ± 3.67`, Macro **`91.22 ± 0.51%`**.
  - `Goal-displacement INTACT (Guarded A 128x3)`: Macro `90.53 ± 0.32%`.
  - `Goal-displacement INTACT (Pure CEM 300x30)`: Macro `70.08 ± 1.13%`.
  - `Goal-intent only (Direct)`: Macro `84.92 ± 1.86%`.
  - `Local-intent only (Direct)`: Macro `68.19 ± 0.67%`.
  - `LeWM (CEM 300x30)`: PushT `74.56`, Cube `67.33`, Reacher `83.11`, TwoRoom `39.67`, Macro `66.17 ± 2.67%`.
- **CLEAR-LeWM v0.9 Moderate (Task-Specific E1 Direct, RTX 4090)**:
  - PushT `88.33%`, Cube `100.00%`, Reacher `98.11%`, TwoRoom `95.44%` (vs Official LeWM `85.33 / 50.33 / 79.67 / 83.67%`).
- **Diagnostics (15 shared-encoder E1–E5 checkpoints)**: Pearson `r` with Direct SR: linear CKA `0.988`, pointwise action `R^2` `0.983`, kNN overlap (`O_15`) `0.968`, `SRS` `0.940`.
- **Artifacts**:
  - Released: `zju3dv/INTACT-JEPA` code + `paper_runtime/` + `clear_eval.py`; Hugging Face `INTACT-JEPA/INTACT` (`INTACT/`, `INTACT-unified/` / `paper-e5-goal-v1`, `INTACT-no-previous-action/`). Note `roboparty.com` guide warns `INTACT/` archives omit `config.json` needed by `scripts/eval.sh`, and `INTACT-no-previous-action/` lacks an eval script.
  - Unshipped: `Roboparty/INTACT-JEPA` code/checkpoints (preview-only); AgileX Piper `ClickBell` simulation dataset, training configs, and real-robot deployment code.
