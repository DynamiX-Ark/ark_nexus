---
title: "Source: TWIST — Teleoperated Whole-Body Imitation System (arXiv:2505.02833)"
type: source
status: active
confidence: high
evidence_tier: literature-claim
created: 2026-12-10
updated: 2026-12-10
last_verified: 2026-12-10
verified_at: 2026-12-10
sources_read:
  - "https://arxiv.org/html/2505.02833v1"
  - "https://arxiv.org/html/2505.02833v1/rl+bc_v2.png"
  - "https://arxiv.org/html/2505.02833v1/bar_chart_v2.svg"
sources_inaccessible: []
maturity: "upstream-fork"
supersedes: []
superseded_by: null
repo_refs: {}
sources:
  - "../raw/papers/2026-12-10-twist-paper.md"
related_adrs: []
relations:
  applies_to:
    - "../embodiments/unitree-g1-and-rp1.md"
  depends_on: []
  uses: []
  validates: []
  contradicts: []
---

# Source: TWIST — Teleoperated Whole-Body Imitation System (arXiv:2505.02833)

Strictly factual episodic card summarizing *TWIST: Teleoperated Whole-Body Imitation System* (`arXiv:2505.02833v1`, Stanford University & Simon Fraser University, `2025-05-05`) from [2026-12-10-twist-paper.md](../raw/papers/2026-12-10-twist-paper.md). No repository implementation code was inspected (`evidence_tier: literature-claim`, `maturity: "upstream-fork"`).

## Provenance

- **Raw Paper Digest**: [2026-12-10-twist-paper.md](../raw/papers/2026-12-10-twist-paper.md)
- **Authors**: Yanjie Ze, Zixuan Chen, João Pedro Araújo, Zi-ang Cao (Stanford University), Xue Bin Peng (Simon Fraser University), Jiajun Wu, C. Karen Liu
- **Paper URLs**: `https://arxiv.org/html/2505.02833v1`, `https://arxiv.org/abs/2505.02833`, `https://humanoid-teleop.github.io`

## Key Takeaways Extracted

1. **MoCap -> Online Retarget -> RL+BC Pipeline**: Curates `>15,000` offline AMASS/OMOMO clips (`~42 h`, PHC-like + temporal smoothness) plus `150` random in-house MoCap clips (`~0.5 h`) processed by an online Mink IK retargeter that jointly optimizes 3D joint positions and orientations (reducing sum of tracking error metrics from `2.36`/`2.09` to `2.09`/`1.52`). Trains a privileged PPO teacher $\pi_{\text{tea}}$ in IsaacGym (`2 s` future frames, local-frame targets) and distills a single-frame proprioceptive student $\pi_{\text{stu}}$ via hybrid RL+BC ($L_{\text{RL}} + \lambda D_{\text{KL}}(\pi_{\text{stu}} \parallel \pi_{\text{tea}})$) with `[0, 20] N` end-effector force perturbations.
2. **Real-World Unitree G1 Deployment & Booster T1 Sim-to-Sim**: Captures OptiTrack MoCap at `120 Hz`, retargets online at `50 Hz`, runs $\pi_{\text{stu}}$ at `50 Hz` on an RTX 4090 GPU, and drives Unitree G1 (`29` DoF, `1.3 m`) `1000 Hz` PD actuators with `~0.9 s` total teleoperation lag (`0.7 s` goal generation + `0.2 s` inference). Zero-shot real-robot demos span box lifting, trash-can uprighting, soccer/door kicking while holding objects, Waltz dancing, and toe-touch reachability; Booster T1 is demonstrated in IsaacGym-to-MuJoCo sim-to-sim.
3. **50-Clip Unseen MoCap Ablations & Limitations**: Hybrid `RL+BC` achieves lower tracking error than pure `RL`, `RL+BC w/o MoCap Data`, and `DAgger` across all metrics (e.g., `0.016 m` keybody position error, `23.4 mm` feet error, `17.6 mm` hand error vs `35.1 mm` / `25.0 mm` for `DAgger`). Key limits: no egocentric visual or tactile operator feedback, G1 motor overheating after `5–10 min` of continuous operation, and non-portable OptiTrack MoCap dependency.

## Wiki Pages Updated

- [Party OS: hhtools, GMR & GVHMR](../projects/hhtools-and-retargeting.md)
