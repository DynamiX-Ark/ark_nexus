---
title: "Source Paper: VIStream (VIStream-paper.pdf)"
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
  - "https://cn-mingzheliu.github.io/vistream/assets/VIStream-paper.pdf"
  - "https://cn-mingzheliu.github.io/vistream/"
  - "../raw/articles/2026-12-10-party-os-vistream.md"
  - "../raw/papers/2026-12-10-vistream-paper.md"
sources_inaccessible: []
supersedes: []
superseded_by: null
repo_refs: {}
sources:
  - "../raw/papers/2026-12-10-vistream-paper.md"
related_adrs: []
relations:
  applies_to:
    - "../projects/vistream.md"
  depends_on: []
  uses:
    - "../sources/party-os-vistream.md"
  validates: []
  contradicts: []
---

# Source Paper: VIStream (`VIStream-paper.pdf`)

Strictly single-source episodic paper card anchored to [2026-12-10-vistream-paper.md](../raw/papers/2026-12-10-vistream-paper.md), reconciling the bibliographic metadata and Stage 1 full-paper digest archived in [2026-12-10-party-os-vistream.md](../raw/articles/2026-12-10-party-os-vistream.md) (`evidence_tier: literature-claim`; no local simulation or hardware runs).

## Provenance

- **Raw Paper Receipt**: [2026-12-10-vistream-paper.md](../raw/papers/2026-12-10-vistream-paper.md)
- **Title & Attribution**: *VIStream: Bringing Inertial Sensing to Streaming Geometric Foundation Models* — Anonymous Authors in `VIStream-paper.pdf` (published by `CN-MingZheLiu`, cited as *Mingzhe Liu. ICRA* in `Roboparty/RP1/README.md`).
- **Stage 1 Digest & Source Card**: [2026-12-10-party-os-vistream.md](../raw/articles/2026-12-10-party-os-vistream.md) and [Source: VIStream & Unlisted RP1/VLA Literature Cross-References](party-os-vistream.md).

## Key Paper Takeaways (`literature-claim`)

1. **Frozen Streaming Visual–Inertial Coupling**: Aligns frozen `LingBot-Map` geometry with frozen `ORB-SLAM3` visual–inertial motion via persistent metric scale $g_0 = 1/s_0$ (`>=32` confident pixels, MAD `<=\log 1.5`), angular-rate (`<= 8 rad/s`) and normalized translation (`<= 5 s^-1`) gating, and visual fallback during interruptions/resets without retraining.
2. **17-Sequence EuRoC + TUM-VI Cohort (`51` Runs, `126,045` Frames)**: Cuts mean Sim(3) ATE by `64.97%` (`2.0764 -> 0.7274 m`, `95%` CI `[-2.1605, -0.6574] m`) over `LingBot-Map`, by `41.32%` (`1.2396 -> 0.7274 m`) over epoch-local scale, and cuts SE(3) ATE by `69.33%` (`3.5149 -> 1.0779 m`).
3. **Oxford Spires & KITTI Notes (Tables III–IV)**: Evaluated on Oxford Spires (`1.920 / 28.863 / 29.603 m` SE(3) ATE vs. `30.722 / 31.230 / 39.218 m` visual; `1.527–1.557` outputs/s on `H20-3e`) and KITTI `00-10` (paper Table III `16.52 / 9.53 m` archived ORB vs. `kitti-results.json` offline repair `15.25 / 9.10 m`).

## Related Wiki Pages

- [Source: VIStream & Unlisted RP1/VLA Literature Cross-References](party-os-vistream.md)
- [Project: VIStream (with RP1/VLA Paper Cross-References)](../projects/vistream.md)
