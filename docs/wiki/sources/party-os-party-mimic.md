---
title: "Source: PartyMimic Documentation & Project Page (2026-12-10)"
type: source
status: active
confidence: high
evidence_tier: literature-claim
created: 2026-12-10
updated: 2026-12-10
last_verified: 2026-12-10
verified_at: 2026-12-10
sources_read:
  - "https://github.com/Roboparty/PartyMimic (README.md, THIRD_PARTY_NOTICES.md)"
  - "https://github.com/Roboparty/Party_OS/blob/main/docs/mimiclite-vs-partymimic.md"
  - "https://github.com/Roboparty/Party_OS/blob/main/README.md"
  - "https://roboparty.github.io/PartyMimic/"
  - "https://lab.roboparty.com/en/projects/partymimic"
sources_inaccessible:
  - "https://roboparty.com/documents/party-os?doc=partymimic&lang=en (silent 200 fallback to Introduction; ?doc=partymimic page missing)"
  - "https://api.github.com/repos/Roboparty/PartyMimic (HTTP 403 unauthenticated API rate limit)"
maturity: "upstream-fork"
supersedes: []
superseded_by: null
repo_refs: {}
sources:
  - "../raw/articles/2026-12-10-party-os-party-mimic.md"
related_adrs: []
relations:
  applies_to:
    - "../embodiments/unitree-g1-and-rp1.md"
  depends_on: []
  uses: []
  validates: []
  contradicts: []
---

# Source: PartyMimic Documentation & Project Page (2026-12-10)

Factual summary card compiled strictly from RoboParty documentation and project pages archived in [2026-12-10-party-os-party-mimic.md](../raw/articles/2026-12-10-party-os-party-mimic.md) (`literature-claim`; no implementation source code inspected).

## Provenance

- **Raw Receipt**: [2026-12-10-party-os-party-mimic.md](../raw/articles/2026-12-10-party-os-party-mimic.md)
- **Repository**: `Roboparty/PartyMimic` (`fork=False`, MIT code license, derived from MIT-licensed `BlinkMimic`, `supermimic_vibed`, and `InstantTrack`; external datasets and derived checkpoints retain their respective dataset licenses).
- **Portal Coverage Discrepancy**: Live on `Roboparty/Party_OS` (`NEW` under `Motion Control Infra`) and `lab.roboparty.com/en/projects/partymimic` (`System0`, dated `2026-11-07`), but absent from `roboparty.com/documents/party-os` (`?doc=partymimic` silently returns `Party OS Introduction`).

## Key Takeaways Extracted

1. **Model-Based BPTT Recipe**: Trains a whole-body tracker by fitting an online MLP world model in `mjlab` / `MuJoCo Warp` and backpropagating analytic tracking rewards through 32 imagined steps closed by a terminal critic gradient, using the `Muon` optimizer (`--muon_wd 0.1`), `--std_scale 0.35`, `--pi_ref_skip`, `--pi_ema 0.995`, and diversity-balanced + failure-share resets (`--div_k 24`).
2. **Compute & Held-Out Accuracy (Author-Reported Sim2Sim)**: Trains on a 41-hour (`10,745`-clip, `918`-type) motion library in `28 min` (G1 MLP) / `29 min` (RP1 MLP) on one RTX 4090 (`43 min` with `--ref_enc xattn`), reaching `38.4 mm` / `37.4 mm` (G1) and `39.3 mm` / `38.7 mm` (RP1) 5-set mean body position error on held-out `MotionDecode` (`Loco-80`, `Mani-48`, `Dance-40`, `Ground-60`) and `Extreme-308` (`KungFuAthlete`), vs. `55.1 mm` (`SONIC`) and `57.1 mm` (`Mimic Lite v1.1`) on G1.
3. **Interfaces & Manipulation Extensions**: Supports full joint references and 5-keypoint (`--interface sparse5`: pelvis, torso, wrists, ankles, 10 future frames at 50 Hz = 0.20 s lookahead; `42.3 mm` MLP / `41.3 mm` xattn on RP1), privileged `--terrain` box inference (`99.05%` G1 / `99.01%` RP1 on full `BONES-SEED` in 13 / 20 min), `--grip` virtual squeezed-object + hidden 0-2 kg wrist payload training (`checkpoints/rp1_dh116s.*`), and `--act_lag 1,4` (5-20 ms) deployment latency robustness.
4. **Long-Run Stability & SuperMimic Ablation**: Full-factor ablations establish that multi-step online-refit BPTT and closed-loop observation gradients drive tracking, while `--v_clip 10 --v_clip_raw --wm_guard 5 --v_guard 5 --action_noise 0` prevent critic divergence and noise reliance up to `320k` iterations.
5. **Hardware & Agent Claims**: Project pages show physical G1 (sit/stand, manipulation) and RP1 (backflip, teleop) demos without quantitative hardware logs, and report simulated integration beneath `INTACT` and `Qwen3.6-27B` / `35B-A3B` VLM planners (`14/20` closed-loop box carry).

## Wiki Pages Updated

- [Project: PartyMimic](../projects/party-mimic.md)
