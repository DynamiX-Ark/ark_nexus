---
title: "Source: UFO & TeCH Documentation and Technical Reports (2026-12-10)"
type: source
status: active
confidence: high
evidence_tier: literature-claim
created: 2026-12-10
updated: 2026-12-10
last_verified: 2026-12-10
verified_at: 2026-12-10
sources_read:
  - "https://github.com/Roboparty/UFO (README.md, LICENSE, docs/ARCHITECTURE.md, docs/TRAIN_INFERENCE.md, docs/ROBOT_ADAPTATION.md)"
  - "https://github.com/Roboparty/UFO/tree/deploy (README.md)"
  - "https://roboparty.github.io/UFO/"
  - "https://roboparty.github.io/UFO/assets/UFO.pdf"
  - "https://roboparty.com/documents/party-os?doc=ufo&lang=en"
  - "https://lab.roboparty.com/en/projects/ufo"
  - "https://roboparty.com/articles/tech"
  - "https://assets.roboparty.com/web/documents/articles/tech/TECH.pdf"
sources_inaccessible:
  - "https://lab.roboparty.com/en/projects/tech (not in lab.roboparty.com sitemap; TeCH folded into UFO)"
  - "https://roboparty.com/documents/party-os?doc=tech&lang=en (silent 200 fallback to Introduction; ?doc=tech absent)"
  - "https://api.github.com/repos/Roboparty/UFO (HTTP 403 unauthenticated API rate limit)"
maturity: "upstream-fork"
supersedes: []
superseded_by: null
repo_refs: {}
sources:
  - "../raw/articles/2026-12-10-party-os-ufo-bfm.md"
related_adrs: []
relations:
  applies_to:
    - "../embodiments/unitree-g1-and-rp1.md"
  depends_on: []
  uses: []
  validates: []
  contradicts: []
---

# Source: UFO & TeCH Documentation and Technical Reports (2026-12-10)

Factual summary card compiled strictly from RoboParty documentation, project pages, `UFO.pdf`, and `TECH.pdf` archived in [2026-12-10-party-os-ufo-bfm.md](../raw/articles/2026-12-10-party-os-ufo-bfm.md) (`literature-claim`; no implementation source code inspected).

## Provenance

- **Raw Receipt**: [2026-12-10-party-os-ufo-bfm.md](../raw/articles/2026-12-10-party-os-ufo-bfm.md)
- **Repository & Reports**: First-party `Roboparty/UFO` (`fork=False`, `CC BY-NC 4.0`; RPO assets `CERN-OHL-W-2.0`), `UFO.pdf` (`24` pages, `2026-07-14`), and standalone `TECH.pdf` (`10` pages, anonymous review Paper-ID 18, mirrored in Chinese at `roboparty.com/articles/tech`).
- **Portal & Branch Discrepancies**: `Party_OS` and `lab.roboparty.com` fold `TeCH` inside `UFO`, whereas `roboparty.com?doc=introduction` lists `TeCH` separately (`Paper (preview), demos`). Meanwhile `roboparty.com?doc=ufo` still documents the legacy `humanoidverse/` layout and `MJLab 1.4.0`, lagging behind `UFO/main`'s `2026-10-15` `ufo/` refactor (`mjlab 1.6.0` / `MuJoCo 3.11.0`).

## Key Takeaways Extracted

1. **Two Unsupervised RL Algorithms in One `mjlab` Framework**: `UFO` unifies `UFO-FB` (`--agent fb`, reproducing and scaling `BFM-Zero` with 1024-wide shared critics and supporting tracking, goal, and reward inference) and `UFO-TeCH` (`--agent tech`, contrastive temporal-distance learning built on `TLDR` with `D = 256`, `lr = 8e-7`, `update-z-every = 10`, supporting tracking and goal reaching without reward inference).
2. **Distributed Throughput & Tracking Benchmarks (Author-Reported Sim)**: On `LAFAN-40`, `UFO-FB` cuts training wall time from `45 h` (`BFM-Zero`, `1x H200`) to `6 h` (`8x H200`, `4,824.7 FPS`, `EMD 0.639`, Joint MAE `0.1178`) or `14 h` (`8x RTX 4090`, `EMD 0.693`), and reaches `12,440-12,485 FPS` under `8x H20` `BF16` (`~4 h 45-55 min` for `192M` steps on G1 and RP1). On full trajectories without early termination (`LAFAN1` / `100-Style`), `UFO-FB` (`0.1178 / 0.1278`) and `UFO-TeCH` (`0.1272 / 0.1385`) outperform `BFM-Zero` (`0.1510 / 0.1674`) and full-trajectory `SONIC` (`0.2916 / 0.1522`).
3. **Multi-Robot Adaptation & Skill Injection**: Supports `Unitree G1` (`29` DoF), `RoboParty RP1` (`24` DoF), and `RoboParty RPO` (`23` DoF, `FB` only) plus `RobotTrainingSpec` drafts for `H1`, `K1`, and `X2`. Fixed-ratio dataset mixing (`0.95 / 0.05` LaFAN + cartwheel) stabilizes skill injection to `384M` steps where naive prioritized merging diverges at `14-28M` steps.
4. **Explicit Hardware & Deployment Boundaries**: Only the `G1 FB` policy (`xuewang/ufo-g1-policy`, ~`192M` steps) is released and tested on physical hardware (`deploy` branch via ONNX Runtime CPU + ZMQ + Unitree SDK2 / CycloneDDS), with `TECH.pdf` also showing qualitative G1 hardware tests; `RP1 TeCH` is explicitly **not** hardware-tested, `RPO TeCH` is unvalidated, and `UFO/deploy` rejects `RP1`'s `oldest-first` history layout.

## Wiki Pages Updated

- [Project: UFO & TeCH](../projects/ufo-bfm.md)
