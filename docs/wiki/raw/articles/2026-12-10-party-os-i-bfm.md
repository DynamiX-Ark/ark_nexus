# I-BFM Official Sources & Paper Digest (2026-12-10)

Sanitized immutable raw digest compiled on `2026-12-10` from official documentation, project web pages, and paper literature (no implementation source code inspected).

---

## 1. Sources Inspected

| Surface | URL | Status | Notes |
| --- | --- | --- | --- |
| GitHub Repo (`Roboparty/I-BFM-Code`) | `https://github.com/Roboparty/I-BFM-Code` (`main@4f19b33`, `2026-11-19`) | `200` | `fork=False`, `89` stars; `README.md`, `ibfm/docs/RP1_TRAINING.md`, `deploy/g1_carry_box_166m/README.md`, and `LICENSE` (CC BY-NC 4.0) read. |
| Upstream Reference (`LeCAR-Lab/BFM-Zero`) | `https://github.com/LeCAR-Lab/BFM-Zero` | `200` | Linked upstream foundation (`arXiv:2511.04131`, `README.md` read). |
| Official Project Website | `https://iamhardworking.github.io/I-BFM/` | `200` | Interactive MuJoCo previews, LOGO summary, robustness tables, and hardware videos. |
| RoboParty Docs Portal | `https://roboparty.com/documents/party-os?doc=i-bfm&lang=en` | `200` | User guide for G1 Carry/Push/Kick simulation tasks, training, and reward inference. |
| RoboParty Lab Project Page | `https://lab.roboparty.com/en/projects/i-bfm` | `200` | Technical narrative, protocol notes, and future work limitations. |
| arXiv Paper (`v1`, `2026-10-05`) | `https://arxiv.org/abs/2610.06129` & `https://arxiv.org/html/2610.06129` | `200` | Full paper HTML including Sections I–VI and Appendix A. |

### Inaccessible / Unshipped External Items
- Hugging Face replay buffer (`https://huggingface.co/datasets/HanSj77/I-BFM-166560M-replay-buffer`, 8 shards, `~210 GiB`) and Git LFS checkpoint weights (`checkpoints/ibfm-166m/`, `~3.4 GB`) were not downloaded locally.
- Vendor LuMo motion-capture Python protobuf module (`LusterFrameStruct_pb2.py`) is unbundled for real-robot Carry Box deployment.
- RP1 `249,839,616`-step checkpoint, inferred RP1 latents, and the six prepared RP1 `.pkl` caches (`1,171,419,979` bytes) are not bundled in `Roboparty/I-BFM-Code`.
- `humanoidverse/data/examples/g1_robot_state_sample.csv` referenced by `scripts/smoke_release.sh` is absent from the repository (`roboparty.com` doc note).

---

## 2. Provenance, Licensing & Party OS Placement

- **Authors & Affiliations** (`arXiv:2610.06129v1`): Ziqi Han (Tongji), Yitang Li (Tsinghua), Junhan Sun (Zhejiang), Fanrong Dong (Zhejiang), Yaojie Shen (RoboParty Lab), Lei Ye (HIT), Zetong Jing (Zhejiang), Yongqi Zhang (RoboParty Lab / ShanghaiTech), Yiming Zhang (RoboParty Lab), Xue Wang (RoboParty Lab), Hao Zhao (Tsinghua / RoboParty Lab).
- **Upstream Lineage & License**: Builds on `LeCAR-Lab/BFM-Zero` (`arXiv:2511.04131`, `humanoidverse`) and `MJLab 1.4.0` / `MuJoCo 3.8`; `deploy/g1_carry_box_166m/README.md` attributes `Roboparty/UFO` as the deployment package base. Retains upstream **CC BY-NC 4.0** noncommercial license.
- **Party OS Classification**: **System 0** (*Physical Control*) -> **Interaction & Perception Infra** (*Interaction BFM*).
- **Cross-Source Release Discrepancy (Deployment & RP1)**:
  - `roboparty.com/documents/party-os?doc=i-bfm&lang=en` states *"The repository does not include real-robot deployment software."*
  - `Roboparty/I-BFM-Code` (`main@4f19b33`, `2026-11-19`) subsequently added `deploy/g1_carry_box_166m/` (G1 29-DoF Carry Box ONNX actor for checkpoint `166,559,744`, `solve_close` latents, CycloneDDS/Unitree SDK2 workstation scripts, and LuMo MoCap interface) and `ibfm/docs/RP1_TRAINING.md` (RP1 28-DoF official-PD training config + `carry-box.mp4` sim video). Push Box, Kick Box, and RP1 real-robot deployment packages remain excluded.

---

## 3. Method Architecture (`arXiv:2610.06129v1`)

- **Coupled Interaction State**: Extends body-centric BFMs to $s_t = (s_t^{\mathrm{hum}}, s_t^{\mathrm{obj}}, s_t^{\mathrm{con}}, s_t^{\mathrm{id}})$: humanoid proprioception $s^{\mathrm{hum}}$, object pose/velocity/goal displacement/presence indicator $s^{\mathrm{obj}}$, and bilateral hand–object contact indicators, hand positions, and hand-to-object displacement vectors $s^{\mathrm{con}}$. Carry, push, and kick share one task ID; locomotion data zeros out object/contact entries.
- **Unsupervised FB Pretraining**: Learns forward $F_\phi(s, a, z)$ and backward $B_\psi(s)$ maps over `256-D` sphere latents ($r = \sqrt{d} = 16$) jointly with a conditional discriminator $Q_D$ and auxiliary interaction critic $Q_{\mathrm{aux}}$ ($\mathcal{L}_{\mathrm{FB}} + \lambda_D \mathcal{L}_D + \lambda_{\mathrm{aux}} \mathcal{L}_{\mathrm{aux}}$). Pretraining mixes online simulation exploration with `30%` LaFAN, `40%` OmniRetarget Carry Box, and `30%` OmniRetarget Kick Box priors.
- **LOGO (Local–Goal Objective Geometry Operator)**: Motivated by `INTACT` (`arXiv:2607.26056`), avoids averaging future backward features over an `8`-step window (which blurs immediate transitions). Instead, projects $z_{\mathrm{local}} = \mathcal{P}(B_\psi(s_{t+1}))$ and $z_{\mathrm{goal}} = \mathcal{P}(B_\psi(s_{t+H}))$ ($H=8$) onto the tangent plane at $z_t$ via spherical log-map $m_t(z_\star) = \operatorname{Log}_{z_t}(z_\star)$, training a single shared actor with $\mathcal{L}_{\mathrm{LOGO}} = \mathcal{L}_{\mathrm{base}} + \beta(\frac{4}{7}\mathcal{L}_{\mathrm{local}} + \frac{3}{7}\mathcal{L}_{\mathrm{goal}})$ ($\beta=0.005$, sphere-log mode `actor`).
- **Reward Inference & Task Chaining**: Computes $z_r = \mathcal{P}(\frac{1}{N}\sum B_\psi(s_i) r(s_i))$ over replay samples (`150,000` default) without policy retraining. Per-task controllers switch pre-inferred phase latents (approach, align, lift, carry, place, recover) in closed loop.

---

## 4. Humanoid Physical Grounding

- **Unitree G1 (`29` DoF)**: `configs/robots/g1_29dof.yaml`. Training: `8x H200`, `1,024` envs/GPU, `5.12M` replay/GPU, `250M` target steps (`166,559,744`-step checkpoint released). DR: box `0.7 kg` (`0.5–1.0 kg`), PD `0.75–1.25x`, delay `0–1` step (`20 ms`), foot friction `0.4–1.25`. Deployed Carry actor (`deploy/g1_carry_box_166m/`) takes **`1,252` inputs**, outputs **`29` actions** at **`50 Hz`** (`0.005 s` physics step in eval), requiring external **LuMo motion capture** for root and box poses (`0.35 m` cube, `0.7 kg`).
- **RoboParty RP1 (`28` DoF)**: `configs/robots/rp1_28dof_official_pd.yaml` (`rp1_3_2` XML), official PD gains mapped from 24-DoF `Roboparty/robolab@45cdc13` (`kp=120/35/25/12.5`, `kd=7.5/2.5/1.5/0.75`), `3,549` motions (`1,692` LAFAN, `1,358` Carry, `499` Kick, `30/40/30`), `512` envs/GPU, `250M` steps, `1.25 kg` nominal box (`0.8–1.2x`), `2 cm / 2 deg` object pose error. Simulation video `assets/rp1/carry-box.mp4` (`44 s`, step `249,839,616`, `0.35 m / 0.7 kg` box, `0.40 m` tolerance, 5 deterministic sims passed).
- **Simulator**: **MJLab 1.4.0 / MuJoCo 3.8** (`PyTorch 2.7`, Python `3.10`).

---

## 5. Reported Results & Internal Discrepancies (`literature-claim`)

### Simulation Benchmarks (`arXiv:2610.06129v1` Table I, `3 x 100` Episodes, `60 s` Max, `0.2 m` Success)
- **Carry Box** (`0.15–0.8 m` cross-height): **I-BFM `94.3 ± 3.1%` SR**, **`0.15 ± 0.02 m`** $E_{\mathrm{obj}}$ (Section V-B prose writes `0.11 m`, whereas Table I and Table II write `0.15 m`), **`91.0 ± 1.0%` SR-O** (`200 N` downward box force, `0.2 s`), **`89.3 ± 1.5%` SR-R** (`2,000 N` downward pelvis force, `0.3 s`). Baselines: `OmniContact` (`92.7%` SR, `0.19 m`, `60.0%` SR-O, `1.3%` SR-R), `PhysHSI` (`37.7%` / `1.0%` / `0.0%`), `LessMimic` (`26.0%` / `7.0%` / `2.7%`).
- **Push Box**: Paper Table I reports **I-BFM `75.0 ± 6.6%` SR**, `0.31 ± 0.05 m`, `46.0 ± 4.4%` SR-O, `74.3 ± 5.8%` SR-R (vs `OmniContact` `42.0%` / `40.0%` / `2.7%`; `LessMimic` `1.7%`). **Discrepancy**: Project website (`iamhardworking.github.io/I-BFM/`) and `roboparty.com` report **`90.00%` / `85.33%` / `84.67%`**.
- **Kick Box**: Paper Table I reports **I-BFM `70.0 ± 3.6%` SR**, `0.28 ± 0.03 m`, `57.3 ± 7.6%` SR-O, `60.0 ± 8.7%` SR-R (vs `OmniContact` `1.3%` / `0.0%` / `0.0%`). **Discrepancy**: Project website and `roboparty.com` report **`81.67%` / `79.67%` / `86.67%`**.
- **LOGO Ablation (Table II, Carry Box)**: Full I-BFM **`94.3%` SR, `0.15 m` $E_{\mathrm{obj}}$, `1.02` $E_{\mathrm{jpos}}$, `126.9` $E_{\mathrm{vel}}$** vs `I-BFM w/o LOGO` (8-step average): **`51.0%` SR, `0.33 m` $E_{\mathrm{obj}}$, `1.06` $E_{\mathrm{jpos}}$, `129.7` $E_{\mathrm{vel}}$**.
- **Physical Unitree G1 Demos**: Qualitative videos on `0.35 m` / `0.7 kg` box at `50 Hz` with external LuMo MoCap show Carry failure recovery, external push recovery, Push, Kick, stylistic box carry/rotation, and `push-carry-place` skill chaining; no quantitative multi-trial hardware success rate is reported.
