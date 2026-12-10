---
title: "Source Paper: I-BFM (arXiv:2610.06129v1)"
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
  - "https://arxiv.org/abs/2610.06129"
  - "https://arxiv.org/html/2610.06129"
  - "../raw/articles/2026-12-10-party-os-i-bfm.md"
  - "../raw/papers/2026-12-10-i-bfm-paper.md"
sources_inaccessible: []
supersedes: []
superseded_by: null
repo_refs: {}
sources:
  - "../raw/papers/2026-12-10-i-bfm-paper.md"
related_adrs: []
relations:
  applies_to:
    - "../projects/i-bfm.md"
  depends_on: []
  uses:
    - "../sources/party-os-i-bfm.md"
  validates: []
  contradicts: []
---

# Source Paper: I-BFM (`arXiv:2610.06129v1`)

Strictly single-source episodic paper card anchored to [2026-12-10-i-bfm-paper.md](../raw/papers/2026-12-10-i-bfm-paper.md), reconciling the bibliographic metadata and Stage 1 full-paper digest archived in [2026-12-10-party-os-i-bfm.md](../raw/articles/2026-12-10-party-os-i-bfm.md) (`evidence_tier: literature-claim`; no local simulation or hardware runs).

## Provenance

- **Raw Paper Receipt**: [2026-12-10-i-bfm-paper.md](../raw/papers/2026-12-10-i-bfm-paper.md)
- **Title & Authors**: *I-BFM: Reward-Conditioned Robust Humanoid Interaction via Unsupervised Reinforcement Learning* — Ziqi Han, Yitang Li, Junhan Sun, Fanrong Dong, Yaojie Shen, Lei Ye, Zetong Jing, Yongqi Zhang, Yiming Zhang, Xue Wang, Hao Zhao (`arXiv:2610.06129v1`, `2026-10-05`, `9` pages).
- **Stage 1 Digest & Source Card**: [2026-12-10-party-os-i-bfm.md](../raw/articles/2026-12-10-party-os-i-bfm.md) and [Source: Party OS — I-BFM](party-os-i-bfm.md).

## Key Paper Takeaways (`literature-claim`)

1. **Coupled Interaction FB + LOGO**: Learns Forward–Backward representations over coupled humanoid–object–contact state $s_t = (s_t^{\mathrm{hum}}, s_t^{\mathrm{obj}}, s_t^{\mathrm{con}}, s_t^{\mathrm{id}})$ on a `256-D` hypersphere ($r=16$) and introduces spherical log-map LOGO ($\beta=0.005$, `4:3` local/goal weighting over $s_{t+1}$ and $s_{t+8}$), lifting Carry Box SR from `51.0%` (`0.33 m`) to `94.3%` (`0.15 m`) in Table II.
2. **MuJoCo G1 Benchmarks (Table I)**: Achieves `94.3 ± 3.1%` Carry SR (`91.0%` SR-O, `89.3%` SR-R vs. `1.3%` for `OmniContact`), `75.0 ± 6.6%` Push SR, and `70.0 ± 3.6%` Kick SR (`3 x 100` episodes; note Section V-B prose prints `0.11 m` vs. Table I/II `0.15 m` $E_{\mathrm{obj}}$, and website reports higher Push/Kick numbers).
3. **Physical G1 Demos**: Qualitative `50 Hz` Unitree G1 (`29` DoF, `1,252`-input actor) demonstrations with external LuMo MoCap (`0.35 m / 0.7 kg` box) show failure recovery, push recovery, and `push-carry-place` chaining without task-specific retraining.

## Related Wiki Pages

- [Source: Party OS — I-BFM](party-os-i-bfm.md)
- [Project: I-BFM (Interactive Behavioral Foundation Model)](../projects/i-bfm.md)
