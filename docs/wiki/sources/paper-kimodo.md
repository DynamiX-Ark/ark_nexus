---
title: "Source: Paper — Kimodo (arXiv:2603.15546, 2026-12-10)"
type: source
status: active
confidence: high
evidence_tier: literature-claim
created: 2026-12-10
updated: 2026-12-10
last_verified: 2026-12-10
verified_at: 2026-12-10
maturity: "upstream-fork"
sources_read:
  - "https://arxiv.org/abs/2603.15546"
  - "https://arxiv.org/html/2603.15546v1"
  - "https://research.nvidia.com/labs/sil/projects/kimodo/"
  - "https://github.com/nv-tlabs/kimodo (README/metadata only; implementation code not inspected)"
sources_inaccessible: []
supersedes: []
superseded_by: null
repo_refs: {}
sources:
  - "../raw/papers/2026-12-10-kimodo-paper.md"
related_adrs: []
relations:
  applies_to: []
  depends_on: []
  uses: []
  validates: []
  contradicts: []
---

# Source: Paper — Kimodo (arXiv:2603.15546, 2026-12-10)

Strictly factual single-source episodic card compiled from [2026-12-10-kimodo-paper.md](../raw/papers/2026-12-10-kimodo-paper.md) without inspecting repository implementation source code.

## Provenance

- **Raw Receipt**: [2026-12-10-kimodo-paper.md](../raw/papers/2026-12-10-kimodo-paper.md)
- **Paper**: *Kimodo: Scaling Controllable Human Motion Generation*, Davis Rempe*, Mathis Petrovich*, Ye Yuan et al. (NVIDIA), `arXiv:2603.15546v1` (`2026-03-16`).
- **Project & Upstream Repo**: `https://research.nvidia.com/labs/sil/projects/kimodo/`, `https://github.com/nv-tlabs/kimodo` (`Apache-2.0`, `4,577`★ as of `2026-12-10`, SOMA & Unitree G1 checkpoints + Viser interactive authoring demo).
- **Party OS / Ark Nexus Status**: Absent from all official RoboParty Party OS surfaces (`Party_OS@e89f186`, `roboparty.com`, `lab.roboparty.com/en/projects/kimodo -> 404`); mapped onto Party OS's legacy `generate` slot in Ark Nexus `roadmap/README.md` with no local Ark Nexus module code.

## Key Takeaways Extracted

1. **700-Hour Optical Mocap Scale & Multi-Skeleton Retargeting**: Trained on **Bones Rigplay** (`700` hours, `170` subjects, body-only `27`-joint native skeleton, retargeted via `NVIDIA/soma-retargeter` to SOMA, Unitree G1, and SMPL-X), augmented with `Qwen3-32B` prompt paraphrases and diffusion-stitched clip transitions.
2. **Global-Root / Body Representation & Interleaved Two-Stage Denoiser**: Encodes smoothed global root $\mathbf{r}^{\mathrm{glob}}=[\mathbf{r}^p,\mathbf{r}^a]$ alongside uncanonicalized global joint rotations (`6D`), positions, velocities, and 4 foot-contact labels. At every diffusion step, Stage 1 predicts $\hat{\mathbf{r}}^{\mathrm{glob}}_0$, converts it via finite differences to invariant $\hat{\mathbf{r}}^{\mathrm{local}}_0$, and Stage 2 predicts body $\hat{\mathbf{b}}_0$ (`282M` total parameters across `16`-layer, `8`-head, `1024`-dim transformers, conditioned on `4096-D` LLM2Vec text, `2-D` heading, and $P=49$ zero-register tokens).
3. **Direct Imputation & Dual-Phase Curriculum**: Overwrites $\tilde{\mathbf{x}}_t = \mathbf{m}\odot\mathbf{x}_{\mathrm{tgt}} + (1-\mathbf{m})\odot\mathbf{x}_t$ for full-body keyframes, sparse hand/foot end-effector pos/rot, 2D waypoints, dense 2D paths, and foot contacts, trained in 2 phases (`500k` text-only + `500k` text+constraints, `Adam-atan2`, batch `2048` on `16` A100 GPUs). Generates `<=10 s` motions at `30` fps via `100`-step DDIM with decomposed CFG ($w_{\mathrm{text}}=2, w_{\mathrm{constr}}=2$) in `2–5 s` on RTX 3090 (offline authoring).
4. **Benchmarks, Scaling & G1 Tracking**: On SOMA `30` fps (no post-processing), achieves `3.21 cm` full-body error, `3.63 cm` / `6.88 deg` end-effector error, and `3.63 cm` 2D root error. On `20` fps Rigplay (`Table 1–2`), two-stage decomposition cuts foot skate (`7.59 -> 3.87 cm/s`) and full-body constraint error (`8.37 -> 2.67 cm`) vs one-stage; scaling to `16` GPUs (`batch=2048`) reaches `73.6` R@3, `1.61` FID, and `2.33 cm` full-body error. G1-retargeted Kimodo outputs are tracked via ProtoMotions and deployed to a physical Unitree G1 (Fig. 6).

## Wiki Pages Updated

- [Project: Broader DynamiX Ark Humanoid Research Tracks](../projects/humanoid-research-tracks.md)
