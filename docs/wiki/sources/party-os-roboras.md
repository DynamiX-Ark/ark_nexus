---
title: "Source: Party OS RoboRAS Documentation and Paper Survey"
type: source
status: active
confidence: high
evidence_tier: literature-claim
created: 2026-12-10
updated: 2026-12-10
last_verified: 2026-12-10
verified_at: 2026-12-10
sources_read:
  - "https://github.com/Roboparty/RoboRAS (README.md, LICENSE)"
  - "https://arxiv.org/abs/2612.12589"
  - "https://arxiv.org/html/2612.12589v1"
sources_inaccessible:
  - "https://lab.roboparty.com/en/projects/roboras (404)"
  - "https://roboparty.com/documents/party-os?doc=roboras&lang=en (200 silent fallback to Introduction)"
  - "Unbundled capture datasets, s2r_artifact_rp1.npz, RP1 experiment module, and robot SDK / ras interface packages"
maturity: "upstream-fork"
supersedes: []
superseded_by: null
repo_refs: {}
sources:
  - "../raw/articles/2026-12-10-party-os-roboras.md"
related_adrs: []
relations:
  applies_to: []
  depends_on: []
  uses: []
  validates: []
  contradicts: []
---

# Source: Party OS RoboRAS Documentation and Paper Survey

Strictly factual source card compiled from `Roboparty/RoboRAS` (`README.md`, `LICENSE`) and `arXiv:2612.12589` captured in [2026-12-10-party-os-roboras.md](../raw/articles/2026-12-10-party-os-roboras.md). No implementation source code was inspected (`evidence_tier: literature-claim`).

## Provenance

- **Raw Clipping**: [2026-12-10-party-os-roboras.md](../raw/articles/2026-12-10-party-os-roboras.md)
- **Repository & Paper**: `Roboparty/RoboRAS` (`fork=false`, `2`★, `RoboRAS Non-Commercial Research License`), `arXiv:2612.12589` (Dec 8, 2026).

## Key Takeaways Extracted

1. **R2S2R Calibration & SAEP DR**: RoboRAS decouples static visual/kinematic calibration (product-manifold MAP + two-level Godambe sandwich covariance separating pixel noise from pose-level bias) and dynamic controller identification (delay + rotor inertia), then uses Sim-Admissible Equivalent Projection (SAEP) to map calibrated posteriors onto simulator-tunable parameters (`theta_eff`, `Sigma_eff`, plus camera bias `b_c`) for tuning-free DR.
2. **Cross-Embodiment & Humanoid Scope**: Evaluates AgileX Piper (`73->16` SAEP), RPW1/Luna (`213->52`), and humanoid RP1 (`140->22` with fingertip-tag self-occlusion filtering), restoring 90% coverage from `<2%` to `93.3%` overall; zero-shot real-world pick-and-place (`88%`, 100 trials/scheme with ACT) was run on Piper, not RP1.
3. **Catalog & Licensing Boundaries**: Unlisted in `Party_OS` and `lab.roboparty.com`, released under a strict non-commercial license, and linked to `Scene2Sim` via the `ras/scene-package/1` / robot-side `ras` interface while omitting raw capture datasets and robot SDKs.

## Wiki Pages Updated

- [Party OS: RoboRAS](../projects/roboras.md)
