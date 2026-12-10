---
title: "Source Paper: MimicLite (mimic-lite.pdf)"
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
  - "https://github.com/Roboparty/MimicLite/raw/main/mimic-lite.pdf"
  - "../raw/articles/2026-12-10-party-os-mimic-lite.md"
  - "../raw/papers/2026-12-10-mimic-lite-paper.md"
sources_inaccessible: []
supersedes: []
superseded_by: null
repo_refs: {}
sources:
  - "../raw/papers/2026-12-10-mimic-lite-paper.md"
related_adrs: []
relations:
  applies_to:
    - "../projects/mimic-lite.md"
  depends_on: []
  uses:
    - "../sources/party-os-mimic-lite.md"
  validates: []
  contradicts: []
---

# Source Paper: MimicLite (`mimic-lite.pdf`)

Strictly single-source episodic paper card anchored to [2026-12-10-mimic-lite-paper.md](../raw/papers/2026-12-10-mimic-lite-paper.md), reconciling the bibliographic metadata and Stage 1 full-report digest archived in [2026-12-10-party-os-mimic-lite.md](../raw/articles/2026-12-10-party-os-mimic-lite.md) (`evidence_tier: literature-claim`; no local simulation or hardware runs).

## Provenance

- **Raw Paper Receipt**: [2026-12-10-mimic-lite-paper.md](../raw/papers/2026-12-10-mimic-lite-paper.md)
- **Title & Attribution**: *MimicLite: Efficient and Effective General Humanoid Motion Tracking* — RoboParty Lab (`mimic-lite.pdf`, `19` pages, `2026-07-16`).
- **Stage 1 Digest & Source Card**: [2026-12-10-party-os-mimic-lite.md](../raw/articles/2026-12-10-party-os-mimic-lite.md) and [Source: Party OS — MimicLite](party-os-mimic-lite.md).

## Key Paper Takeaways (`literature-claim`)

1. **System-Optimized PPO / PPO-ROA Tracking**: Achieves `82.3 kFPS/GPU` (`RTX 4090`, `3.2x` `IsaacLab`) and `91.8 kFPS/GPU` (`H200`, `3.4x`) via `mjlab`, `torch.compile` transform/error fusion, and rank-sharded FP16 `any4hdmi` `qpos` buffers—training `Small` / `Base` / `Huge` in `11.88 / 23.60 / 111.85 GPU-h` vs. `21,000 GPU-h` for `SONIC`.
2. **Lookahead & `0.4 m` Root-Drift Truncation**: Uses `50 Hz` reference frames with `4` future frames (`0.08 s` lookahead for student vs. `0.32 s` teacher in `PPO-ROA`) and truncates rollouts at `0.4 m` horizontal root drift with value bootstrapping rather than hard termination.
3. **Hardware Evidence Limits (Section 6)**: Demonstrates PICO teleoperation and agile skills (cartwheel, aerial backflip, tiger-jump-to-shoulder-roll, spinning kick) on a physical Unitree G1 while explicitly cautioning that real-robot evidence is qualitative without standardized disturbance or failure benchmarks.

## Related Wiki Pages

- [Source: Party OS — MimicLite](party-os-mimic-lite.md)
- [Project: MimicLite](../projects/mimic-lite.md)
