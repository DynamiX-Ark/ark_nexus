---
title: "Source Paper: RoboRAS (arXiv:2612.12589v1)"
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
  - "https://arxiv.org/abs/2612.12589"
  - "https://arxiv.org/html/2612.12589v1"
  - "../raw/articles/2026-12-10-party-os-roboras.md"
  - "../raw/papers/2026-12-10-roboras-paper.md"
sources_inaccessible: []
supersedes: []
superseded_by: null
repo_refs: {}
sources:
  - "../raw/papers/2026-12-10-roboras-paper.md"
related_adrs: []
relations:
  applies_to:
    - "../projects/roboras.md"
  depends_on: []
  uses:
    - "../sources/party-os-roboras.md"
  validates: []
  contradicts: []
---

# Source Paper: RoboRAS (`arXiv:2612.12589v1`)

Strictly single-source episodic paper card anchored to [2026-12-10-roboras-paper.md](../raw/papers/2026-12-10-roboras-paper.md), reconciling the bibliographic metadata and Stage 1 full-paper digest archived in [2026-12-10-party-os-roboras.md](../raw/articles/2026-12-10-party-os-roboras.md) (`evidence_tier: literature-claim`; no local simulation or hardware runs).

## Provenance

- **Raw Paper Receipt**: [2026-12-10-roboras-paper.md](../raw/papers/2026-12-10-roboras-paper.md)
- **Title & Authors**: *RoboRAS: A Unified Calibration and Domain Randomization System for Zero-Shot Sim-to-Real* — Zengxiang Huang, Zhexiong Wang, Zhengyi Fang, Yuchen Bian, Hanbing Zhang, Qimai Yan, Guangxin Yang, Shengze Xu, Jianjie Chen, Haoyang Luo, Mingzhe Liu, Haifeng Zhang, Qiaozhi Wang (`arXiv:2612.12589v1`, `2026-12-08`).
- **Stage 1 Digest & Source Card**: [2026-12-10-party-os-roboras.md](../raw/articles/2026-12-10-party-os-roboras.md) and [Source: Party OS RoboRAS](party-os-roboras.md).

## Key Paper Takeaways (`literature-claim`)

1. **Product-Manifold Calibration & Godambe Covariance**: Splits unknowns into static manifold $\mathcal{M}$ and discrete-delay + continuous actuator dynamics; separates per-pixel homography noise from pose-level biases via two-level Godambe sandwich covariance $V_s = A^{-1}(B + I_P)A^{-1}$, restoring 90% held-out coverage from `<2%` to `93.3%` overall (`97.0%` RP1 camera, `87.5%` RP1 dynamics).
2. **SAEP & Tuning-Free DR Bound**: Folds non-tunable hardware parameters $\psi$ into simulator-tunable $\theta$ via workspace-weighted $K$, achieving optimal real-world transfer bound $S_{\mathrm{LB}}^{\mathrm{geom}}(\gamma)$ at $\gamma = 1$ without manual DR tuning.
3. **RP1 & Piper Benchmarks (Tables 1–3, Fig. 1)**: Cuts RP1 static reprojection/flange errors (`7.53 px / 2.36 px / 6.87 mm`), achieves `1.03 mrad` dynamic tracking on RP1 (`140 -> 22` SAEP reduction), and yields `88%` zero-shot ACT pick-and-place success across `100` AgileX Piper trials.

## Related Wiki Pages

- [Source: Party OS RoboRAS](party-os-roboras.md)
- [Party OS: RoboRAS (Unified Calibration & SAEP Domain Randomization)](../projects/roboras.md)
