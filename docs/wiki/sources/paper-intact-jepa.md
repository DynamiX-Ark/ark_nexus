---
title: "Source Paper: INTACT (arXiv:2607.26056v2)"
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
  - "https://arxiv.org/abs/2607.26056"
  - "https://arxiv.org/html/2607.26056"
  - "../raw/articles/2026-12-10-party-os-intact-jepa.md"
  - "../raw/papers/2026-12-10-intact-jepa-paper.md"
sources_inaccessible: []
supersedes: []
superseded_by: null
repo_refs: {}
sources:
  - "../raw/papers/2026-12-10-intact-jepa-paper.md"
related_adrs: []
relations:
  applies_to:
    - "../projects/intact-jepa.md"
  depends_on: []
  uses:
    - "../sources/party-os-intact-jepa.md"
  validates: []
  contradicts: []
---

# Source Paper: INTACT (`arXiv:2607.26056v2`)

Strictly single-source episodic paper card anchored to [2026-12-10-intact-jepa-paper.md](../raw/papers/2026-12-10-intact-jepa-paper.md), reconciling the bibliographic metadata and Stage 1 full-paper digest archived in [2026-12-10-party-os-intact-jepa.md](../raw/articles/2026-12-10-party-os-intact-jepa.md) (`evidence_tier: literature-claim`; no local simulation or hardware runs).

## Provenance

- **Raw Paper Receipt**: [2026-12-10-intact-jepa-paper.md](../raw/papers/2026-12-10-intact-jepa-paper.md)
- **Title & Authors**: *INTACT: Isomorphic Intent-to-Action Learning for Search-Free World Models* — Junhan Sun, Qizhao Geng, Jiawei Du, Haoyan Xu, Yuchen Wang, Mingzhe Liu, Qiaozhi Wang, Guangxin Yang, Zengxiang Huang, Haoyang Luo, Jianjie Chen, Haifeng Zhang, Zhengdong Hong, Jingjing Wang, Yuke Zhu, Yigui Feng, Zhexiong Wang, Fanrong Dong, Hao Zhao, Guofeng Zhang (`arXiv:2607.26056v2`, `v1` `2026-07-28`, `v2` `2026-12-03`, `15` pages).
- **Stage 1 Digest & Source Card**: [2026-12-10-party-os-intact-jepa.md](../raw/articles/2026-12-10-party-os-intact-jepa.md) and [Source: Party OS — INTACT-JEPA](party-os-intact-jepa.md).

## Key Paper Takeaways (`literature-claim`)

1. **Isomorphic Intent-to-Action Operator (`18.03M + 2.91M` Params)**: Trains a parameter-shared Gaussian action operator $G_\eta$ over $[z_s; m; z_s \odot m; A_\omega(a_s^-)]$ on both local transition intents ($z_{s+1}-z_s$) and terminal goal intents ($\operatorname{sg}(z_g)-z_s$) without endpoint-matching penalties, inducing a conditional action quotient across intents.
2. **Search-Free Control & Diagnostics (E1/E5)**: Achieves `95.61 ± 0.59%` Direct macro SR (`3.9–4.8 ms` planner latency, `0` candidates) and `96.58 ± 0.44%` Guarded A (`384` candidates) across `PushT`, `Cube`, `Reacher`, and `TwoRoom`, and `91.22 ± 0.51%` under shared-encoder E5 (`r=0.988` CKA correlation with Direct SR).
3. **Non-Humanoid Real-Robot Transfer (Section IV-F)**: Achieves `24/40` (`60%`) zero-shot success on an AgileX Piper dual-arm `ClickBell` task (`15–16 ms` on RTX 5060); zero humanoid evaluations are reported.

## Related Wiki Pages

- [Source: Party OS — INTACT-JEPA](party-os-intact-jepa.md)
- [Project: INTACT (INTACT-JEPA)](../projects/intact-jepa.md)
