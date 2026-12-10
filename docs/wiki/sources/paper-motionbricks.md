---
title: "Source: Paper — MotionBricks (arXiv:2604.24833, 2026-12-10)"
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
  - "https://arxiv.org/abs/2604.24833"
  - "https://arxiv.org/html/2604.24833"
  - "https://nvlabs.github.io/motionbricks/"
  - "https://github.com/NVlabs/motionbricks (metadata only; implementation code not inspected)"
sources_inaccessible: []
supersedes: []
superseded_by: null
repo_refs: {}
sources:
  - "../raw/papers/2026-12-10-motionbricks-paper.md"
related_adrs: []
relations:
  applies_to: []
  depends_on: []
  uses: []
  validates: []
  contradicts: []
---

# Source: Paper — MotionBricks (arXiv:2604.24833, 2026-12-10)

Strictly factual single-source episodic card compiled from [2026-12-10-motionbricks-paper.md](../raw/papers/2026-12-10-motionbricks-paper.md) without inspecting repository implementation source code.

## Provenance

- **Raw Receipt**: [2026-12-10-motionbricks-paper.md](../raw/papers/2026-12-10-motionbricks-paper.md)
- **Paper**: *MotionBricks: Scalable Real-Time Motions with Modular Latent Generative Model and Smart Primitives*, Tingwu Wang*, Olivier Dionne*, Michael De Ruyter et al. (NVIDIA / ETH Zürich / SFU / UT Austin), `arXiv:2604.24833v1` (`2026-04-27`), *ACM Transactions on Graphics* 45(4), DOI `10.1145/3811334` (`SIGGRAPH 2026`, CC BY 4.0).
- **Project & Upstream Repo**: `https://nvlabs.github.io/motionbricks/`, `https://github.com/NVlabs/motionbricks` (`1,869`★ as of `2026-12-10`).
- **Party OS / Ark Nexus Status**: Absent from all official RoboParty Party OS surfaces (`Party_OS@e89f186`, `roboparty.com`, `lab.roboparty.com/en/projects/motionbricks -> 404`). Referenced in Ark Nexus `site/projects/motion-generation/` (early Newton/hardware trial video, no local Ark Nexus repo module).

## Key Takeaways Extracted

1. **Data Scale (`350k` / `700h` + `BONES-SEED` `140k`)**: Trained at `30` fps (`T = 12..64` frames) on `700` hours / `350,180` clips (`315,162` train / `35,018` test across `36` categories, `203` activities, `9,285` content types, `163` performers), plus public `BONES-SEED` (`143,792` clips on `bones-studio/seed`), `HumanML3D` (`28.6 h`), and `LaFAN1-G1` (`4.6 h`, `34` joints).
2. **Modular Latent Backbone & Real-Time Speed (`2 ms` / `15,000 FPS`)**: Combines a root-disentangled multi-head VQ-VAE tokenizer (`23.5M` params, `4x` temporal downsampling, `K` codebooks with `128–256` tokens/head up to `10^9` capacity), a two-step Root Module (`50M` params) predicting timing $T_2$ and global root $\{r_g\}$, and a single-pass masked-token Pose Module (`150M` params, `16` layers, `1024` dim). Exported via ONNX/TensorRT, reaches **`2 ms` latency (`15,000 FPS`)** on RTX 5090 and **`5 ms`** onboard Jetson Orin.
3. **Smart Primitives (Zero-Shot Runtime Interface)**: Unifies downstream authoring around keyframe constraints without backbone fine-tuning. **Smart Locomotion** performs 4-stage progressive root refinement (`naive -> critically damped spring -> root module -> decoder`) with keyframe-level style blending; **Smart Object** uses intent keyframes with drop-frame tolerance $\tau$ (`0` hard, `>0` soft), pivot-rotation flag $\omega$, and UE5 box-trace/socket/transform bindings (`<10 min` authoring).
4. **Benchmarks, G1 Deployment & Limitations**: On `350k` (`Table 3`), achieves `1.054` FID, `86.5%` human-eval win rate, `92.6%` foot contact accuracy, `0.003` foot skate, and `99.6%` reaching success (`<=5 cm`, `<=15 deg`); leads FID/reach across `LaFAN1-G1` (`61.1%` reach), `HumanML3D` (`98.9%`), and `Bones-70k` (`99.6%`). On Unitree G1, GMR-retargeted `350k` feeds MotionBricks on Jetson Orin (`5 ms`, `10 Hz` replanning) driving the **SONIC** tracking controller. Key gaps: real-world robots lack privileged object/terrain geometry (disabling Smart Object), planner lacks self-collision/hardware physics awareness, and dataset lacks finger/object motion and continuous terrain.

## Wiki Pages Updated

- [Project: Broader DynamiX Ark Humanoid Research Tracks](../projects/humanoid-research-tracks.md)
