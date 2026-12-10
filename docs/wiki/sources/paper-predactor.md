---
title: "Source Paper: PredActor (arXiv:2609.24840v3)"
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
  - "https://arxiv.org/abs/2609.24840"
  - "https://arxiv.org/html/2609.24840"
  - "../raw/articles/2026-12-10-party-os-predactor.md"
  - "../raw/papers/2026-12-10-predactor-paper.md"
sources_inaccessible: []
supersedes: []
superseded_by: null
repo_refs: {}
sources:
  - "../raw/papers/2026-12-10-predactor-paper.md"
related_adrs: []
relations:
  applies_to:
    - "../projects/predactor.md"
  depends_on: []
  uses:
    - "../sources/party-os-predactor.md"
  validates: []
  contradicts: []
---

# Source Paper: PredActor (`arXiv:2609.24840v3`)

Strictly single-source episodic paper card anchored to [2026-12-10-predactor-paper.md](../raw/papers/2026-12-10-predactor-paper.md), reconciling the bibliographic metadata and Stage 1 full-paper digest archived in [2026-12-10-party-os-predactor.md](../raw/articles/2026-12-10-party-os-predactor.md) (`evidence_tier: literature-claim`; no local simulation or hardware runs).

## Provenance

- **Raw Paper Receipt**: [2026-12-10-predactor-paper.md](../raw/papers/2026-12-10-predactor-paper.md)
- **Title & Authors**: *PredActor: Predictive Action Diffusion for Steerable Onboard Humanoid Control* — Lei Ye, Haibo Gao, Yitang Li, Peng Xu, Zetong Jing, Junhan Sun, Fanrong Dong, Ziqi Han, Xue Wang, Jianhua Sun, Cewu Lu, Hao Zhao, Liang Ding (`arXiv:2609.24840v3`, `v1` `2026-09-21`, `v3` `2026-10-05`).
- **Stage 1 Digest & Source Card**: [2026-12-10-party-os-predactor.md](../raw/articles/2026-12-10-party-os-predactor.md) and [Source: Party OS — PredActor](party-os-predactor.md).

## Key Paper Takeaways (`literature-claim`)

1. **Joint Predictive Action Diffusion + Dual Guidance**: Denoises `h=20` future internal states (`192-D -> 384-D` via $E$) and `29-D` actions from `96-D x 4` proprioceptive history (`50 Hz`) using Diffuse-CLoC asymmetric attention, uniting MotionCLIP CFG with differentiable state-trajectory Whole-Body Guidance (CG) without an external reference tracker or full-body state estimation.
2. **MuJoCo & Onboard Orin NX Benchmarks (Tables 2–4)**: Reaches `44/45` destination targets (`0.978 ± 0.038`), `0.539 ± 0.075` MotionCLIP retrieval (vs. `0.424` `DiffuseLoco`), and `16.790 ms` median / `19.383 ms` p95 full callback latency on Jetson Orin NX (`593/600` calls `<= 20 ms`) via `2`-step rolling NS-DDIM and delay coordinate $u$.
3. **Physical Unitree G1 Trials (Table 3)**: Reports `5/5` (`Stand -> Walk`, `Walk -> Jog`, `Stand -> Squat`) and `4/5` (`Squat -> Stand`, `Stand push`, `Walk push`) across 5-trial physical G1 evaluations.

## Related Wiki Pages

- [Source: Party OS — PredActor](party-os-predactor.md)
- [Project: PredActor (Predictive Action Diffusion)](../projects/predactor.md)
