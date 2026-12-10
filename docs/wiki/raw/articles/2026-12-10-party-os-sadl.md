# Raw Study Receipt: SADL (Supply And Demand Loss)

- **Title**: SADL: On the Demand-Supply Geometry of Representation Collapse
- **Authors**: Junhan Sun (ZJU CAD&CG), Yigui Feng, Mingzhe Liu, Haoyan Xu, Lei Ye, Ziqi Han (RoboParty Lab), Hanru Bai, Yanzhao Zhang (Alibaba Group), Hao Zhao (RoboParty Lab; Tsinghua AIR, corresponding), Guofeng Zhang (ZJU CAD&CG; InSpatio, corresponding)
- **Retrieved**: `2026-12-10`
- **Sources Inspected (`literature-claim`)**:
  - Upstream active repo: `https://github.com/zju3dv/SADL` (`README.md`, `RESULTS.md`, `docs/TRAINING.md`, `NOTICE.md`; `HEAD` `45dc31a`, `2026-11-23`)
  - RoboParty fork: `https://github.com/Roboparty/SADL` (`README.md`, `RESULTS.md`; `HEAD` `90214cd`, `2026-11-19`, `fork=True`, `behind=1` vs `zju3dv:main`)
  - Official project page: `https://zju3dv.github.io/SADL/`
  - RoboParty Lab project page: `https://lab.roboparty.com/en/projects/sadl`
  - RoboParty Docs probe: `https://roboparty.com/documents/party-os?doc=sadl&lang=en` (missing doc slug; silent HTTP `200` fallback serving `Party OS Introduction`)
  - Paper preprint: `https://arxiv.org/abs/2611.21596` and `https://arxiv.org/html/2611.21596` (`arXiv:2611.21596v1`, `2026-11-16`, 49 pages)
  - Evaluator cross-reference: `https://github.com/DavidSunok/CLEAR-LeWM` (`README.md`, `v1.0.0`, `2026-12-04`)

---

## 1. Repository Provenance & Portal Status

- **`zju3dv/SADL`** (`fork=False`, `106` stars, MIT License): Canonical active upstream repository (`45dc31a`, `2026-11-23`). Ships PyTorch training (`train.py`), evaluation (`evaluate.py`), optional Hopper/Blackwell kernels (`requirements-fast.txt`, `src/kernels/`), `docs/TRAINING.md`, `RESULTS.md`, and links to Hugging Face `DavidSunok/SADL`.
- **`Roboparty/SADL`** (`fork=True`, `parent=zju3dv/SADL`, `0` stars, MIT License, `90214cd`, `2026-11-19`): Mirror `behind=1` commit vs `zju3dv/SADL` (omitting only the `Papers with Code` README badge commit `45dc31a`).
- **Upstream Ecosystem**: Builds on `LeWM` (`lucas-maes/le-wm`), `stable-worldmodel` (`galilai-group/stable-worldmodel`), and `INTACT` (`zju3dv/INTACT-JEPA`). Preserves `third_party/LeWM-MIT-LICENSE.txt`.
- **Party OS & Web Portals**:
  - `lab.roboparty.com/en/projects/sadl`: Live under **`System1`** (`2026-11-16`), linking `zju3dv/SADL`, `arXiv:2611.21596`, `zju3dv.github.io/SADL/`, and `DavidSunok/SADL`.
  - `Party_OS/README.md`: Listed under **`Representation Learning`** (`Anti-collapse loss · SADL · NEW`), counting stars across both `Roboparty/SADL` and `zju3dv/SADL`.
  - `roboparty.com/documents/party-os?doc=sadl&lang=en`: **Missing** — returns HTTP `200` silently serving `Party OS Introduction` (`2026-10-20` portal snapshot predates SADL's `2026-11-16` release).

---

## 2. Collapse Diagnosis & SADL Formulation

- **Diagnosed Failure Mode (BN Projector Null Space)**:
  - In JEPAs (`H = E_theta(X)` -> `Z = P_phi(H)`), at initialization `H` is dominated by a component shared across inputs (sample variation carries `~0.01%` of energy).
  - A BatchNorm projector subtracts the batch mean, placing uniform shifts `1 c^T` in the null space of the projector Jacobian `J_P(H)` (`~10^-13` JVP). Both the task loss and any Demand Regularizer `D(Z)` applied to `Z` receive essentially zero gradient along that direction (`~10^-10` for `D`, `~10^-9` for task loss), so sample differences in `H` shrink toward collapse while `Z` still appears regularized.
- **Demand & Supply Capacities (`arXiv:2611.21596` Section 3)**:
  - **Excitation `F_exc(U)`**: Normalized log-determinant of covariance divided by uncentered per-coordinate mean energy `e_U = max(||U||_F^2 / (N d_U), eps)`:
    `F_exc(U) = log det(I + gamma * Sigma_U / e_U) / (m_U * log(1 + gamma * d_U / m_U))`, `m_U = min(d_U, N - 1)`. Detects both dominant shared components and spectral concentration.
  - **Transmission `F_tr(H, Z)`**: Normalized log-determinant over regularized canonical correlations `K = A_H^{-1/2} Sigma_HZ A_Z^{-1/2}` (`A_U = Sigma_U + rho * tau_U * I`, `tau_U = max(tr(Sigma_U)/d_U, eps)`). Measures how much variation in `H` reaches `Z`.
  - **Regularizer Readout `F_reg(Z)`**: `clip(1 - D(Z) / D(0), 0, 1)`.
  - **Demand Capacity `q`** (detached endpoint `sg(Z)`): `q = sqrt(q_reg * q_exc)` where `q_reg = F_reg(sg(Z))`, `q_exc = F_exc(sg(Z))`.
  - **Supply Capacity `k`** (encoder `H`): `k = min{k_exc, k_tr}` where `k_exc = F_exc(H)` and `k_tr = F_tr(H, sg(Z))`.
- **One-Sided Supply Regularizer**:
  - `S(H, sg(Z)) = [log(q + eps) - log(k + eps)]_+^2`, full objective `L = L_task + lambda_D * D(Z) + lambda_S * S(H, sg(Z))`.
  - Zero penalty once `k >= q`; adds **no auxiliary networks**, **no extra trainable parameters**, and **no architectural or inference changes**.
  - Paper Table 7 robotic control hyperparameters: `alpha = 0.5`, `gamma = 9`, `rho = 10^-3`, `eps = 10^-6`, `lambda_S = 0.01`; `SIGReg lambda_D = 0.03` (paper Table 7) vs `0.015` in `zju3dv/SADL/docs/TRAINING.md` (`VISReg 1.5`, `QQWorld 3.5`).
- **World-Model Training Implementation (`docs/TRAINING.md` & `README.md`)**:
  - ViT-Tiny (`patch 14`, `224x224` RGB, CLS token, `192`-d), `192-2048-192` MLP projector with one task-independent synchronized BatchNorm population over global batch `256` windows (`64` per task x `4` tasks on `4` GPUs; `8` frames/window, history `3`, frameskip `5`).
  - Shared 2-layer Transformer core (4 heads) / 6-block predictor, BF16 autocast (FP32 capacity stats), AdamW `lr = 5e-4`, weight decay `1e-3`, 1 epoch (`22,782` steps multi-task; `5,654`/`5,696`/`1,867` single-task).

---

## 3. Benchmarks, Grounding & Artifacts

- **Embodiment & Grounding Scope**:
  - **Humanoid status**: Not evaluated on any humanoid embodiment (`Unitree G1`, `RP1`, `RPO`, `Dobot Lumo`, or `SMPL-X`); no real-robot hardware experiments are reported in `arXiv:2611.21596` or `zju3dv/SADL`.
  - **Evaluated Domains**: Same 4 visual-control benchmarks (`PushT`, OGBench `Cube`, DMC `Reacher`, `TwoRoom`; goal `25` steps ahead, max `50` actions, `T_H = R_H = 5`, FP32 batch 1 on RTX 4090), plus 4 image-classification datasets (`ImageNet-LT`, `Galaxy10`, `CIFAR-10`, `Imagenette`) and 4 mainstream SSL objectives on `ImageNet-100` (`VICReg`, `BYOL`, `MoCo v3`, `SimCLR`, ViT-S/16).
- **Collapse & Repair (`arXiv:2611.21596` Table 1, Epoch 1, 4-task SIGReg, Official SR)**:
  - `LeWM` (`Flash, D-only`, 10 seeds): `31.9 ± 5.7%` SR, `0/0/5/5` N/O/D/C (`50%` collapse), `erank(H) = 14.5`, `f_H = 0.033`, `L_pred = 0.995`.
  - `LeWM` (`Flash, + SADL`, 10 seeds): **`65.0 ± 3.5%`** SR, **`10/0/0/0`** N/O/D/C (`0%` collapse), `erank(H) = 52.7` (`3.6x`), `f_H = 0.986`, `L_pred = 0.017`.
  - `INTACT` (`Flash, D-only`, 3 seeds): `45.8 ± 2.6%` SR, `0/0/2/1` N/O/D/C, `erank(H) = 14.8`, `f_H = 0.046`, `L_pred = 1.007`.
  - `INTACT` (`Flash, + SADL`, 3 seeds): **`95.4 ± 0.2%`** SR, **`3/0/0/0`**, `erank(H) = 52.5`, `f_H = 0.983`, `L_pred = 0.017`.
  - Across single-task & 4-task experiments: collapse rate `50% -> 0%` over 10 seeds, encoder effective rank `3.4–6.4x` at epoch 1, latent prediction error `1/20–1/303` of baseline.
- **Eight Demand Regularizers (Table 5, Epoch 1, 4-task)**:
  - `INTACT + SADL` (`Direct`): `95.03–95.81%` across 7 of 8 regularizers (`SIGReg 95.58%`, `VISReg 95.08%`, `QQWorld 95.81%`, `Energy-Gaussian 95.33%`, `VIC moments 95.03%`, `Sphere 95.44%`, `GMM-Ring 95.11%`), and `92.33%` on `Student-t5`.
  - `LeWM + SADL` (`Pure-CEM`): `62.81–75.33%` (vs `23.81–47.69%` without SADL).
- **Shared BatchNorm E1 Official Results (`RESULTS.md`, seeds `3072/3073/3074`)**:
  - `INTACT` 4-task `Direct`: PushT `85.67 ± 0.88`, Cube `100.00 ± 0.00`, Reacher `93.44 ± 1.71`, TwoRoom `100.00 ± 0.00`, Macro **`94.78 ± 0.35%`** (`Guarded A`: `95.14 ± 0.34%`).
  - `INTACT` single-task `Direct`: `94.92 ± 0.52%` (`Guarded A`: `95.58 ± 0.85%`).
  - `LeWM` 4-task `Pure-CEM`: `66.33 ± 9.19%`; single-task `Pure-CEM`: `78.58 ± 1.89%`.
- **CLEAR-LeWM v1.0.0 Independent Rerun (`DavidSunok/CLEAR-LeWM` README, RTX 4090, seeds `0/1/42`)**:
  - `SADL+INTACT, task-specific E1` (`Direct`): **`95.72 ± 0.67%`** Moderate / **`89.03 ± 0.63%`** Strict (`Guarded A`: `95.56 ± 1.08%` / `89.42 ± 0.95%`).
  - `SADL+INTACT, joint E1` (`Direct`): **`95.42 ± 0.46%`** Moderate / **`88.42 ± 0.98%`** Strict.
- **Checkpoint Rescue (`lambda_S = 0.01`, 1 extra epoch)**: `INTACT` seed 42 `18.9% -> 68.3%` (replicated `23.1% -> 69.1%`); `INTACT` seed 3072 `24.4% -> 53.9%`; `LeWM` seed 21 (ep 2 -> 4) `25.3% -> 46.9%`.
- **Image & SSL (`arXiv:2611.21596` §4.6)**: Imagenette `+8.91` pts at ep 20 (`23%` fewer updates `23.2k -> 17.8k`); ImageNet-LT `10%` fewer updates to 90% baseline (`34.8k -> 31.2k`); ImageNet-100 ViT-S/16 (`lr x4`, no warmup): VICReg `+8.4` pts (`52.0% -> 60.4%`), BYOL `+4.9` pts (`48.6% -> 53.5%`).
- **Artifacts**: Code (`zju3dv/SADL`), HF checkpoints & 4 HDF5 datasets (`DavidSunok/SADL`). Image/SSL training scripts and humanoid adapters are unshipped.
