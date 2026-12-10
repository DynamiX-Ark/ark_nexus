---
title: "Source Paper: SADL (arXiv:2611.21596v1)"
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
  - "https://arxiv.org/abs/2611.21596"
  - "https://arxiv.org/html/2611.21596"
  - "../raw/articles/2026-12-10-party-os-sadl.md"
  - "../raw/papers/2026-12-10-sadl-paper.md"
sources_inaccessible: []
supersedes: []
superseded_by: null
repo_refs: {}
sources:
  - "../raw/papers/2026-12-10-sadl-paper.md"
related_adrs: []
relations:
  applies_to:
    - "../projects/sadl.md"
  depends_on: []
  uses:
    - "../sources/party-os-sadl.md"
  validates: []
  contradicts: []
---

# Source Paper: SADL (`arXiv:2611.21596v1`)

Strictly single-source episodic paper card anchored to [2026-12-10-sadl-paper.md](../raw/papers/2026-12-10-sadl-paper.md), reconciling the bibliographic metadata and Stage 1 full-paper digest archived in [2026-12-10-party-os-sadl.md](../raw/articles/2026-12-10-party-os-sadl.md) (`evidence_tier: literature-claim`; no local simulation or hardware runs).

## Provenance

- **Raw Paper Receipt**: [2026-12-10-sadl-paper.md](../raw/papers/2026-12-10-sadl-paper.md)
- **Title & Authors**: *SADL: On the Demand-Supply Geometry of Representation Collapse* — Junhan Sun, Yigui Feng, Mingzhe Liu, Haoyan Xu, Lei Ye, Ziqi Han, Hanru Bai, Yanzhao Zhang, Hao Zhao, Guofeng Zhang (`arXiv:2611.21596v1`, `2026-11-16`, `49` pages).
- **Stage 1 Digest & Source Card**: [2026-12-10-party-os-sadl.md](../raw/articles/2026-12-10-party-os-sadl.md) and [Source: SADL Paper, Repos & RoboParty Lab Page](party-os-sadl.md).

## Key Paper Takeaways (`literature-claim`)

1. **BatchNorm Null-Space Collapse Mechanism & Supply Penalty**: Shows shared initialization modes place $\mathbf{1}c^\top$ in the BatchNorm projector Jacobian null space (`~10^-13` JVP), starving encoder $H$. SADL measures $q = \sqrt{q_{\mathrm{reg}} q_{\mathrm{exc}}}$ and $k = \min\{k_{\mathrm{exc}}, k_{\mathrm{tr}}\}$ via $F_{\mathrm{exc}}, F_{\mathrm{tr}}, F_{\mathrm{reg}}$ and penalizes $[\log(q+\epsilon) - \log(k+\epsilon)]_+^2$ without extra parameters or inference cost.
2. **Collapse Elimination Across Regularizers (Tables 1, 5, 7)**: Reduces 10-seed collapse in `LeWM` and `INTACT` from `50%` to `0%`, raises epoch-1 $\operatorname{erank}(H)$ `3.4–6.4x`, reaches `95.4 ± 0.2%` on 4-task `INTACT` (`95.03–95.81%` across 7/8 regularizers), and rescues collapsed checkpoints (`18.9% -> 68.3%`); notes Table 7 `SIGReg` $\lambda_D = 0.03$ vs. `0.015` in `docs/TRAINING.md`.
3. **Image & Non-Humanoid Scope (§4.6)**: Gains `+8.91` pts at epoch 20 on `Imagenette` (`23%` fewer updates) and `10%` fewer updates on `ImageNet-LT`, with zero humanoid or real-robot hardware experiments.

## Related Wiki Pages

- [Source: SADL Paper, Repos & RoboParty Lab Page](party-os-sadl.md)
- [Project: SADL (Supply And Demand Loss)](../projects/sadl.md)
