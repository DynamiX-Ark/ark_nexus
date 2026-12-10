---
title: "Source: MimicLite Ecosystem & Technical Report (2026-12-10)"
type: source
status: active
confidence: high
evidence_tier: literature-claim
created: 2026-12-10
updated: 2026-12-10
last_verified: 2026-12-10
verified_at: 2026-12-10
sources_read:
  - "https://github.com/Roboparty/MimicLite (README.md, .gitmodules, LICENSE, mimic-lite.pdf)"
  - "https://github.com/EGalahad/mimic-lite (README.md, docs/checkpoints.md)"
  - "https://github.com/EGalahad/sim2real (README.md, docs/artifacts.md, docs/src/data/gpu_hours_provenance.json)"
  - "https://github.com/EGalahad/any4hdmi (README.md, docs/dataset_format.md, docs/pipeline.md)"
  - "https://github.com/Agent-3154/active-adaptation (README.md)"
  - "https://github.com/Roboparty/Party_OS/blob/main/docs/mimiclite-vs-partymimic.md"
  - "https://roboparty.com/documents/party-os?doc=mimiclite&lang=en"
  - "https://roboparty.com/documents/party-os?doc=mimiclite&lang=zh"
  - "https://lab.roboparty.com/en/projects/mimiclite"
  - "https://egalahad.github.io/sim2real/leaderboard/"
sources_inaccessible:
  - "https://api.github.com/repos/Roboparty/MimicLite (HTTP 403 unauthenticated API rate limit)"
  - "https://api.github.com/repos/EGalahad/mimic-lite (HTTP 403 unauthenticated API rate limit)"
  - "Google Drive checkpoint and sim2real artifact bundles (external Drive links not downloaded locally)"
maturity: "upstream-fork"
supersedes: []
superseded_by: null
repo_refs: {}
sources:
  - "../raw/articles/2026-12-10-party-os-mimic-lite.md"
related_adrs: []
relations:
  applies_to:
    - "../embodiments/unitree-g1-and-rp1.md"
  depends_on: []
  uses: []
  validates: []
  contradicts: []
---

# Source: MimicLite Ecosystem & Technical Report (2026-12-10)

Factual summary card compiled strictly from RoboParty / EGalahad documentation, `mimic-lite.pdf`, and the `sim2real` leaderboard archived in [2026-12-10-party-os-mimic-lite.md](../raw/articles/2026-12-10-party-os-mimic-lite.md) (`literature-claim`; no implementation source code inspected).

## Provenance

- **Raw Receipt**: [2026-12-10-party-os-mimic-lite.md](../raw/articles/2026-12-10-party-os-mimic-lite.md)
- **Meta-Repo + External Ecosystem**: `Roboparty/MimicLite` (`fork=False`, `GPL-3.0-or-later`) is a landing meta-repository with SSH `.gitmodules` pointing to `EGalahad/mimic-lite` (training/export), `Agent-3154/active-adaptation` (simulation backends & launchers), and `EGalahad/sim2real` (deployment & leaderboard), paired with `EGalahad/any4hdmi` (motion conversion/FK cache). Note `EGalahad/mimic-lite` README now instructs independent cloning inside `active-adaptation/projects/mimic-lite`.
- **Technical Report & Portals**: `mimic-lite.pdf` (`19` pages, `2026-07-16`), `roboparty.com?doc=mimiclite` (`en` & `zh`), `lab.roboparty.com/en/projects/mimiclite` (`System0`), and `Party_OS/docs/mimiclite-vs-partymimic.md`.

## Key Takeaways Extracted

1. **System-Level Model-Free Tracking**: Trains `PPO` and 3-stage `PPO-ROA` (`Train -> Adapt -> Finetune`) general motion trackers in `mjlab` (pinning `mujoco<3.8`) or `IsaacLab`, reaching `82.3 kFPS/GPU` (RTX 4090) and `91.8 kFPS/GPU` (H200) via `mjlab` batching (`3.2x-3.4x` vs. `IsaacLab`), `torch.compile` kinematics/error fusion, disjoint FP16 rank-sharded motion loading, and `0.4 m` root-drift truncation with bootstrapping.
2. **Low-Latency 0.08 s Contract & Multi-Robot Releases**: Requires `4` future reference frames (`0.08 s` at `50 Hz`; ROA teacher uses `0.32 s` / `16` frames), with released Google Drive bundles for `G1` (`MimicLite-PPO` `92.3 GPU-h`, `MimicLite-ROA` `173.2 GPU-h`, `MimicLite v1.1` `50.106 GPU-h`), `RP1` (`28` and `24` DoF), `H2`, and `A3`.
3. **`sim2real` `MotionDecode` Leaderboard (G1, CPU ORT)**: `Mimic Lite v1.1` ranks `#1` on `Locomotion-80 + Manipulation-48` (`26.68 mm` body pos, `22.86 mm` wrist pos, `0.303 m` global root, `96.5%` progress; `Ground-60` `144.66 mm` / `65.54%`, `Dance-40` `43.13 mm` / `55.84%`), while `MimicLite-PPO` achieves `0.255 m` global root error and `97.6%` progress.
4. **Qualitative Hardware Scope**: Demonstrates physical Unitree G1 PICO teleoperation (~`0.1 s` latency) and dynamic offline replay, while `mimic-lite.pdf` Section 6 explicitly notes hardware evidence remains primarily qualitative without standardized real-robot disturbance benchmarks; `A3` sim2real/ONNX remains unverified.

## Wiki Pages Updated

- [Project: MimicLite](../projects/mimic-lite.md)
