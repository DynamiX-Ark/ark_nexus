---
title: "Source Paper: RoboHome (arXiv:2611.37700v1)"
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
  - "https://arxiv.org/abs/2611.37700"
  - "https://arxiv.org/html/2611.37700v1"
  - "../raw/articles/2026-12-10-party-os-robohome-and-scene2sim.md"
  - "../raw/papers/2026-12-10-robohome-paper.md"
sources_inaccessible: []
supersedes: []
superseded_by: null
repo_refs: {}
sources:
  - "../raw/papers/2026-12-10-robohome-paper.md"
related_adrs: []
relations:
  applies_to:
    - "../projects/robohome-and-scene2sim.md"
  depends_on: []
  uses:
    - "../sources/party-os-robohome-and-scene2sim.md"
  validates: []
  contradicts: []
---

# Source Paper: RoboHome (`arXiv:2611.37700v1`)

Strictly single-source episodic paper card anchored to [2026-12-10-robohome-paper.md](../raw/papers/2026-12-10-robohome-paper.md), reconciling the bibliographic metadata and Stage 1 full-paper digest archived in [2026-12-10-party-os-robohome-and-scene2sim.md](../raw/articles/2026-12-10-party-os-robohome-and-scene2sim.md) (`evidence_tier: literature-claim`; no local simulation or hardware runs).

## Provenance

- **Raw Paper Receipt**: [2026-12-10-robohome-paper.md](../raw/papers/2026-12-10-robohome-paper.md)
- **Title & Authors**: *RoboHome: Whole-Home Simulation Scene and Data Generation for Embodied Long-Horizon Loco-Manipulation* — Haifeng Zhang, Yuchen Wang, Yuchen Bian, Ningze Qi, Shengze Xu, Qizhao Geng, Haoyang Luo, Hanbing Zhang, Qimai Yan, Zhexiong Wang, Zengxiang Huang, Rui Song, Jianjie Chen, Guangxin Yang, Junhan Sun, Qiaozhi Wang (`arXiv:2611.37700v1`, `2026-11-27`).
- **Stage 1 Digest & Source Card**: [2026-12-10-party-os-robohome-and-scene2sim.md](../raw/articles/2026-12-10-party-os-robohome-and-scene2sim.md) and [Source: Party OS RoboHome & Scene2Sim](party-os-robohome-and-scene2sim.md).

## Key Paper Takeaways (`literature-claim`)

1. **Affordance-Constrained Two-Stage Scene Generation**: Combines `5 cm` voxel semantic-envelope DFS pre-layout and `0.4 m` grid joint asset-pose optimization without asset rescaling on RPLAN floorplans (`91.7%` saved scenes vs. `63.3%` Holodeck and `48.3%` EmbodiedGen V2; `0.2%` collision rate; Q-Align Quality `3.97` / Aesthetics `3.13`), noting the default $r_b = 0.175\text{ m}$ traversal check is smaller than G1/RP1/Luna footprints.
2. **Demonstration-Free Long-Horizon Trajectory Pipeline**: Uses coding-agent programs (`Claude Opus 5.5`), synthesized video (`Seedance 2.0` -> `GenHOI` + `GMR`), and frozen `50 Hz` `PartyMimic` MuJoCo rollback/replay (`a_t in R^40` on G1) to generate `60K+` trajectories across `20K+` scenes (`Unitree G1`, `RoboParty RP1`, `Gento Luna`).
3. **G1 Data Yield & Policy Benchmarks (Table 6)**: Achieves `87.3%` average trajectory pass rate at `~$70`/h API cost (`$0.92`/traj) across 6 tasks, enabling `ACT`, `pi_0.5`, and `GR00T N1.7` (`35–75%`) policy evaluation in simulation.

## Related Wiki Pages

- [Source: Party OS RoboHome & Scene2Sim](party-os-robohome-and-scene2sim.md)
- [Party OS: RoboHome & Scene2Sim (Whole-Home & Real-to-Sim Scene Generation)](../projects/robohome-and-scene2sim.md)
