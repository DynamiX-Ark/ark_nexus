# MotionBricks: Scalable Real-Time Motions with Modular Latent Generative Model and Smart Primitives — Full Paper Digest (arXiv:2604.24833)

Sanitized immutable raw paper digest compiled on `2026-12-10` from the full arXiv HTML paper (`https://arxiv.org/html/2604.24833`), abstract page (`https://arxiv.org/abs/2604.24833`), project page (`https://nvlabs.github.io/motionbricks/`), and public GitHub repository metadata (`https://github.com/NVlabs/motionbricks`, implementation source code not inspected).

---

## 1. Bibliographic Metadata & BibTeX

- **Title**: *MotionBricks: Scalable Real-Time Motions with Modular Latent Generative Model and Smart Primitives*
- **arXiv ID & Venue**: `arXiv:2604.24833v1` (`[cs.RO]`, `[cs.AI]`, `[cs.GR]`, `[cs.LG]`; submitted `2026-04-27`); *ACM Transactions on Graphics (TOG)*, Vol. 45, No. 4, DOI `10.1145/3811334` (`SIGGRAPH 2026`; CC BY 4.0)
- **Authors**: Tingwu Wang*, Olivier Dionne*, Michael De Ruyter, David Minor, Davis Rempe, Kaifeng Zhao, Mathis Petrovich, Ye Yuan, Chenran Li, Zhengyi Luo, Brian Robison, Xavier Blackwell, Bernardo Antoniazzi, Xue Bin Peng, Yuke Zhu, Simon Yuen (*Joint first authors; corresponding: Tingwu Wang, `tingwuw@nvidia.com`)
- **Affiliations**: NVIDIA (USA, Canada, Switzerland), ETH Zürich, Simon Fraser University, The University of Texas at Austin
- **Project Page**: `https://nvlabs.github.io/motionbricks/` (`200`)
- **Official Repository**: `https://github.com/NVlabs/motionbricks` (`1,869`★ as of `2026-12-10`; links `NVIDIA/soma-retargeter` and `NVlabs/GR00T-WholeBodyControl`)

```bibtex
@article{wang2026motionbricks,
  title   = {MotionBricks: Scalable Real-Time Motions with Modular Latent Generative Model and Smart Primitives},
  author  = {Wang, Tingwu and Dionne, Olivier and De Ruyter, Michael and Minor, David and Rempe, Davis and Zhao, Kaifeng and Petrovich, Mathis and Yuan, Ye and Li, Chenran and Luo, Zhengyi and Robison, Brian and Blackwell, Xavier and Antoniazzi, Bernardo and Peng, Xue Bin and Zhu, Yuke and Yuen, Simon},
  journal = {ACM Transactions on Graphics (TOG)},
  volume  = {45},
  number  = {4},
  year    = {2026},
  doi     = {10.1145/3811334},
  eprint  = {2604.24833},
  archivePrefix = {arXiv}
}
```

---

## 2. Training Data Scale & BONES-SEED Open Subset (Table 2 & Appendix E)

All datasets are sampled at **30 FPS** over motion segments of length $T \in [12, 64]$ frames (increments of `4`).

| Dataset | Hours | Train Clips | Test Clips | Joints | Scope & Split Details |
| --- | ---: | ---: | ---: | ---: | --- |
| **`350k` (Proprietary Full)** | `700` | `315,162` | `35,018` | `27` | `36` categories, `203` unique activities, `9,285` content types, `163` performers. Test = `5%` random + `5%` skill-category holdout. |
| **`BONES-SEED` (Open-Source Subset)** | ~`280` (`~40%`) | `129,661` | `14,131` (`7,166` + `6,965`) | `27` | `143,792` total clips (`bones-studio/seed`): `17/36` categories, `152/203` activities, `3,829/9,285` content types, all `163` performers. Splits into `Test-Unseen` (`7,166`, `0%` content overlap / `194` novel contents / `5` unseen activities) and `Test-Heldout` (`6,965`, novel actor-content pairs). |
| **`70k` (Subset)** | `140` | `62,132` | `35,018` | `27` | `20%` training subset used for scaling experiments. |
| **`HumanML3D`** | `28.6` | `23,206` | `2,578` | `22` | Broken clips removed, long sequences segmented. |
| **`LaFAN1-G1`** | `4.6` | `2,362` | `262` | `34` | `6` s clips retargeted to Unitree G1 (`29` hinge + free pelvis + `4` added end-effector joints). |

---

## 3. Method Architecture, Equations & Real-Time Performance

### 3.1 State Representation & In-Betweening Formulation (Sec. 3–4)

- **State Tuple** $(r_g, r_l, p, q, v, c)$: global root $r_g$ (projected $(x, z)$ + $[\cos\psi, \sin\psi]$), local root $r_l$ (projected linear/angular velocity), root-relative global-axis joint positions $p$, uncanonicalized global joint rotations $q$ (with random rotation augmentation during training to handle crawling/flipping), global joint velocities $v$, and foot contact labels $c$.
- **Flexible Keyframe Constraints** $\mathcal{T} = \{\mathcal{T}_1, \mathcal{T}_2, \mathcal{T}_3\}$ (local root, global root, pose): always includes `4` context keyframes (`0..3`) plus `1–4` target keyframes at inference (`0–10` random keyframes during training); missing slots receive a learnable mask embedding.

### 3.2 Structured Multi-Headed VQ-VAE Tokenizer (`23.5M` Params, Sec. 4)

- **Encoder (Root-Disentangled, Eq. 1)**: Encodes local pose states only (no root) with a symmetric 1D conv U-Net (`3` residual layers per stage, `1024` channels, `4x` temporal downsampling to $T/4$ tokens):
  $$\{z_e^t\}_{t=1}^{T/4} = \mathrm{enc}\left(\{p^t, q^t\}_{t=1}^T\right)$$
- **Multi-Head Quantization (Eq. 2)**: Splits $z_e^t$ across $K$ learned discrete codebooks $\{e_1, \dots, e_K\}$ (no manual body-part split):
  $$z_q^t = \left[z_{q,1}^t, \dots, z_{q,K}^t\right]^T, \qquad z_{q,k}^t = \arg\min_{e_k \in \mathcal{E}_k} \|z_{e,k}^t - e_k\|_2^2$$
  Trained with running-mean VQ-VAE loss + foot-sliding & velocity losses. Recommended config: **`128–256` tokens per head** with **`~10^6` to `10^9`** total capacity (`~10^6–10^7` balances FID vs precision; `~10^9` maximizes distribution fidelity).
- **Decoder (Eq. 3)**: Progressively upsamples (`4x -> 2x -> 1x`) while injecting local root trajectory $\hat{r}_l^t$ and sparse keyframe constraints $\{\check{p}\}, \{\check{q}\}$ at every layer via skip connections and boolean availability masks, also refining root velocities/footsteps:
  $$\{r_l^t, p^t, q^t, v^t, c^t\}_{t=1}^T = \mathrm{dec}\left(\{z_q^t\}_{t=0}^{T/4},\, \{\hat{r}_l^t\}_{t=0}^T,\, \{\check{p}\},\, \{\check{q}\}\right)$$

### 3.3 Progressive Neural Backbone (Sec. 5)

- **Root Module (`50M` Params, `512` dim, `12` heads, Eq. 4)**: Two transformer encoders $\mathcal{F}_1, \mathcal{F}_2$ over `16` learnable frame-slot queries (`<= 64` frames at `4x` resolution), constraint embedding $f(\mathcal{T}_1, \mathcal{T}_2, \mathcal{T}_3)$, and timing embedding $g(T_1)$:
  $$\{h_2\},\, T_2 = \mathcal{F}_1\left(\{h_1\};\, g(T_1);\, f(\mathcal{T}_1, \mathcal{T}_2, \mathcal{T}_3)\right), \qquad \{r_g\} = \mathcal{F}_2\left(\{h_2\};\, g(T_2);\, f(\mathcal{T}_1, \mathcal{T}_2, \mathcal{T}_3)\right)$$
- **Pose Module (`150M` Params, `1024` dim, `16` heads, `16` layers, Eq. 5)**: Transformer $\mathcal{P}$ trained with cosine-scheduled masked token modeling; executes in a **single forward pass at inference** to predict $K$ head distributions:
  $$\{h_p\} = \mathcal{P}\left(\{\phi(\{r_l\}; \{r_g\}; \{z_q\})\}\right), \qquad p(z_{q,k}^t) = \sigma\left(f_k(h_{p,k}^t)\right), \; k=1,\dots,K$$

### 3.4 Training & Latency Specs (Sec. 7.4)

- **Training**: `32` H100 GPUs (`4` nodes $\times$ `8`), `2M` updates, batch `256/GPU`, Adam (`lr = 5e-5` cosine to `2e-6`, `10k` warmup); ~`7` days tokenizer + `3` days root + `7` days pose.
- **Inference Throughput & Latency**: **`2 ms` latency and `15,000 FPS` throughput** on a desktop **RTX 5090** (ONNX exported to C++ TensorRT); **`5 ms` latency** onboard **Jetson Orin**. Replans lazily at **`10 Hz`** (recommended `3–9` frame interval) or immediately when commands change.

---

## 4. Smart Primitives (Sec. 6 & Appendix G)

MotionBricks freezes the pre-trained backbone (zero fine-tuning or task tags) and exposes two UE5/robotics plug-and-play primitives that compile commands/events into keyframe constraints $\mathcal{T}$:

1. **Smart Locomotion (Sec. 6.1)**:
   - **4-Stage Progressive Root Refinement (Table 1)**: (1) Naive linear extrapolation $r_{g,1}$ over `1.0 s`; (2) Critically damped spring smoothing $r_{g,2}$ via Eq. (6):
     $$r(t) = e^{-\gamma t}\left((r_0 - r_{g,1}) + (v_0 + \gamma(r_0 - r_{g,1}))t\right) + r_{g,1}$$
     (3) Neural Root Module refinement $r_{g,3}$ (resolves style dynamics & control dead zones); (4) Decoder refinement $r_{g,4}$ (footstep/contact alignment).
   - **Style & Keyframe Blending (Appendix D)**: Places keyframes from short style clips or keyframe-level 2D blendspaces onto $r_{g,2}$ without foot-phase alignment; lazy replanning absorbs imperfect interpolated keyframes cleanly.
2. **Smart Object (Sec. 6.2)**:
   - **Intent Keyframes**: Variable keyframe sets (e.g., contact pose + exit pose) with **drop-frame tolerance $\tau$** ($\tau = 0$ hard constraint; $\tau > 0$ soft guidance allowing early transition up to $\tau$ frames) and **runtime pivot rotation flag $\omega \in \{0, 1\}$**.
   - **Interaction Binding**: (1) Box-trace detection volume on physical geometry; (2) Object sockets & raycast surface placement; (3) World-transform keyframe anchoring (auto-adapting to approach angles, heights, and velocities).
   - UE5 authoring takes `< 10` minutes for non-expert users; StateTree switches seamlessly across `locomotion`, `target pose sequence`, and `falling` (projectile landing keyframe).

---

## 5. Unitree G1 Deployment (Sec. 7.4)

- **Pipeline**: Proprietary `350k` dataset retargeted to Unitree G1 using a modified version of **GMR** (`arXiv:2510.02252`), training the same MotionBricks architecture (`tokenizer + root + pose`).
- **Onboard Stack**: Exported via **ONNX -> TensorRT** onto **Jetson Orin** + Unitree official SDK (`5 ms` planner inference, `10 Hz` or command-change lazy replanning so planner compute does not contend with low-level control).
- **Physical Tracker**: Generated kinematic G1 references feed the **SONIC** whole-body tracking controller (`Luo et al., 2025`, `arXiv:2511.07820`) for real-world locomotion styles (walking, running, crouching, strafing, stealth, crawling, expressive motions).

---

## 6. Benchmark Tables & Ablations (Sec. 7.2–7.3, Appendices A–C)

### Table 3: Quantitative Comparison on the `350k` Dataset

| Method | FPS $\uparrow$ | Latency $\downarrow$ | MMD $\downarrow$ | FID $\downarrow$ | Human Win $\uparrow$ | Human Score $\uparrow$ | Jnt Div $\uparrow$ | Lat Div $\uparrow$ | Jnt Jit $\downarrow$ | Root Jit $\downarrow$ | Foot Sk $\downarrow$ | Pene $\downarrow$ | Foot Acc $\uparrow$ | Ctx KF $\downarrow$ | Tgt KF $\downarrow$ | Ctx Root $\downarrow$ | Tgt Root $\downarrow$ | Reach $\uparrow$ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Ground Truth | N/A | N/A | 0.0533 | 0.022 | N/A | N/A | N/A | N/A | 3.47 | 1.96 | 0.0008 | 0.0009 | N/A | N/A | N/A | N/A | N/A | N/A |
| Cond. Inbtwn. (2022) | 27,000 | 2.4 ms | 0.1093 | 1.594 | 0.8% | 1.83 | 0.00 | 0.00 | 16.88 | 12.65 | 0.018 | 0.034 | 51.8% | 0.094 | 0.078 | 0.050 | 0.051 | 87.7% |
| Two-stage (2023) | 24,600 | 2.6 ms | 0.1094 | 1.643 | 5.0% | 2.18 | 0.00 | 0.00 | 38.39 | 33.72 | 0.038 | 0.037 | 43.7% | 0.293 | 0.102 | 0.215 | 0.061 | 85.7% |
| Delta-interp. (2024) | 18,800 | 3.4 ms | 0.1107 | 1.774 | 1.3% | 1.92 | 0.00 | 0.00 | 24.92 | 20.15 | 0.028 | 0.032 | 50.6% | 0.288 | 0.130 | 0.152 | 0.066 | 81.9% |
| CondMDI (2024) | 1,930 | 33.2 ms | 0.1080 | 1.213 | 15.6% | 3.13 | 2.03 | 16.42 | 16.19 | 14.62 | 0.012 | 0.009 | 62.7% | **0.045** | 0.143 | 0.022 | 0.118 | 61.3% |
| CondMDI + CFG | 1,050 | 60.5 ms | 0.1082 | 1.201 | — | 2.05 | 16.72 | 17.03 | 15.39 | — | 0.012 | 0.009 | 63.2% | 0.049 | 0.121 | 0.024 | 0.097 | 65.9% |
| MMM (2024) | 3,600 | 18.1 ms | 0.1176 | 1.544 | 19.9% | 3.19 | **4.38** | **26.51** | 5.40 | 3.11 | 0.005 | 0.011 | 86.5% | 0.311 | 0.377 | 0.006 | 0.071 | 34.8% |
| MMM + 5 steps | 2,700 | 24.5 ms | 0.1225 | 1.562 | — | 3.21 | — | 20.97 | 5.36 | 3.10 | 0.004 | 0.011 | 86.8% | 0.300 | 0.365 | 0.006 | 0.071 | 36.8% |
| MMM + 10 steps | 1,400 | 46.2 ms | 0.1234 | 1.564 | — | 2.96 | — | 19.62 | 5.35 | 3.09 | 0.004 | 0.011 | 86.8% | 0.300 | 0.364 | 0.005 | 0.070 | 36.6% |
| Closd-DiP (2025) | 4,200 | 15.3 ms | 0.1076 | 1.292 | 15.1% | 2.90 | 1.84 | 13.40 | 14.03 | 11.94 | 0.015 | 0.010 | 52.7% | 0.071 | 0.129 | 0.042 | 0.091 | 75.7% |
| Closd-DiP + 5 steps | 14,500 | 4.4 ms | 0.1081 | 1.338 | — | 1.51 | 10.86 | 17.56 | 15.54 | — | 0.017 | 0.012 | 47.4% | 0.069 | 0.122 | 0.040 | 0.082 | 78.2% |
| **MotionBricks (Ours)** | 15,000 | **2 ms** | **0.1056** | **1.054** | **86.5%** | **4.06** | 3.75 | 20.67 | **3.38** | **1.82** | **0.003** | **0.008** | **92.6%** | 0.052 | **0.076** | **0.001** | **0.023** | **99.6%** |

*(Note: Precision KF/Root errors use **max** per-joint position error in meters rather than mean MJPE; Reaching Success = within `5 cm` and `15 deg` of target root. CondMDI+CFG / Closd-DiP+CFG / +5-step rows in the HTML table omit Human Win% because only 7 core methods were included in the 40-participant user study.)*

### Table 4: Cross-Dataset Benchmarks (`LaFAN1-G1`, `HumanML3D`, `Bones-70k`)

| Dataset | Method | MMD $\downarrow$ | FID $\downarrow$ | Jnt Div $\uparrow$ | Lat Div $\uparrow$ | Jnt Jit $\downarrow$ | Root Jit $\downarrow$ | Foot Sk $\downarrow$ | Pene $\downarrow$ | Foot Acc $\uparrow$ | Ctx KF $\downarrow$ | Tgt KF $\downarrow$ | Ctx Root $\downarrow$ | Tgt Root $\downarrow$ | Reach $\uparrow$ |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **LaFAN1-G1** | CondMDI (2024) | 0.2860 | 1.004 | 0.75 | 4.08 | 17.89 | 16.93 | 0.014 | 0.004 | 82.8% | 0.057 | 0.592 | 0.029 | 0.555 | 6.6% |
| **LaFAN1-G1** | MMM (2024) | 0.2920 | 1.189 | **1.78** | **17.66** | 7.00 | 4.05 | 0.006 | 0.004 | **90.5%** | 0.289 | 0.331 | 0.008 | 0.103 | 37.3% |
| **LaFAN1-G1** | Closd-DiP (2025) | 0.2839 | 1.165 | 1.72 | 12.07 | 13.96 | 12.41 | 0.013 | 0.005 | 85.5% | 0.080 | **0.178** | 0.049 | 0.128 | 50.7% |
| **LaFAN1-G1** | **Ours** | **0.2835** | **0.891** | 1.76 | 11.42 | **4.53** | **2.53** | **0.003** | **0.003** | 88.9% | **0.053** | 0.179 | **0.006** | **0.100** | **61.1%** |
| **HumanML3D** | CondMDI (2024) | **0.1101** | 1.054 | 1.49 | 11.09 | 5.82 | 4.87 | 0.009 | **0.002** | 77.4% | **0.037** | 0.147 | 0.016 | 0.121 | 52.3% |
| **HumanML3D** | MMM (2024) | 0.1238 | 1.068 | 1.89 | 11.23 | 2.92 | 1.94 | **0.005** | **0.002** | **89.2%** | 0.242 | 0.293 | 0.003 | 0.037 | 61.2% |
| **HumanML3D** | Closd-DiP (2025) | 0.1104 | 1.192 | 1.28 | 9.09 | 6.12 | 5.06 | 0.012 | 0.003 | 69.9% | 0.062 | **0.105** | 0.035 | 0.070 | 80.8% |
| **HumanML3D** | **Ours** | 0.1114 | **0.914** | **2.56** | **13.47** | **2.08** | **1.29** | 0.006 | **0.002** | 83.5% | 0.050 | 0.141 | **0.001** | **0.022** | **98.9%** |
| **Bones-70k** | CondMDI (2024) | 0.1062 | 1.191 | 2.11 | 16.41 | 16.62 | 15.10 | 0.012 | **0.009** | 60.7% | **0.049** | 0.190 | 0.024 | 0.160 | 48.5% |
| **Bones-70k** | MMM (2024) | 0.1227 | 1.494 | 2.38 | 16.57 | 5.27 | 3.01 | 0.005 | 0.011 | **85.6%** | 0.306 | 0.375 | 0.006 | 0.074 | 40.0% |
| **Bones-70k** | Closd-DiP (2025) | 0.1062 | 1.305 | 1.86 | 13.13 | 14.14 | 12.10 | 0.015 | 0.011 | 50.8% | 0.065 | 0.136 | 0.036 | 0.102 | 68.6% |
| **Bones-70k** | **Ours** | **0.1050** | **1.090** | **3.48** | **20.09** | **3.24** | **1.80** | **0.004** | **0.009** | 84.6% | 0.054 | **0.087** | **0.001** | **0.023** | **99.6%** |

### Key Ablations (Sec. 7.3 & Appendices A–C)

- **Multi-Head vs. Single-Head Codebook Scaling**: Single-head VQ-VAE reconstruction plateaus early regardless of codebook size, whereas MotionBricks multi-head scales monotonically up to `10^9` tokens (`128–256` tokens/head optimal under token perturbation).
- **Data Scaling (`10% -> 100%`)**: Baselines lose keyframe precision as `350k` grows, whereas MotionBricks improves precision continuously.
- **Root Interpolation**: Overriding decoder root trajectories (`<1.0` compress / `>1.0` stretch) preserves FID and low foot skate, especially with pose keyframe constraints.
- **VQ-VAE vs. FSQ (Appendix B)**: Matched-capacity VQ-VAE consistently achieves lower cross-entropy loss and better FID than FSQ (used in SONIC).
- **Replanning Frequency (Appendix C)**: Overly frequent (`1`-frame) replanning hurts discrete latent FID/jitter; **`3–9` frames** (default `10 Hz` / `3`-frame step at `30` fps) + instant replan on command change is optimal.
- **GPU Scaling (Appendix A)**: Near-linear throughput across `1–64` GPUs; fewer GPUs converge slightly slower with minimal perceptual loss.

---

## 7. Limitations & Party OS / Ark Nexus Grounding

- **Paper-Reported Limitations (Sec. 8.1 & Appendix E)**:
  1. **Dataset coverage**: Rare skills (e.g., `1–2` clips for `1 m` vaulting), no finger or object motion capture, and no continuous terrain geometry inputs.
  2. **Privileged simulation dependency**: Real-world robot deployment lacks ground-truth object poses and terrain geometry, **disabling the Smart Object primitive** outdoors/real-world until visual (RGB-D/SLAM) planning is added.
  3. **Lack of physical awareness**: Kinematic planner can propose self-colliding or hardware-infeasible motions (e.g., aggressive flips); planner/tracker co-training is future work.
  4. **Retargeting gap**: Runtime UE5 retargeting is fast but lower quality; offline GMR retargeting for G1 requires months of manual iteration.
- **Party OS vs. Ark Nexus Cross-Check**:
  - **Absent from all official Party OS surfaces**: `MotionBricks` does not appear in `Roboparty/Party_OS@e89f186`, `roboparty.com/documents/party-os`, or `lab.roboparty.com` (`/en/projects/motionbricks` returns `404`).
  - **Ark Nexus placement**: `site/projects/motion-generation/index.html` embeds `MotionBricks` simulation (`Newton`) and early hardware trial videos (`GitHub`/`Paper` badges still marked `Not available`), and `docs/wiki/comparisons/humanoid-control-architectures-and-paradigms.md` references it conceptually upstream of `Motion Studio -> MimicPortal -> RL Deploy`. No local `motionbricks` checkout exists in Ark Nexus.
