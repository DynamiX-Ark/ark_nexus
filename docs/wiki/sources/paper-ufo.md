---
title: "Source Paper: UFO (UFO.pdf)"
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
  - "https://roboparty.github.io/UFO/assets/UFO.pdf"
  - "https://roboparty.github.io/UFO/"
  - "../raw/articles/2026-12-10-party-os-ufo-bfm.md"
  - "../raw/papers/2026-12-10-ufo-paper.md"
sources_inaccessible: []
supersedes: []
superseded_by: null
repo_refs: {}
sources:
  - "../raw/papers/2026-12-10-ufo-paper.md"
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

# Source Paper: UFO (`UFO.pdf`)

Strictly single-source episodic paper card anchored to [2026-12-10-ufo-paper.md](../raw/papers/2026-12-10-ufo-paper.md), reconciling the bibliographic metadata and Stage 1 full-report digest archived in [2026-12-10-party-os-ufo-bfm.md](../raw/articles/2026-12-10-party-os-ufo-bfm.md) (`evidence_tier: literature-claim`; no local simulation or hardware runs).

## Provenance

- **Raw Paper Receipt**: [2026-12-10-ufo-paper.md](../raw/papers/2026-12-10-ufo-paper.md)
- **Title & Authors**: *UFO: A General Unsupervised Reinforcement Learning Framework for Humanoid Control* — Yitang Li\*, Xue Wang\*, Yaojie Shen, Zhihao Liu, Siqin Wang, Yiming Zhang, Haoyang Weng, Jia Li, Lei Ye, Yongqi Zhang, Ziqi Han, Hao Zhao† (`UFO.pdf`, `24` pages, `2026-07-14`).
- **Stage 1 Digest & Source Card**: [2026-12-10-party-os-ufo-bfm.md](../raw/articles/2026-12-10-party-os-ufo-bfm.md) and [Source: UFO & TeCH](party-os-ufo-bfm.md).

## Key Paper Takeaways (`literature-claim`)

1. **Throughput & Tracking Scaling (Tables 1–3)**: Accelerates `LAFAN-40` Forward–Backward training from `45 h` (`BFM-Zero`, `1x H200`) to `6 h` (`UFO-FB`, `8x H200`, `4,824.7 FPS`, `EMD 0.639`, `E_track_mae 0.1178`) and outperforms `BFM-Zero` and full-trajectory `SONIC` on `LAFAN1` (`0.1178` / `0.1272`) and `100-Style` (`0.1278` / `0.1385`) for both `UFO-FB` and `UFO-TeCH`.
2. **Multi-Robot Adaptation & Skill Injection**: Evaluates `Unitree G1`, `Unitree H1`, `Booster K1`, `RoboParty RP1`, `RoboParty RPO`, and `AgiBot X2` in simulation; `0.95 / 0.05` fixed-ratio `LaFAN + cartwheel` mixing prevents `14–28M`-step actor-critic collapse observed under naive prioritized merging.
3. **Hardware Teleop Limits (Section 7.2)**: Demonstrates physical G1 teleoperation (running, squat, kneel, roll, rapid stand-up, box manipulation, push/kick recovery) while noting backward/sideways walking instability, global drift, and backward-encoder latency.

## Related Wiki Pages

- [Source: UFO & TeCH Documentation and Technical Reports](party-os-ufo-bfm.md)
- [Project: UFO & TeCH](../projects/ufo-bfm.md)
