---
title: "Source Paper: From Hitter to Player (arXiv:2610.14067v1)"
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
  - "https://arxiv.org/abs/2610.14067"
  - "https://arxiv.org/html/2610.14067v1"
  - "https://mufanmufan.github.io/hitter-to-player/"
  - "https://api.github.com/repos/Roboparty/RP1/readme"
  - "../raw/papers/2026-12-10-hitter-to-player-paper.md"
sources_inaccessible: []
supersedes: []
superseded_by: null
repo_refs: {}
sources:
  - "../raw/papers/2026-12-10-hitter-to-player-paper.md"
related_adrs: []
relations:
  applies_to:
    - "../projects/vistream.md"
    - "../embodiments/unitree-g1-and-rp1.md"
  depends_on: []
  uses:
    - "../sources/party-os-vistream.md"
  validates: []
  contradicts: []
---

# Source Paper: From Hitter to Player (`arXiv:2610.14067v1`)

Strictly single-source episodic paper card anchored to [2026-12-10-hitter-to-player-paper.md](../raw/papers/2026-12-10-hitter-to-player-paper.md), compiled from the full text of `arXiv:2610.14067v1` (`https://arxiv.org/html/2610.14067v1`) and cross-checked against the project website (`https://mufanmufan.github.io/hitter-to-player/`) and `Roboparty/RP1/README.md` (`evidence_tier: literature-claim`; paper-only release with no public code).

## Provenance

- **Raw Paper Digest**: [2026-12-10-hitter-to-player-paper.md](../raw/papers/2026-12-10-hitter-to-player-paper.md)
- **Title & Authors**: *From Hitter to Player: Separating Motor Execution and Strategy in Competitive Humanoid Table Tennis* — Fanrong Dong, Ziyi Sun, Ziqi Han, Junhan Sun, Lei Ye, Zetong Jing, Hao Zhao, Shaoxun Liu, Rongrong Wang (Zhejiang University, Ocean University of China, Tongji University, Shanghai Innovation Institute, Tsinghua University, RoboParty Lab; `arXiv:2610.14067v1`, `2026-10-07`).
- **Companion Portal & Listing**: `https://mufanmufan.github.io/hitter-to-player/` (`"Code Soon"`); linked in `Roboparty/RP1/README.md` (cited as `*ICRA*`), absent from `Party_OS` and `lab.roboparty.com`.

## Key Paper Takeaways (`literature-claim`)

1. **Continuous Landing-Target Boundary & Three-Stage Separation**: Separates whole-body motor execution ($\pi_L$, `50 Hz`, `130-D -> [512, 256, 128] ELU -> 29-D` joint commands clipped over $\mathbf{q}^{\mathrm{default}} + \boldsymbol{\alpha}_a \odot \mathbf{a}_t$ with PD tracking) + model-based strike planner $\mathcal{P}$ (least-squares velocity over `9` `100 Hz` ball samples/`80 ms`, gravity + quadratic drag, no spin/Magnus, locked stroke base target) from stroke-level strategic selection ($\pi_H$, `21-D -> [256, 256, 128] ELU -> 9` regions `{0.35, 0.75, 1.10} x {-0.45, 0, 0.45} m` with `±0.05/±0.07 m` training jitter). Opponent planar $xy$ enters only $\pi_H$; Stage II uses opponent-independent targets in dual-G1 rallies, and Stage III freezes the entire motor stack for competitive PPO (`lr=3e-4`, `γ=0.99`, `λ=0.95`, `32,768` transitions/update, `+1/-1` outcome + `0.02` return + decaying `0.02` region bonus).
2. **Sim & Hardware Accuracy, Self-Play Ablation, and Competitive Cross-Play**: Simulation achieves `99.2%` legal first landings, `94.3%` within `30 cm`, and `15.0 ± 8.4 cm` error (website adds hardware conditional metrics: `69.3%` within `45 cm`, `36.7 ± 17.1 cm`). Matched-budget prescribed continuation over `30,000` rallies × `8` seeds shows Stage-II interaction-driven self-play outperforms both Stage I and prescribed continuation in rally landing accuracy and legal-return rate. Under matched frozen execution (`8` seeds × `200` points), $\pi_H$ wins `88.9 ± 1.4%` vs. Center, `81.9 ± 2.0%` vs. Random, and `73.1 ± 4.3%` vs. Away, and shifts target distributions opposite opponent lateral position and previous target.
3. **Cross-Source Discrepancies & Hardware Scope**: Real-world Unitree G1 deployment (`100 Hz` external tracker + MoCap human $xy$) reports **3** 11-point wins (`11–4, 11–6, 11–9`) in `arXiv:2610.14067v1`, whereas the project website lists **4** games (`11:4, 11:5, 11:6, 11:7`) and `"Code Soon"`. `RP1/README.md` lists it under RP1 papers as `*ICRA*`, even though the paper uses **Unitree G1** (not RP1) and `arXiv:2610.14067v1` states no venue.

## Related Wiki Pages

- [Project: VIStream (with RP1/VLA Paper Cross-References)](../projects/vistream.md)
- [Source: VIStream & Unlisted RP1/VLA Literature Cross-References](party-os-vistream.md)
- [Embodiment: Unitree G1, RoboParty RP1 & RealSense D435i](../embodiments/unitree-g1-and-rp1.md)
