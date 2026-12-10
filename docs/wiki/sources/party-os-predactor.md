---
title: "Source: Party OS — PredActor (2026-12-10)"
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
  - "https://github.com/Roboparty/PredActor (master@ffabd76, README.md)"
  - "https://github.com/MasterYip/PredActor (master@ffabd76, README.md, docs/training.md, PredActor/diffusion_deploy/doc/DEPLOYMENT.md)"
  - "https://masteryip.github.io/predactor.github.io/"
  - "https://roboparty.com/documents/party-os?doc=predactor&lang=en"
  - "https://lab.roboparty.com/en/projects/predactor"
  - "https://arxiv.org/abs/2609.24840"
  - "https://arxiv.org/html/2609.24840"
sources_inaccessible:
  - "https://huggingface.co/MasterYip/PredActor_Artifacts (artifact weights/datasets referenced in docs, not downloaded locally)"
supersedes: []
superseded_by: null
repo_refs: {}
sources:
  - "../raw/articles/2026-12-10-party-os-predactor.md"
related_adrs: []
relations:
  applies_to: []
  depends_on: []
  uses: []
  validates: []
  contradicts: []
---

# Source: Party OS — PredActor (2026-12-10)

Strictly factual source card compiled from documentation and literature in [2026-12-10-party-os-predactor.md](../raw/articles/2026-12-10-party-os-predactor.md) without inspecting implementation source code.

## Provenance

- **Raw Receipt**: [2026-12-10-party-os-predactor.md](../raw/articles/2026-12-10-party-os-predactor.md)
- **Repositories**: `Roboparty/PredActor` (`fork=True`, `6` stars, `0/0` identical mirror of `MasterYip/PredActor`, `121` stars, `master@ffabd76`, `2026-10-23`, MIT License).
- **Paper & Pages**: `arXiv:2609.24840v3` (`2026-10-05`, Lei Ye et al., HIT / Shanghai Innovation Institute / RoboParty Lab / Tsinghua / SJTU / HexLab / SFTR), project page (`masteryip.github.io/predactor.github.io/`), `roboparty.com` doc (`?doc=predactor`), and `lab.roboparty.com/en/projects/predactor`.

## Key Takeaways Extracted

1. **Joint State–Action Diffusion with Proprioceptive Inputs**: PredActor conditions an interleaved state–action Transformer decoder (`2` layers, `4` heads, `256-D`, Diffuse-CLoC asymmetric attention + cross-attention) on `4` steps of `96-D` proprioceptive history and an optional `512-D` MotionCLIP text embedding to jointly denoise `20` future steps (`0.4 s` at `50 Hz`) of `192-D` physical states (`384-D` emphasis-projected) and `29-D` joint actions. Future states remain internal for steering while only actions go to the PD controller.
2. **Dual Guidance (CFG + CG) & Rolling NS-DDIM**: CFG strengthens text-selected motion categories (`152` ACCAD motions, BABEL labels, MotionCLIP `g1-model-xyz-clip`); CG (Whole-Body Guidance) steers internal predicted states using analytic velocity/height/destination gradients. Schedule-matched `2`-step deterministic NS-DDIM ($\eta=0$) rolling reuse and delay-coordinate interpolation fit inference onboard Jetson Orin NX.
3. **Simulation & Hardware Numbers (Literature Claims)**: In calibrated MuJoCo (`3` seeds), PredActor achieves `44/45` destination arrivals (`0.605 ± 0.029 m` error), `0.539 ± 0.075` MotionCLIP retrieval (`119/135` eligible windows vs `0.424` for `DiffuseLoco w TextCFG`), `0.511 ± 0.030` push survival (`100–500 N`), and `1.321 ± 0.011 ms` RTX 4090 actor latency (`B=5`). On Jetson Orin NX (`B=1`, FP32, offline zero-actuation callback), complete callback latency is `16.790 ms` p50 and `19.383 ms` p95 (`593/600 <= 20 ms`). Physical Unitree G1 trials report `5/5` on Stand->Walk, Walk->Jog, and Stand->Squat, and `4/5` on Squat->Stand, Stand push, and Walk push.
4. **Release State & Portal Discrepancy**: `PredActor@ffabd76` ships evaluation, IsaacLab v2.1.0 collection, MotionCLIP dyeing, BC training, and `PredActor/diffusion_deploy/` (C++/LibTorch/SDK2), with `[ ] DAgger` unchecked; the older `roboparty.com` doc (`~2026-10-20`) still describes real-robot deployment code as unreleased. PredActor has not been deployed or tested on RoboParty RP1.

## Wiki Pages Updated

- [Project: PredActor (Party OS)](../projects/predactor.md)
