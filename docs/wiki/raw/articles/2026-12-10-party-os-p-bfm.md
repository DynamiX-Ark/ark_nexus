# P-BFM Official Sources & Paper Digest (2026-12-10)

Sanitized immutable raw digest compiled on `2026-12-10` from official documentation, project web pages, and paper literature (no implementation source code inspected).

---

## 1. Sources Inspected

| Surface | URL | Status | Notes |
| --- | --- | --- | --- |
| GitHub Repo (`Roboparty/P-BFM`) | `https://github.com/Roboparty/P-BFM` (`main@6bbee90`, `2026-11-17`) | `200` | `fork=False`, `145` stars; `README.md`, `docs/TRAINING.md`, `docs/INFERENCE.md`, `docs/ARCHITECTURE.md`, `pbfm/data/robots/rp1/SOURCE.txt`, and `LICENSE` (CC BY-NC 4.0) read. |
| Official Project Website & Interactive Demo | `https://roboparty.github.io/P-BFM/` & `https://roboparty.github.io/P-BFM/interactive/` | `200` | Overview, method breakdown, video descriptions, and ~200 MB WebAssembly/ONNX browser policy demo page. |
| RoboParty Docs Portal | `https://roboparty.com/documents/party-os?doc=p-bfm&lang=en` | `200` | User guide detailing release boundaries, CSV/NPZ format, training, 38 reward tasks, depth contract, and ONNX export. |
| RoboParty Lab Project Page | `https://lab.roboparty.com/en/projects/p-bfm` | `200` | Technical narrative, ERI ablation summary, and evaluation protocol disclaimers. |
| arXiv Paper (`v1`, `2026-10-11`) | `https://arxiv.org/abs/2610.15833` & `https://arxiv.org/html/2610.15833` | `200` | Full paper HTML including Sections 1–6 and Appendix A (A.1–A.12). |

### Inaccessible / Unshipped External Items
- **Pretrained weights for local CLI inference/export**: Explicitly **not provided** in `Roboparty/P-BFM` or `roboparty.github.io/P-BFM/`; local inference (`pbfm.inference.{tracking,goal,reward}`) and ONNX export require user-trained checkpoints from running 8-GPU training (`192,020,480` steps). (The browser `/interactive/` page loads a ~200 MB WebAssembly/ONNX bundle in-browser for preview only.)
- **Real-robot low-level controller**: Excluded from `Roboparty/P-BFM` (`roboparty.com` and `docs/INFERENCE.md` note users must implement camera depth preprocessing, temporal buffers, context alignment, action scaling, and PD control).
- **RP1 motion PKL & trained RP1 weights**: `scripts/download_data.sh` downloads G1 LaFAN data (`xuewang/UFO-MotionData`) only; RP1 retargeted motions and Newton RP1 weights are not bundled.

---

## 2. Provenance, Licensing & Party OS Placement

- **Authors & Affiliations** (`arXiv:2610.15833v1`, ICLR 2027 submission noted in `Party_OS`): Xue Wang (USST / RoboPartyLab), Yitang Li (Tsinghua), Yiming Zhang (RoboPartyLab), Siqin Wang (USST), Junhan Sun (RoboPartyLab / Zhejiang), Zhihao Liu (RoboPartyLab / HIT), Yaojie Shen (RoboPartyLab / Zhejiang), Jingbo Yuan (RoboPartyLab), Hao Zhao (Tsinghua), Qingdu Li (USST).
- **Upstream Lineage & License**: Builds on `Roboparty/UFO`, retaining upstream **CC BY-NC 4.0** noncommercial license. RP1 24-DoF assets originate from `zerojuhao/roboparty_train` (`ed0b933f92c7adc5520d63603131cd8a91117214`, `robot_24dof.xml`) retaining `pbfm/data/robots/rp1/SOURCE_LICENSE`.
- **Party OS Classification**: **System 0** (*Physical Control*) -> **Interaction & Perception Infra** (*Perceptive BFM*).

---

## 3. Method Architecture (`arXiv:2610.15833v1`)

- **Intent–Realization Factorization**:
  - **Terrain-Agnostic Intent Space ($B_\phi$)**: `B(x)` (`527 -> 256 -> LN,tanh -> 256 -> 256`, $\ell_2$-normalized to $\sqrt{d}=16$, `d=256`) encodes proprioceptive + privileged body-state features **without** depth, terrain maps, or root instructions. Three inference prompts share this space: `8`-frame tracking window average, single goal pose $B_\phi(x^\star)$, and reward-weighted replay states $\sum r(x_i)B_\phi(x_i)$.
  - **Terrain-Aware Forward & Critics**: `F` (`2048` width, `4` branch + `6` trunk residual blocks, `2` members) and four ensemble scalar critics—$Q_D$ (`1024`, conditional motion prior over 40 flat-ground LaFAN sequences), $Q_A$ (`2048`, physical auxiliary costs), $Q_H$ (`1024`, heading), and $Q_V$ (`1024`, horizontal velocity)—consume `1,209-D` privileged observations (`463-D` body state, `273-D` terrain features, `3-D` GT velocity, plus proprioception/history/ERI).
- **Depth Perception & Velocity Estimator**:
  - `37`-frame depth buffer at `50 Hz` sampled every `5` frames (`K=8` frames at ages `35,30,...,0` with `0–1` frame episode offset). G1 crops `36x64` optical-z depth to `18x32` (`rows 18:36, cols 16:48`), Gaussian-smooths (`3x3`, $\sigma=1$), clips `[0, 2.5] m`, and quantizes to `uint8`.
  - Shared CNN (`1 -> 16 -> 32 -> 64`, `2x4` adaptive avg pool -> `512 -> 256`) + unidirectional GRU (`256-D`, zero initial state per window) outputs visual feature $h_t^v$.
  - **Velocity Estimator** (`721 -> 512 -> 256 -> 3`, ELU MLP) predicts yaw-frame 3D root velocity from `256` visual + `64` proprioception + `29` prev action + `372` 4-step history, supervised by ground-truth simulator velocity with stop-gradient before the actor (`473-D` low-dim actor input).
- **Explicit Root Instructions (ERI)**: Supplies relative heading $c_{h,t} = m_{h,t}[1-\cos(\Delta\psi_t), \sin(\Delta\psi_t)]^\top$ and heading-rotated planar velocity $c_{v,t} = [m_{v,t}R(-\psi_t)\mathbf{v}_{t,xy}^\star, m_{v,t}]^\top$ with validity masks $m_{h,t}, m_{v,t}\in\{0,1\}$ (valid zero velocity = stop; invalid = unconstrained).
- **Single-Stage Online Terrain Training**: `40` flat-ground LaFAN sequences act as behavioral priors and discriminator positives while the robot interacts online across `7` terrain families (`flat` 20%, `perlin_rough` 10%, `low_stairs_down` [outward ascent] 20%, `low_stairs_up` [outward descent] 20%, `low_platforms` 10%, `hf_pyramid_slope_inv` 10%, `boxes` 10%; `10` difficulty rows, `50x35 m` grid). Scale: `8x H200`, `1,024` envs/rank, `192,020,480` global steps (`~10 hours`).

---

## 4. Humanoid Physical Grounding

- **Unitree G1 (`g1_29dof.yaml`, Paper Default)**: `29` controlled joints, `8x18x32` depth (`89.51° x 58.29°` FOV), `6` Aux physical costs (`action rate -0.1`, `joint limit -10`, `impact -1`, `slippage -4`, `ankle roll -1`, `stumble -2`), `50 Hz` policy / `200 Hz` physics. Real-world deployment uses **RealSense D435i** (`480x270 @ 60 Hz`, exposure `1600 us`, gain `16`, IR power `240`, CPU depth encoder at `50 Hz`, zero-shot frozen transfer).
- **RoboParty RP1 (`rp1_24dof.yaml`, Repo Integration)**: `24` controlled joints (`zerojuhao/roboparty_train@ed0b933` MJCF, not reproducing Newton physics/weights), `8x18x36` depth (`18,0,14,14` crop, `[0.1, 2.5] m`), `9` Aux costs, DR (PD `0.7–1.3x`, mass/inertia `0.8–1.2x`, torso COM `±3 cm`, friction `0.3–1.7`, motor delay `0/5/10 ms`, torque RFI `±10%`, push `±1 m/s` / `±1 rad/s`, camera `±2 cm`, `±[3,10,3]°`). Only short/smoke 8-GPU checks (`2,048` steps) and ONNX parity (`4.45e-6` policy, `2.63e-6` backward) are recorded; long-run RP1 training & hardware validation remain pending.
- **Simulator & ONNX**: **MJLab 1.4.0 / MuJoCo 3.8** (`PyTorch 2.7`, Python `3.10`). Exported `policy.onnx` bundles depth encoder + velocity estimator + obs normalization + actor (without critics or simulator GT velocity); `backward_encoder.onnx` exports separately.

---

## 5. Reported Results (`arXiv:2610.15833v1` Tables 1, 2, 11)

- **Main Baseline Comparison (Table 1, 7 Terrains × 10 Rows, MJLab/MuJoCo)**:
  - **Seen (`40` LaFAN, `902` continuous segments / `862` recovery; `PMT` uses single released clip)**:
    - `P-BFM`: $E_{\mathrm{jpos}} = \mathbf{0.11 \pm 0.04}$ rad, $E_{\mathrm{vel}} = 0.25 \pm 0.12$ m/s, $E_{\mathrm{head}} = \mathbf{6.9 \pm 5.4^\circ}$, $\mathrm{FS} = \mathbf{0.043 \pm 0.026}$ cm, $\mathrm{RR@5s} = \mathbf{41.2\%}$.
    - `UFO`: `0.15 ± 0.06` rad, `0.65 ± 0.46` m/s, `49.6 ± 29.3°`, `0.092 ± 0.050` cm, `3.4%`.
    - `PMT`: `0.21 ± 0.04` rad, `0.20 ± 0.08` m/s, `8.8 ± 7.7°`, `0.078 ± 0.029` cm, `2.4%`.
  - **Unseen (`994` SOMA motions / `281` recovery segments)**:
    - `P-BFM`: $E_{\mathrm{jpos}} = \mathbf{0.13 \pm 0.06}$ rad, $E_{\mathrm{vel}} = \mathbf{0.21 \pm 0.12}$ m/s, $E_{\mathrm{head}} = \mathbf{6.7 \pm 4.7^\circ}$, $\mathrm{FS} = \mathbf{0.026 \pm 0.016}$ cm, $\mathrm{RR@5s} = \mathbf{61.4\%}$.
    - `UFO`: `0.16 ± 0.06` rad, `0.37 ± 0.27` m/s, `28.9 ± 23.9°`, `0.066 ± 0.047` cm, `16.6%`.
    - `PMT`: `0.46 ± 0.09` rad, `0.86 ± 0.27` m/s, `84.4 ± 22.5°`, `0.205 ± 0.103` cm, `0.5%`.
- **ERI Ablation (Table 2, Unseen SOMA)**: `w/o head` degrades $E_{\mathrm{head}}$ from `6.7°` to `14.6°` and `RR@5s` to `39.5%`; `w/o vel` degrades $E_{\mathrm{vel}}$ from `0.21` to `0.32 m/s` and `RR@5s` to `42.9%` (while $E_{\mathrm{jpos}} = 0.13$ rad remains constant).
- **Category-Balanced SOMA Recovery (Table 11, `255` segments)**: `RR@3s / RR@5s` macro averages: `P-BFM` **`56.99% / 69.50%`** vs `UFO` `22.50% / 28.38%`, `PMT` `0.87% / 1.07%`, `w/o Perception` `54.64% / 66.04%`.
- **Real-World Unitree G1 + D435i Demos**: Qualitative zero-shot demos for stair/slope teleoperation (with fall recovery), platform cartwheels/dances, goal reaching (sit, lie down, stand, raise arms on stairs/slopes/gaps), reward inference (`1 m/s`, `0.4 m` height on stairs), and kick/push recovery near obstacles/stairs; no quantitative real-world success statistics are reported.
