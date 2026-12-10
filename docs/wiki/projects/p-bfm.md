---
title: "Project: P-BFM (Perceptive Behavioral Foundation Models)"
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
  - "https://github.com/Roboparty/P-BFM (main@6bbee90, README.md, docs/TRAINING.md, docs/INFERENCE.md, docs/ARCHITECTURE.md, pbfm/data/robots/rp1/SOURCE.txt, LICENSE)"
  - "https://roboparty.github.io/P-BFM/"
  - "https://roboparty.github.io/P-BFM/interactive/"
  - "https://roboparty.com/documents/party-os?doc=p-bfm&lang=en"
  - "https://lab.roboparty.com/en/projects/p-bfm"
  - "https://arxiv.org/abs/2610.15833"
  - "https://arxiv.org/html/2610.15833"
sources_inaccessible:
  - "Pretrained model weights for local CLI inference/export (explicitly omitted from Roboparty/P-BFM and roboparty.github.io/P-BFM/; user-trained checkpoint required)"
  - "RP1 retargeted motion PKL and original Newton RP1 checkpoints (not bundled)"
  - "Real-robot low-level joint-command controller (excluded from Roboparty/P-BFM)"
supersedes: []
superseded_by: null
repo_refs: {}
sources:
  - "../sources/party-os-p-bfm.md"
  - "../sources/party-os-catalog-2026.md"
  - "../sources/paper-p-bfm.md"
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

# Project: P-BFM (Perceptive Behavioral Foundation Models)

> [!NOTE] Code Release & Evidence Status
> **Release status (`maturity: upstream-fork`)**: First-party RoboParty repository `Roboparty/P-BFM` (`main@6bbee90`, `145` stars, **CC BY-NC 4.0** noncommercial license) ships training, inference (`tracking`, `goal`, `reward`), terrain evaluation, and ONNX export code for Unitree G1 (`29`-DoF) and RoboParty RP1 (`24`-DoF). **Pretrained checkpoints are NOT released for local CLI inference/export**—running local inference requires training your own model from scratch (`8` GPUs, `192M` steps), though a fixed ~200 MB WebAssembly/ONNX G1 checkpoint is hosted in-browser at `roboparty.github.io/P-BFM/interactive/`. A real-robot joint-command controller is also excluded. All claims and metrics below are compiled from documentation and `arXiv:2610.15833v1` (`evidence_tier: literature-claim`).

## Role in Party OS & DynamiX Ark

- **Paper Receipt**: [Source Paper: P-BFM (arXiv:2610.15833v1)](../sources/paper-p-bfm.md).

- **Provenance & Ownership**: Authored by Xue Wang, Yitang Li, Yiming Zhang, Siqin Wang, Junhan Sun, Zhihao Liu, Yaojie Shen, Jingbo Yuan, Hao Zhao, and Qingdu Li (University of Shanghai for Science and Technology, RoboPartyLab, Tsinghua, Zhejiang, HIT). Built on `Roboparty/UFO`, retaining **CC BY-NC 4.0** noncommercial terms; RP1 24-DoF assets originate from `zerojuhao/roboparty_train@ed0b933` (`SOURCE_LICENSE`).
- **Party OS System & Track**: Categorized under **System 0** (*Physical Control*) -> **Interaction & Perception Infra** (*Perceptive BFM*) in `Roboparty/Party_OS` (`e89f186`) and `lab.roboparty.com`.
- **Relationship to DynamiX Ark**: Referenced in [Broader Research Tracks](../projects/humanoid-research-tracks.md) and [Unitree G1 & RP1](../embodiments/unitree-g1-and-rp1.md) under the **Perception & Interaction Stack** (`In Use` reference), extending the Forward–Backward (`FB`) BFM lineage reviewed in [World Models & BFM](../concepts/world-models-bptt-and-bfm.md) with onboard depth perception. No local DynamiX Ark checkout or Lumo port exists.

## Problem Formulation & Method Architecture

P-BFM factorizes perceptive whole-body control into **terrain-invariant behavioral intent** and **terrain-conditioned physical realization** without requiring terrain-matched motion demonstrations:

1. **Terrain-Agnostic Intent Space ($B_\phi$)**: The backward encoder (`527 -> 256 -> LN,tanh -> 256 -> 256`, $\ell_2$-normalized to $\sqrt{d}=16$, `d=256`) embeds body-state features $x=\chi(s)$ **without** depth, terrain maps, or root instructions. Motion tracking (`8`-frame reference average), goal reaching ($B_\phi(x^\star)$), and reward inference ($\sum r(x_i)B_\phi(x_i)$) share one frozen latent space.
2. **Depth Perception & Velocity Estimation**: A `37`-frame `50 Hz` buffer yields `K=8` frames (`ages 35,30,...,0`, `0–1` frame episode offset), processed via a shared CNN (`1 -> 16 -> 32 -> 64` + `2x4` pool -> `256-D`) and unidirectional GRU (`256-D`, zero-initialized per window). An MLP velocity estimator (`721 -> 512 -> 256 -> 3`, ELU) predicts yaw-frame 3D root velocity from depth, proprioception, and history, trained against simulator ground truth with stop-gradient before the actor.
3. **Explicit Root Instructions (ERI)**: Augments the actor with masked relative heading $c_{h,t} = m_{h,t}[1-\cos(\Delta\psi_t), \sin(\Delta\psi_t)]^\top$ and heading-rotated planar velocity $c_{v,t} = [m_{v,t}R(-\psi_t)\mathbf{v}_{t,xy}^\star, m_{v,t}]^\top$ (`m=1` with zero velocity enforces stopping; `m=0` leaves velocity unconstrained), supervised by dedicated critics $Q_H$ and $Q_V$.
4. **Single-Stage Joint Training**: Uses only **`40` flat-ground LaFAN sequences** (`pbfm/data/lafan_29dof_10s-clipped.pkl`) as behavioral prompts and conditional discriminator ($Q_D$) positives while interacting online across `7` terrain families (`flat`, `perlin_rough`, `low_stairs_down` outward ascent, `low_stairs_up` outward descent, `low_platforms`, `hf_pyramid_slope_inv`, `boxes`; `10` rows, `50x35 m` grid). Four double-critic ensembles ($Q_D, Q_A, Q_H, Q_V$) combine with $F_\psi$ (`1,209-D` privileged input). Scale: `8x H200`, `1,024` envs/GPU, `192,020,480` steps (`~10 hours`).

## Humanoid Physical Grounding

| Aspect | Unitree G1 (`g1_29dof.yaml`, Paper Platform) | RoboParty RP1 (`rp1_24dof.yaml`, Repo Integration) |
| --- | --- | --- |
| **Controlled Joints** | `29` actuated DoFs. | `24` actuated DoFs (`zerojuhao/roboparty_train@ed0b933` MJCF; does not reproduce Newton physics or weights). |
| **Depth Contract** | `8 x 18 x 32` (`36x64` optical-z cropped `18:36, 16:48`, `3x3` Gaussian $\sigma=1$, `[0, 2.5] m` uint8). | `8 x 18 x 36` (`18,0,14,14` crop, `[0.1, 2.5] m`, RP1 camera mount & noise DR). |
| **Actor & Critic Specs** | `473-D` low-dim obs + `256-D` visual + `256-D` latent -> `29` actions; `6` Aux costs (`slippage -4`, `stumble -2`, etc.). | Shared `2048x6` actor/F widths adapted to `24` joints; `9` Aux terms (`PUFORewardsCfg`). |
| **Rates & Sensors** | `50 Hz` policy / `200 Hz` physics. Real G1 uses **RealSense D435i** (`480x270 @ 60 Hz`, `1600 us` exposure, gain `16`, IR `240`, `50 Hz` CPU depth encoder). | `50 Hz` policy / `200 Hz` physics; `0/5/10 ms` motor delay DR; `±10%` torque RFI; `±2 cm / ±[3,10,3]°` camera DR. |
| **Simulator & Validation** | **MJLab 1.4.0 / MuJoCo 3.8** (`PyTorch 2.7`, Python `3.10`); paper platform + 8-rank smoke + ONNX parity (`3.88e-6` policy, `1.91e-6` backward). | **MJLab 1.4.0 / MuJoCo 3.8**; GPU reset, 8-rank short smoke (`2,048` steps), and ONNX parity (`4.45e-6` policy, `2.63e-6` backward); long training & hardware pending. |

## Benchmark Numbers & Artifact Inventory (`literature-claim`)

### Simulation Benchmarks (`arXiv:2610.15833v1` Tables 1–2 & 11, MJLab/MuJoCo G1, 7 Terrains × 10 Rows)

| Method | Seen $E_{\mathrm{jpos}}$ (rad) $\downarrow$ | Seen $E_{\mathrm{vel}}$ (m/s) $\downarrow$ | Seen $E_{\mathrm{head}}$ ($^\circ$) $\downarrow$ | Seen $\mathrm{RR@5s}$ (%) $\uparrow$ | Unseen $E_{\mathrm{jpos}}$ (rad) $\downarrow$ | Unseen $E_{\mathrm{vel}}$ (m/s) $\downarrow$ | Unseen $E_{\mathrm{head}}$ ($^\circ$) $\downarrow$ | Unseen FS (cm) $\downarrow$ | Unseen $\mathrm{RR@5s}$ (%) $\uparrow$ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **P-BFM** | **`0.11 ± 0.04`** | `0.25 ± 0.12` | **`6.9 ± 5.4`** | **`41.2`** | **`0.13 ± 0.06`** | **`0.21 ± 0.12`** | **`6.7 ± 4.7`** | **`0.026 ± 0.016`** | **`61.4`** |
| **UFO** | `0.15 ± 0.06` | `0.65 ± 0.46` | `49.6 ± 29.3` | `3.4` | `0.16 ± 0.06` | `0.37 ± 0.27` | `28.9 ± 23.9` | `0.066 ± 0.047` | `16.6` |
| **PMT** *(seen: 1 clip)* | `0.21 ± 0.04` | **`0.20 ± 0.08`** | `8.8 ± 7.7` | `2.4` | `0.46 ± 0.09` | `0.86 ± 0.27` | `84.4 ± 22.5` | `0.205 ± 0.103` | `0.5` |
| **P-BFM w/o head** | `0.12 ± 0.04` | `0.28 ± 0.14` | `19.3 ± 14.2` | `20.7` | `0.13 ± 0.06` | `0.22 ± 0.12` | `14.6 ± 14.3` | `0.026 ± 0.018` | `39.5` |
| **P-BFM w/o vel** | `0.12 ± 0.04` | `0.41 ± 0.26` | `7.7 ± 6.9` | `22.4` | `0.13 ± 0.06` | `0.32 ± 0.19` | `6.3 ± 4.9` | `0.020 ± 0.012` | `42.9` |

- **Category-Balanced SOMA Recovery (Table 11, `255` segments)**: Macro-averaged `RR@3s / RR@5s`: `P-BFM` **`56.99% / 69.50%`** vs `UFO` (`22.50% / 28.38%`), `PMT` (`0.87% / 1.07%`), and `w/o Perception` (`54.64% / 66.04%`).
- **Real-World Unitree G1 + D435i Demos**: Paper Section 5.4 demonstrates qualitative zero-shot teleoperation on stairs/slopes (including fall recovery), dynamic cartwheels/dances on platforms, goal reaching (sit, lie down, stand, arm-raise across stairs/slopes/gaps), reward inference (`1 m/s`, `0.4 m` pelvis height on stairs), and kick/push terrain-aware recovery; no quantitative hardware trial statistics are reported.

### Released vs. Unshipped Artifacts
- **Released**: Full `Roboparty/P-BFM` training, `tracking`/`goal`/`reward` inference, terrain evaluation, ONNX export (`policy.onnx` bundling depth encoder + velocity estimator + obs norm + actor; separate `backward_encoder.onnx`), G1/RP1 configs, read-only `pbfm/perception/capture.py`, `scripts/download_data.sh` (G1 LaFAN on HF `xuewang/UFO-MotionData`), and ~200 MB browser WebAssembly/ONNX preview (`/interactive/`).
- **Unshipped**: **Pretrained checkpoints for local CLI inference/export** (users must train from scratch, and reward inference additionally requires saved replay shards); RP1 retargeted motion PKL & Newton RP1 weights; real-robot joint-command controller (camera preprocessing, temporal history, action scaling, and PD control must be implemented externally).
