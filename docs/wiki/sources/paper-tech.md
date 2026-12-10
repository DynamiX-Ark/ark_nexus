---
title: "Source Paper: TeCH (TECH.pdf)"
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
  - "https://assets.roboparty.com/web/documents/articles/tech/TECH.pdf"
  - "https://roboparty.com/articles/tech"
  - "../raw/articles/2026-12-10-party-os-ufo-bfm.md"
  - "../raw/papers/2026-12-10-tech-paper.md"
sources_inaccessible: []
supersedes: []
superseded_by: null
repo_refs: {}
sources:
  - "../raw/papers/2026-12-10-tech-paper.md"
related_adrs: []
relations:
  applies_to:
    - "../projects/ufo-bfm.md"
  depends_on: []
  uses:
    - "../sources/party-os-ufo-bfm.md"
  validates: []
  contradicts: []
---

# Source Paper: TeCH (`TECH.pdf`)

Strictly single-source episodic paper card anchored to [2026-12-10-tech-paper.md](../raw/papers/2026-12-10-tech-paper.md), reconciling the bibliographic metadata and Stage 1 full-paper digest archived in [2026-12-10-party-os-ufo-bfm.md](../raw/articles/2026-12-10-party-os-ufo-bfm.md) (`evidence_tier: literature-claim`; no local simulation or hardware runs).

## Provenance

- **Raw Paper Receipt**: [2026-12-10-tech-paper.md](../raw/papers/2026-12-10-tech-paper.md)
- **Title & Attribution**: *TeCH: Temporal Distance Modeling via Contrastive Representation Learning for Humanoid Whole-Body Control* — Anonymous Review Manuscript (`Paper-ID 18`, `TECH.pdf`, `10` pages; integrated in `Roboparty/UFO` as `--agent tech`).
- **Stage 1 Digest & Source Card**: [2026-12-10-party-os-ufo-bfm.md](../raw/articles/2026-12-10-party-os-ufo-bfm.md) and [Source: UFO & TeCH](party-os-ufo-bfm.md).

## Key Paper Takeaways (`literature-claim`)

1. **Contrastive Temporal Distance Formulation**: Adapts `TLDR` to bypass FB's linear-MDP assumption via temporally rolled pseudo-goals $g_t = \mathrm{roll}(s_{t+1})$, dual contrastive/step-consistency loss $L_{TE}(\psi, \lambda)$, dense latent progress reward $r_{\mathrm{tldr}}(s_t, s_{t+1}, z)$, and three critics (`Q_REP`, `Q_D`, `Q_R`).
2. **IsaacLab Benchmarks & Ablations (Table I)**: Achieves `0.1318 ± 0.0329` on `LAFAN1` and `0.1474 ± 0.0405` on `100-Style` (`200 Hz` sim / `50 Hz` control, 1 GPU), outperforming `BFM-Zero` (`0.1510 / 0.1674`) and full-trajectory `SONIC` (`0.2916 / 0.1522`); sweeps select latent dim $D=256$, encoder `lr = 8e-7`, and `update-z-every = 10` (`EMD ~ 0.70` at `110M` steps).
3. **Physical G1 Behavioral Tradeoff**: Qualitative G1 stand-up and tracking tests note TeCH behaves more directly/aggressively (sometimes less smooth) than `BFM-Zero` because temporal-distance rewards favor minimal transition steps over mocap-style smoothness.

## Related Wiki Pages

- [Source: UFO & TeCH Documentation and Technical Reports](party-os-ufo-bfm.md)
- [Project: UFO & TeCH](../projects/ufo-bfm.md)
