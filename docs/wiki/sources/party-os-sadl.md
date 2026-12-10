---
title: "Source: SADL Paper, Repos & RoboParty Lab Page (2026-12-10)"
type: source
status: active
confidence: high
evidence_tier: literature-claim
created: 2026-12-10
updated: 2026-12-10
last_verified: 2026-12-10
verified_at: 2026-12-10
sources_read:
  - "https://github.com/Roboparty/SADL (README.md, RESULTS.md at 90214cd)"
  - "https://github.com/zju3dv/SADL (README.md, RESULTS.md, docs/TRAINING.md, NOTICE.md at 45dc31a)"
  - "https://zju3dv.github.io/SADL/"
  - "https://lab.roboparty.com/en/projects/sadl"
  - "https://arxiv.org/abs/2611.21596"
  - "https://arxiv.org/html/2611.21596"
  - "https://github.com/DavidSunok/CLEAR-LeWM (README.md)"
sources_inaccessible:
  - "https://roboparty.com/documents/party-os?doc=sadl&lang=en (missing doc slug; silent HTTP 200 fallback serving Party OS Introduction)"
  - "https://paperswithcode.co/paper/2611.21596#results (linked badge in zju3dv/SADL README; external leaderboard not fetched)"
  - "Image-classification (arXiv:2611.21596 Section 4.6) and ImageNet-100 mainstream SSL (VICReg/BYOL/MoCo v3/SimCLR in zju3dv/SADL README and zju3dv.github.io/SADL) training code (unshipped in zju3dv/SADL world-model repo)"
maturity: "upstream-fork"
supersedes: []
superseded_by: null
repo_refs: {}
sources:
  - "../raw/articles/2026-12-10-party-os-sadl.md"
related_adrs: []
relations:
  applies_to:
    - "../projects/humanoid-research-tracks.md"
  depends_on: []
  uses: []
  validates: []
  contradicts: []
---

# Source: SADL Paper, Repos & RoboParty Lab Page (2026-12-10)

Strictly factual source card summarizing `zju3dv/SADL`, `Roboparty/SADL`, `lab.roboparty.com/en/projects/sadl`, `zju3dv.github.io/SADL/`, and `arXiv:2611.21596v1` captured in [2026-12-10-party-os-sadl.md](../raw/articles/2026-12-10-party-os-sadl.md). All claims are `literature-claim` extracted without reading implementation source files or executing local runs.

## Provenance

- **Raw Receipt**: [2026-12-10-party-os-sadl.md](../raw/articles/2026-12-10-party-os-sadl.md)
- **Active Upstream Repo**: `zju3dv/SADL` (`fork=False`, MIT, `45dc31a`, `2026-11-23`)
- **RoboParty Fork**: `Roboparty/SADL` (`fork=True`, `parent=zju3dv/SADL`, MIT, `90214cd`, `2026-11-19`, `behind=1` vs `zju3dv:main`)
- **Paper & Portals**: `arXiv:2611.21596v1` (`2026-11-16`), `zju3dv.github.io/SADL/`, `lab.roboparty.com/en/projects/sadl` (note `roboparty.com/documents/party-os?doc=sadl` is missing and silently falls back to `Introduction`).

## Key Takeaways Extracted

1. **BN Projector Null-Space Diagnosis**: Shows that at initialization, encoder features $H$ are dominated by a shared component (`~0.01%` sample-variation energy) that BatchNorm subtracts out (`J_P` null space), starving `H` of gradients from post-projector Demand Regularizers (`D(Z)`) and task losses.
2. **One-Sided Supply And Demand Loss (`SADL`)**: Measures detached demand capacity $q = \sqrt{q_{\mathrm{reg}} q_{\mathrm{exc}}}$ at $Z$ and encoder supply capacity $k = \min\{k_{\mathrm{exc}}, k_{\mathrm{tr}}\}$ on $H$, applying $\mathcal{S}(H, \operatorname{sg}(Z)) = [\log(q+\epsilon) - \log(k+\epsilon)]_+^2$ with zero extra trainable parameters or architecture/inference changes.
3. **Control & Collapse Prevention Gains**: Cuts 10-seed collapse rate from `50%` to `0%` across single-task and 4-task `LeWM` and `INTACT`, boosts epoch-1 encoder effective rank `3.4–6.4x`, cuts prediction loss to `1/20–1/303`, achieves `94.78–95.58%` Official SR (`95.42–95.72%` CLEAR v1.0.0 Moderate) on INTACT, and rescues collapsed checkpoints (`18.9% -> 68.3%`).
4. **Physical Grounding Boundary**: World-model experiments cover the 4 non-humanoid visual-control tasks (`PushT`, OGBench `Cube`, DMC `Reacher`, `TwoRoom`) plus image/SSL benchmarks; zero humanoid or hardware experiments are reported.
5. **Doc-vs-Paper Parameter Note**: `zju3dv/SADL/docs/TRAINING.md` specifies `SIGReg 0.015`, whereas `arXiv:2611.21596v1` Table 7 reports `SIGReg lambda_D = 0.03`.

## Wiki Pages Updated

- [SADL](../projects/sadl.md)
