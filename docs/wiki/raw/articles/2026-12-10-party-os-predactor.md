# PredActor Official Sources & Paper Digest (2026-12-10)

Sanitized immutable raw digest compiled on `2026-12-10` from official documentation, project web pages, and paper literature (no implementation source code inspected).

---

## 1. Sources Inspected

| Surface | URL | Status | Notes |
| --- | --- | --- | --- |
| GitHub Fork (`Roboparty/PredActor`) | `https://github.com/Roboparty/PredActor` (`master@ffabd76`, `2026-10-23`) | `200` | `fork=True`, `6` stars, `ahead=0 / behind=0` (`identical`) vs `MasterYip/PredActor`; MIT License. |
| GitHub Upstream (`MasterYip/PredActor`) | `https://github.com/MasterYip/PredActor` (`master@ffabd76`, `2026-10-23`) | `200` | `121` stars; `README.md`, `docs/training.md`, and `PredActor/diffusion_deploy/doc/DEPLOYMENT.md` read. |
| Official Project Website | `https://masteryip.github.io/predactor.github.io/` | `200` | Full method summary, hardware/simulation demo descriptions, and benchmark highlights. |
| RoboParty Docs Portal | `https://roboparty.com/documents/party-os?doc=predactor&lang=en` | `200` | User guide covering evaluation, collection (`IsaacLab`), MotionCLIP dyeing, and BC training. |
| RoboParty Lab Project Page | `https://lab.roboparty.com/en/projects/predactor` | `200` | Technical narrative, RP1 status note, and experimental interpretation boundaries. |
| arXiv Paper (`v3`, `2026-10-05`) | `https://arxiv.org/abs/2609.24840` & `https://arxiv.org/html/2609.24840` | `200` | Full paper HTML including Section 3, Section 4, and Appendices A–D. |

### Inaccessible / Unchecked External Items
- Hugging Face weights/dataset contents (`https://huggingface.co/MasterYip/PredActor_Artifacts`) were not downloaded locally (referenced metadata and file sizes recorded from `roboparty.com` and `README.md`).
- DAgger data-aggregation pipeline is unchecked (`[ ] DAgger`) in the repository release checklist and noted as unreleased in `roboparty.com`.

---

## 2. Provenance, Licensing & Party OS Placement

- **Authors & Affiliations** (`arXiv:2609.24840v3` / README): Lei Ye, Haibo Gao, Yitang Li, Peng Xu, Zetong Jing, Junhan Sun, Fanrong Dong, Ziqi Han, Xue Wang, Jianhua Sun, Cewu Lu, Hao Zhao, Liang Ding — across Harbin Institute of Technology, Shanghai Innovation Institute, RoboParty Lab, Tsinghua University, Shanghai Jiao Tong University, HexLab, and SFTR.
- **License**: **MIT License** (`Roboparty/PredActor` and `MasterYip/PredActor`).
- **Party OS Classification**: **System 0** (*Physical Control*) -> **Motion Control Infra** (*Action-level diffusion policy*, `NEW` in `Roboparty/Party_OS`).
- **Cross-Source Release Discrepancy**:
  - `roboparty.com/documents/party-os?doc=predactor&lang=en` (last synced ~`2026-10-20`) states that *"DAgger data aggregation and real-robot deployment code are not yet released."*
  - Three days later, `MasterYip/PredActor` / `Roboparty/PredActor` (`master@ffabd76`, `2026-10-23`) shipped `PredActor/diffusion_deploy/` (C++ LibTorch runtime, exporter, G1 assets, Unitree SDK2/MuJoCo sim2sim runbooks), marking Evaluation, Data collection & labeling, BC training, and Deployment as `[x]` while leaving `[ ] DAgger` unchecked.

---

## 3. Method Architecture & Problem Formulation (`arXiv:2609.24840v3`)

- **Core Paradigm (Predictive Action Diffusion)**: Instead of a hierarchical generator–tracker (which risks dynamically infeasible reference motions) or action-only diffusion (which lacks an explicit future-state trajectory for test-time steering), PredActor jointly denoises an `h=20`-step future state trajectory $\hat{\mathbf{s}}^0 \in \mathbb{R}^{h \times d_s}$ and action trajectory $\hat{\mathbf{a}}^0 \in \mathbb{R}^{h \times d_a}$ conditioned on proprioceptive observation history $\mathbf{o}_{t-\ell+1:t}$ ($\ell=4$) and optional task context $\mathbf{z}$ (`512-D` MotionCLIP text embedding).
- **Predicted States Stay Internal**: Future states are never passed to a separate reference tracker; only the selected joint action $\mathbf{a}_t$ is sent to the low-level joint PD controller. External full-body state estimation is not required as a policy input at deployment (`s` stream is initialized from Gaussian noise and co-denoised).
- **Backbone**: Interleaved state–action tokens $[s^{\mathrm{tok}}_1, a^{\mathrm{tok}}_1, \ldots, s^{\mathrm{tok}}_h, a^{\mathrm{tok}}_h]$ in a Transformer decoder (`2` decoder layers, `4` attention heads, `256-D` embedding in the reference profile) with Diffuse-CLoC asymmetric self-attention (state queries attend to state tokens only; action queries attend causally to both streams) plus cross-attention to encoded observation/task conditioning memory $\mathbf{C}$. A fixed profile-driven emphasis projection $E$ maps `192-D` physical state to `384-D` model state (pseudoinverse $E^\dagger$ after prediction).
- **Dual Guidance**:
  - **CFG (Classifier-Free Guidance)**: Mixes conditional and null text predictions to strengthen learned task semantics (e.g., `stand`, `walk`, `jog`, `run`, `squat down`, `jump up`, `raise hand`, `kick`) and supports semantic interpolation between condition embeddings.
  - **CG (Classifier Guidance / Whole-Body Guidance, WBG)**: Applies analytic differentiable test-time cost gradients $\nabla_{\hat{\mathbf{s}}^0}\mathcal{J}(\hat{\mathbf{s}}^0; \mathbf{g})$ to predicted future states (target `vx`, `vy`, `wz`, pelvis height, or destination tracking) before the reverse DDIM step; updated states steer subsequent action predictions through state-to-action attention in the next denoising step (`1` backbone forward per DDIM step, `2` forwards total).
- **Training & Data Pipeline**:
  - `152` G1-retargeted ACCAD motions (`~87 MB`), BABEL labels encoded with MotionCLIP (`g1-model-xyz-clip`, `542.7 MB`), and a frozen `RLTracker` teacher (`87.4 MB`) rolled out in **Isaac Sim 4.5.0 / Isaac Lab v2.1.0** (`1,000` envs, `50` rollouts/motion -> `7,600` episodes) under observation noise, OU action noise (`sigma=0.2`), and pushes.
  - Joint reconstruction loss supervises clean actions, consecutive action differences ($\Delta \mathbf{a}_i^0$), and future body states ($\mathbf{s}_i^0$). Paper Section 3.2 describes a DAgger-style trajectory-shooting loop (`𝒟_{j+1}`), though DAgger code remains unchecked in the public release.
- **Rolling Onboard Inference**:
  - Uses `2`-step deterministic **NS-DDIM** ($\eta=0$) with a schedule-matched `(K, h)` per-position reuse matrix $S, S'$, carrying partially denoised horizons across `50 Hz` control ticks and adding fresh noise only to newly exposed tail slots.
  - Delay coordinate $u = (n_{\mathrm{obs}} - 1) + \delta / \Delta t$ linearly interpolates adjacent clean action slots to compensate actuation latency.
  - C++ LibTorch optimizations (`all-QKV` packing, condition cache, DDIM schedule precomputation, stacked-axis WBG, LibTorch inference mode) preserve output within `< 1.073e-6` drift.

---

## 4. Physical Grounding & Interfaces

- **Embodiment**: **Unitree G1** (`29` actuated joints, `30` bodies). `lab.roboparty.com` explicitly notes PredActor has **not** yet been deployed or tested on RoboParty RP1.
- **Rates & Horizon**: `50 Hz` control rate (`20 ms` budget); `h=20` future prediction steps (`0.4 s`); `5` DDIM steps in the released Web UI config `g1prdp_cond_diffuse.yaml` (`PDP051`, `49.2 MB`) vs `2` NS-DDIM steps in the paper's Jetson Orin NX deployment profile (`FP32`, `use_fk: false`).
- **Deployable Observation (`96-D` per step, `4`-step history)**: Joint positions (`29`), joint velocities (`29`), projected gravity (`3`), base angular velocity (`3`), previous action (`29`), base linear velocity (`3`). Text-conditioned config adds `512-D` MotionCLIP latent (`608-D` condition).
- **Internal Physical State (`192-D` -> `384-D` emphasis-projected)**: Local body positions (`30 x 3 = 90`), local body linear velocities (`30 x 3 = 90`), root position (`3`), root orientation (`3`), root linear velocity (`3`), root angular velocity (`3`).
- **Action (`29-D`)**: Joint targets sent to PD controller.

---

## 5. Reported Simulation & Hardware Results (`arXiv:2609.24840v3`)

### Simulation Comparison (Paper Table 2, Calibrated MuJoCo, 3 Seeds `92025/92026/92027`)
- **PredActor (full)**: Jerk RMS `16.810 ± 1.409` ($10^3\text{ s}^{-3}$), RTX 4090 actor latency (`B=5`) `1.321 ± 0.011 ms`, push survival (`100–500 N`, `0.5 s`, `300/300`) `0.511 ± 0.030`, destination arrival (`45/45` trials, `<= 0.6 m` within `20 s`) `0.978 ± 0.038` (`44/45` targets reached, last-valid err `0.605 ± 0.029 m`), text survival (`135/135`) `0.888 ± 0.068`, MotionCLIP text retrieval (`119/135` eligible) `0.539 ± 0.075`.
- **DiffuseLoco w TextCFG**: Jerk `15.899 ± 6.870`, latency `12.141 ± 0.145 ms`, push survival `0.563 ± 0.009`, destination `N/A`, text survival `0.947 ± 0.047`, text retrieval (`126/135`) `0.424 ± 0.159`.
- **CLoC+FK w TextCFG**: Jerk `101.682 ± 2.110`, latency `8.788 ± 0.141 ms`, push survival `0.296 ± 0.020`, destination arrival `0.333 ± 0.067`, text survival `0.782 ± 0.033`, text retrieval (`103/135`) `0.416 ± 0.106`.
- **PredActor w/o state** (action-only ablation): Push survival `0.487 ± 0.033`, destination `N/A`, text survival `0.778 ± 0.145`, text retrieval (`98/135`) `0.397 ± 0.023`.

### Onboard Timing & Physical Unitree G1 Trials (Paper Tables 3–4, Orin NX)
- **Jetson Orin NX Timing (`B=1`, `FP32`, `NS-DDIM2`, WBG on, zero-actuation offline callback)**: Frozen actor (`E_0`) reaches `13.175 ms` p50 / `13.400 ms` p95 (from `21.461 ms` structural baseline); complete callback-to-host (`E_2`) achieves **`16.790 ms` p50**, **`19.383 ms` p95**, with **`593/600` calls `<= 20 ms`** (`7/600` overruns).
- **Physical Unitree G1 Trials (Table 3, 5 trials/setting)**: `Stand -> Walk` `5/5`, `Walk -> Jog` `5/5`, `Stand -> Squat` `5/5`, `Squat -> Stand` `4/5`, `Stand push` `4/5`, `Walk push` `4/5`. Qualitative outdoor steering video uses `wz` enabled with `vx`/`vy` disabled.
