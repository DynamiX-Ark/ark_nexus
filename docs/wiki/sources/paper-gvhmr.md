---
title: "Source Paper: GVHMR (arXiv:2409.06662v1)"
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
  - "https://arxiv.org/abs/2409.06662"
  - "https://arxiv.org/html/2409.06662v1"
  - "../raw/articles/2026-12-10-party-os-hhtools-and-retargeting.md"
  - "../raw/papers/2026-12-10-gvhmr-paper.md"
sources_inaccessible: []
supersedes: []
superseded_by: null
repo_refs: {}
sources:
  - "../raw/papers/2026-12-10-gvhmr-paper.md"
related_adrs: []
relations:
  applies_to:
    - "../projects/hhtools-and-retargeting.md"
  depends_on: []
  uses:
    - "../sources/party-os-hhtools-and-retargeting.md"
  validates: []
  contradicts: []
---

# Source Paper: GVHMR (`arXiv:2409.06662v1`)

Strictly single-source episodic paper card anchored to [2026-12-10-gvhmr-paper.md](../raw/papers/2026-12-10-gvhmr-paper.md), reconciling the bibliographic metadata and Stage 1 full-paper digest archived in [2026-12-10-party-os-hhtools-and-retargeting.md](../raw/articles/2026-12-10-party-os-hhtools-and-retargeting.md) (`evidence_tier: literature-claim`; no local simulation or hardware runs).

## Provenance

- **Raw Paper Receipt**: [2026-12-10-gvhmr-paper.md](../raw/papers/2026-12-10-gvhmr-paper.md)
- **Title & Authors**: *World-Grounded Human Motion Recovery via Gravity-View Coordinates* — Zehong Shen, Huaijin Pi, Yan Xia, Zhi Cen, Sida Peng, Zechen Hu, Hujun Bao, Ruizhen Hu, Xiaowei Zhou (`arXiv:2409.06662v1`, SIGGRAPH Asia 2024, DOI `10.1145/3680528.3687565`).
- **Stage 1 Digest & Source Card**: [2026-12-10-party-os-hhtools-and-retargeting.md](../raw/articles/2026-12-10-party-os-hhtools-and-retargeting.md) and [Source: Party OS hhtools, GMR & GVHMR](party-os-hhtools-and-retargeting.md).

## Key Paper Takeaways (`literature-claim`)

1. **Gravity-View Coordinate System & RoPE Transformer**: Eliminates sequence-level world yaw ambiguity and autoregressive drift by predicting per-frame SMPL-X poses in Gravity-View (`GV`) coordinates (`y=g`, `x=y x view`, `z=x x y`) with a 12-layer RoPE Relative Transformer (`512` dim, `8` heads, `L=120`) and CCD-IK foot-sliding post-processing.
2. **Runtime Breakdown (RTX 4090, 1,430 frames / ~45 s)**: Core network takes `0.28 s` alongside `46.0 s` preprocessing (`4.9 s` YOLOv8, `20.0 s` ViTPose, `10.1 s` ViT, `11.0 s` DPVO), serving as the `30 FPS` `hmr4d_results.pt` Video-to-Motion frontend in `Roboparty/human-humanoid-tools`.
3. **World-Grounded & Camera-Space Benchmarks (Tables 1–2)**: Achieves `78.8 / 126.3 mm` (`WA/W-MPJPE_100`, `2.4%` RTE) on RICH and `111.0 / 276.5 mm` (`2.0%` RTE) on EMDB-2 with DPVO, and `36.2 / 55.6 mm` (`PA-MPJPE / MPJPE`) on 3DPW.

## Related Wiki Pages

- [Source: Party OS hhtools, GMR & GVHMR Documentation and Paper Survey](party-os-hhtools-and-retargeting.md)
- [Party OS: hhtools, GMR & GVHMR (Retargeting & Video Motion Recovery)](../projects/hhtools-and-retargeting.md)
