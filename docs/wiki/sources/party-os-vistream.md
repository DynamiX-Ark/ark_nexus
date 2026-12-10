---
title: "Source: VIStream & Unlisted RP1/VLA Literature Cross-References (2026-12-10)"
type: source
status: active
confidence: high
evidence_tier: literature-claim
created: 2026-12-10
updated: 2026-12-10
last_verified: 2026-12-10
verified_at: 2026-12-10
sources_read:
  - "https://github.com/CN-MingZheLiu/vistream (README.md, core/README.md, assets/reproduction-guide.txt)"
  - "https://cn-mingzheliu.github.io/vistream/ (website, assets/paper-cohort.json, assets/kitti-results.json)"
  - "https://cn-mingzheliu.github.io/vistream/assets/VIStream-paper.pdf"
  - "https://arxiv.org/abs/2610.14067"
  - "https://arxiv.org/html/2610.14067v1"
  - "https://roboparty.com/articles/icra-2026-vla"
  - "https://github.com/Roboparty/RP1 (README.md)"
sources_inaccessible:
  - "https://lab.roboparty.com/en/projects/vistream (404)"
maturity: "upstream-fork"
supersedes: []
superseded_by: null
repo_refs: {}
sources:
  - "../raw/articles/2026-12-10-party-os-vistream.md"
related_adrs: []
relations:
  applies_to: []
  depends_on: []
  uses: []
  validates: []
  contradicts: []
---

# Source: VIStream & Unlisted RP1/VLA Literature Cross-References (2026-12-10)

Strictly factual source card compiled on `2026-12-10` from the `VIStream` repository README, reproduction guide, website data, `VIStream-paper.pdf`, `arXiv:2610.14067`, and `roboparty.com/articles/icra-2026-vla` captured in [2026-12-10-party-os-vistream.md](../raw/articles/2026-12-10-party-os-vistream.md). No implementation code (`.py`, `.cpp`, `.cu`) was inspected (`evidence_tier: literature-claim`).

## Provenance

- **Raw Receipt**: [2026-12-10-party-os-vistream.md](../raw/articles/2026-12-10-party-os-vistream.md)
- **Primary Targets**: `CN-MingZheLiu/vistream` (`core-code-20261014`, `3` stars, `license: null`), `arXiv:2610.14067` (`From Hitter to Player`), `roboparty.com/articles/icra-2026-vla` (`RP_VLA / SNAP-RL`).
- **Missing / 404 Surface**: `https://lab.roboparty.com/en/projects/vistream` (`404`); absent from `Party_OS` and `roboparty.com/documents/party-os`.

## Key Takeaways Extracted

1. **VIStream Source-Only Release Scope**: `core-code-20261014` (`core/`) ships method source, configs, and evaluation scripts only; it excludes model checkpoints (`LingBot-Map` / `ORB-SLAM3` runtime assets), datasets, prebuilt CUDA/native libraries, and precomputed trajectories.
2. **VIStream Paper & KITTI Metrics**: Across `17` EuRoC + TUM-VI sequences (`51` inertial runs, `126,045` GT frames), VIStream cuts mean Sim(3) ATE by `64.97%` (`2.0764 -> 0.7274 m`) vs. frozen `LingBot-Map`, cuts Sim(3) ATE by `41.32%` (`1.2396 -> 0.7274 m`) vs. per-epoch scale recalibration, and cuts SE(3) ATE by `69.33%` (`3.5149 -> 1.0779 m`) vs. direct expert poses + visual completion. Separate offline-repaired KITTI `00-10` rerun yields `15.25 m` (loop off) / `9.10 m` (loop on) vs. `32.49 m` visual baseline (`NOT_REPRODUCED` against earlier `15.08 / 10.41 m`). Throughput is `1.527–1.557` first outputs/s on shared `H20`.
3. **Unshipped Paper/Article Items Cross-Referenced**: `From Hitter to Player` (`arXiv:2610.14067`, linked in `RP1/README.md`) is paper-only (Unitree G1 table tennis winning `89% / 82% / 73%` vs. baselines and playing 11-point human matches); `RP_VLA / SNAP-RL` (`roboparty.com/articles/icra-2026-vla`) is article-only (`2nd` overall out of `526` teams, `1st` in two ICRA 2026 AgiBot World Challenge Reasoning-to-Action tasks).

## Wiki Pages Updated

- [VIStream & Unlisted Research Papers](../projects/vistream.md)
