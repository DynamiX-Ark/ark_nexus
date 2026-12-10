---
title: "Source: Papers — OpenDriveLab EgoHumanoid & EgoHumanoid-V2 (arXiv:2602.10106, arXiv:2609.37181, 2026-12-10)"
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
  - "https://arxiv.org/abs/2602.10106"
  - "https://arxiv.org/html/2602.10106"
  - "https://arxiv.org/abs/2609.37181"
  - "https://arxiv.org/html/2609.37181"
  - "https://opendrivelab.com/EgoHumanoid/"
  - "https://opendrivelab.com/EgoHumanoid-V2/"
  - "https://github.com/OpenDriveLab/EgoHumanoid (metadata only; implementation code not inspected)"
  - "https://github.com/OpenDriveLab/EgoHumanoid-V2 (metadata only; implementation code not inspected)"
  - "https://raw.githubusercontent.com/Roboparty/Party_OS/main/scripts/build_roadmap.py"
  - "https://roboparty.com/documents/party-os?doc=introduction&lang=en"
sources_inaccessible:
  - "https://lab.roboparty.com/en/projects/egohumanoid (404)"
  - "https://lab.roboparty.com/en/projects/ego-humanoid (404)"
supersedes: []
superseded_by: null
repo_refs: {}
sources:
  - "../raw/papers/2026-12-10-egohumanoid-paper.md"
related_adrs: []
relations:
  applies_to: []
  depends_on: []
  uses: []
  validates: []
  contradicts: []
---

# Source: Papers — OpenDriveLab EgoHumanoid & EgoHumanoid-V2 (arXiv:2602.10106, arXiv:2609.37181, 2026-12-10)

Strictly factual single-source episodic card compiled from [2026-12-10-egohumanoid-paper.md](../raw/papers/2026-12-10-egohumanoid-paper.md) without inspecting repository implementation source code.

## Provenance

- **Raw Receipt**: [2026-12-10-egohumanoid-paper.md](../raw/papers/2026-12-10-egohumanoid-paper.md)
- **Paper 1 (V1)**: *EgoHumanoid: Unlocking In-the-Wild Loco-Manipulation with Robot-Free Egocentric Demonstration*, Modi Shi*, Shijia Peng*, Jin Chen* et al. (OpenDriveLab / HKU / SII / Beihang), `arXiv:2602.10106v2` (`2026-06-04`, RSS 2026), `https://opendrivelab.com/EgoHumanoid/`, `https://github.com/OpenDriveLab/EgoHumanoid` (`265`★).
- **Paper 2 (V2)**: *EgoHumanoid-V2: Human-to-Humanoid Transfer of Coordinated Whole-Body Skills for Loco-Manipulation*, Jin Chen, Yiming Jiang, Chongyang Xu et al. (OpenDriveLab / HKU / Alibaba / SII / Fudan / Beihang / Sichuan Univ / Archon Robotics), `arXiv:2609.37181v1` (`2026-09-29`), `https://opendrivelab.com/EgoHumanoid-V2/`, `https://github.com/OpenDriveLab/EgoHumanoid-V2` (`89`★).

## Key Takeaways Extracted

1. **Party OS `Ego Humanoid` vs. OpenDriveLab Verification**: Party OS (`Party_OS/scripts/build_roadmap.py`, `roboparty.com/documents/party-os?doc=introduction`) lists `Ego Humanoid` (`无本体数采（Ego Humanoid）`) strictly as an unlinked `roadmap-only` placeholder for robot-free human capture, and `/en/projects/ego{,-}humanoid` returns `404` on `lab.roboparty.com`. Neither Party OS nor Ark Nexus `roadmap/README.md` cites OpenDriveLab's `EgoHumanoid` / `EgoHumanoid-V2` papers or repos; OpenDriveLab is an independent external academic/industry line addressing the same conceptual slot.
2. **EgoHumanoid V1 (`arXiv:2602.10106`, RSS 2026) — Decoupled VLA Co-Training**: Captures in-the-wild human demos via PICO VR + 5 trackers + head-mounted ZED X Mini (`39.7 s/ep` vs `62.1 s` teleop, `~2x` faster), applies **MoGe depth reprojection (`-0.25 ± 0.05 m`) + Stable Diffusion 2.0 inpainting** for view alignment, and maps actions to an **`18-D` @ `20 Hz`** unified space (`12-D` pelvis-frame delta EE + `3-D` discrete locomotion bins + `2-D` curvature-based binary gripper + `1-D` `delta_height`, no proprioception) over `GR00T-WholeBodyControl` on Unitree G1 + Dex3. Co-training $\pi_{0.5}$ (`100` robot + `300` human demos) raises real-world scores from `59% -> 78%` in-domain and **`31% -> 82%` (`+51%` pts)** in unseen home/outdoor/retail scenes.
3. **EgoHumanoid-V2 (`arXiv:2609.37181`) — Coordinated Whole-Body Zero-Shot Transfer**: Replaces decoupled control with a frozen **SONIC** whole-body tracker (`43-D` state $q_t$, `64-D` SONIC token $z_t$ + `12-D` BrainCo Revo2 commands at `50 Hz`) and **coarse-to-fine offline action alignment ($H \to H+K \to H+K+D_s$)** using constrained IK ($K$) plus dynamics-aware token optimization ($D$) through a `2`-layer `64`-width SiLU MLP response model trained on `345,080` BONES-SEED G1 perturbation pairs (online IK failed all `60` stability runs). Pairs with blue-glove SAM2 + DiffuEraser robot-arm rendering and image augmentation.
4. **V2 Zero-Shot Benchmarks & Limitations**: Across 4 real-world tasks (`Close Laptop`, `Open Fridge`, `Pull Curtain`, foot-operated `Close Drawer`), $\pi_{0.5}$ trained on `200` aligned human demos/task with **zero target-task robot demos** achieves `51.67%` mean partial-completion score (`3.41 cm / 6.71 deg` tracking error, down from `11.21 cm / 21.22 deg` at $H$), matching `50` robot teleop demos on Pull Curtain (`53.33%` vs `56.67%`) at **`76.36%` lower collection labor** (`33.30` vs `140.85` person-seconds). Key limitations: `1.49 s/frame` offline alignment cost, residual alignment instability, and task-specific checkpoints.

## Wiki Pages Updated

- [Project: Broader DynamiX Ark Humanoid Research Tracks](../projects/humanoid-research-tracks.md)
