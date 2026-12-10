---
title: "Source Paper: P-BFM (arXiv:2610.15833v1)"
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
  - "https://arxiv.org/abs/2610.15833"
  - "https://arxiv.org/html/2610.15833"
  - "../raw/articles/2026-12-10-party-os-p-bfm.md"
  - "../raw/papers/2026-12-10-p-bfm-paper.md"
sources_inaccessible: []
supersedes: []
superseded_by: null
repo_refs: {}
sources:
  - "../raw/papers/2026-12-10-p-bfm-paper.md"
related_adrs: []
relations:
  applies_to:
    - "../projects/p-bfm.md"
  depends_on: []
  uses:
    - "../sources/party-os-p-bfm.md"
  validates: []
  contradicts: []
---

# Source Paper: P-BFM (`arXiv:2610.15833v1`)

Strictly single-source episodic paper card anchored to [2026-12-10-p-bfm-paper.md](../raw/papers/2026-12-10-p-bfm-paper.md), reconciling the bibliographic metadata and Stage 1 full-paper digest archived in [2026-12-10-party-os-p-bfm.md](../raw/articles/2026-12-10-party-os-p-bfm.md) (`evidence_tier: literature-claim`; no local simulation or hardware runs).

## Provenance

- **Raw Paper Receipt**: [2026-12-10-p-bfm-paper.md](../raw/papers/2026-12-10-p-bfm-paper.md)
- **Title & Authors**: *P-BFM: Perceptive Behavioral Foundation Models for Humanoid Control via Unsupervised Reinforcement Learning* — Xue Wang, Yitang Li, Yiming Zhang, Siqin Wang, Junhan Sun, Zhihao Liu, Yaojie Shen, Jingbo Yuan, Hao Zhao, Qingdu Li (`arXiv:2610.15833v1`, `2026-10-11`).
- **Stage 1 Digest & Source Card**: [2026-12-10-party-os-p-bfm.md](../raw/articles/2026-12-10-party-os-p-bfm.md) and [Source: Party OS — P-BFM](party-os-p-bfm.md).

## Key Paper Takeaways (`literature-claim`)

1. **Intent–Realization Factorization + ERI**: Separates a terrain-agnostic backward intent space $B_\phi$ (`527 -> 256 -> 256 -> 256`, $\sqrt{d}=16$) from a perceptive policy conditioned on `8x18x32` depth (`CNN + 256-D GRU`), a `721 -> 512 -> 256 -> 3` velocity estimator, and Explicit Root Instructions (ERI) with dedicated heading/velocity critics $Q_H, Q_V$ alongside $Q_D, Q_A$.
2. **Terrain Benchmarks (Tables 1, 2, 11)**: Trained online across `7` terrain families using only `40` flat-ground LaFAN sequences, achieving `0.13 rad` joint error, `6.7 deg` heading error, `0.026 cm` foot slip, and `61.4%` `RR@5s` on unseen SOMA motions (vs. `16.6%` UFO and `0.5%` PMT), and `56.99% / 69.50%` macro `RR@3s / RR@5s` on `255` category-balanced recovery segments.
3. **Unitree G1 + D435i Transfer**: Demonstrates qualitative zero-shot physical G1 (`29` DoF, `50 Hz` policy, RealSense D435i at `480x270 @ 60 Hz`) stairs/slopes teleoperation, cartwheels, goal reaching, reward inference, and terrain-aware push recovery.

## Related Wiki Pages

- [Source: Party OS — P-BFM](party-os-p-bfm.md)
- [Project: P-BFM (Perceptive Behavioral Foundation Models)](../projects/p-bfm.md)
