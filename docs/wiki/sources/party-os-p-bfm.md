---
title: "Source: Party OS — P-BFM (2026-12-10)"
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
  - "https://github.com/Roboparty/P-BFM (main@6bbee90, README.md, docs/TRAINING.md, docs/INFERENCE.md, docs/ARCHITECTURE.md, pbfm/data/robots/rp1/SOURCE.txt, LICENSE)"
  - "https://roboparty.github.io/P-BFM/"
  - "https://roboparty.github.io/P-BFM/interactive/"
  - "https://roboparty.com/documents/party-os?doc=p-bfm&lang=en"
  - "https://lab.roboparty.com/en/projects/p-bfm"
  - "https://arxiv.org/abs/2610.15833"
  - "https://arxiv.org/html/2610.15833"
sources_inaccessible:
  - "Pretrained model weights for local CLI inference/export (explicitly omitted from Roboparty/P-BFM and roboparty.github.io/P-BFM/; user-trained checkpoint required)"
  - "RP1 retargeted motion PKL and original Newton RP1 checkpoints (not bundled)"
  - "Real-robot low-level joint-command controller (excluded from Roboparty/P-BFM)"
supersedes: []
superseded_by: null
repo_refs: {}
sources:
  - "../raw/articles/2026-12-10-party-os-p-bfm.md"
related_adrs: []
relations:
  applies_to: []
  depends_on: []
  uses: []
  validates: []
  contradicts: []
---

# Source: Party OS — P-BFM (2026-12-10)

Strictly factual source card compiled from documentation and literature in [2026-12-10-party-os-p-bfm.md](../raw/articles/2026-12-10-party-os-p-bfm.md) without inspecting implementation source code.

## Provenance

- **Raw Receipt**: [2026-12-10-party-os-p-bfm.md](../raw/articles/2026-12-10-party-os-p-bfm.md)
- **Repository & Lineage**: `Roboparty/P-BFM` (`fork=False`, `145` stars, `main@6bbee90`, `2026-11-17`, **CC BY-NC 4.0**), built on `Roboparty/UFO`; RP1 24-DoF assets sourced from `zerojuhao/roboparty_train@ed0b933`.
- **Paper & Pages**: `arXiv:2610.15833v1` (`2026-10-11`, Xue Wang et al.), `roboparty.github.io/P-BFM/`, browser demo `roboparty.github.io/P-BFM/interactive/`, `roboparty.com/documents/party-os?doc=p-bfm&lang=en`, and `lab.roboparty.com/en/projects/p-bfm`.

## Key Takeaways Extracted

1. **Terrain-Invariant Intent + Depth-Conditioned Realization**: P-BFM encodes body features via a terrain-agnostic backward map `B(x)` (`256-D`, norm `16`) and executes intents via a depth-conditioned perceptive actor (`8` frames of `18x32` G1 / `18x36` RP1 depth -> CNN + GRU + `721->512->256->3` yaw-frame velocity estimator) trained with only `40` flat-ground LaFAN motions and online interaction across `7` simulated terrain families (`192,020,480` steps on `8x H200` in ~10 hours).
2. **Explicit Root Instructions (ERI)**: Adds masked relative heading (`2-D`) and heading-frame planar velocity (`3-D`) targets alongside `z`, preventing heading drift and stepping-in-place. Removing heading increases unseen SOMA heading error from `6.7°` to `14.6°`; removing velocity increases unseen horizontal velocity error from `0.21` to `0.32 m/s`.
3. **Simulation & Hardware Numbers (Literature Claims)**: On `994` unseen SOMA motions across `7` terrains (`10` difficulty rows), P-BFM reports `0.13 ± 0.06 rad` joint-angle MAE, `0.21 ± 0.12 m/s` velocity error, `6.7 ± 4.7°` heading error, `0.026 ± 0.016 cm` foot sliding, and `61.4%` `RR@5s` recovery (vs `16.6%` for `UFO` and `0.5%` for `PMT`). Real-world Unitree G1 + RealSense D435i (`480x270 @ 60 Hz`, `50 Hz` CPU depth encoder) demonstrates qualitative zero-shot teleoperation, tracking, goal reaching, reward inference, and obstacle/stair perturbation recovery.
4. **Weights & Controller Boundaries**: `Roboparty/P-BFM` does **not** release pretrained checkpoints for local CLI inference/export (users must train from scratch, while a ~200 MB WebAssembly/ONNX preview runs in-browser at `/interactive/`) and excludes a real-robot joint-command controller; RP1 (`24`-DoF) has only passed short/smoke checks and ONNX parity.

## Wiki Pages Updated

- [Project: P-BFM (Perceptive Behavioral Foundation Models)](../projects/p-bfm.md)
