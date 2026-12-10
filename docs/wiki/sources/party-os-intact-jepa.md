---
title: "Source: INTACT (INTACT-JEPA) Paper, Repos & Party OS Docs (2026-12-10)"
type: source
status: active
confidence: high
evidence_tier: literature-claim
created: 2026-12-10
updated: 2026-12-10
last_verified: 2026-12-10
verified_at: 2026-12-10
sources_read:
  - "https://github.com/Roboparty/INTACT-JEPA (README.md, docs/METHOD.md, docs/RESULTS.md, docs/RELEASE.md, NOTICE.md at 4da43ff)"
  - "https://github.com/zju3dv/INTACT-JEPA (README.md, docs/METHOD.md, docs/RESULTS.md, NOTICE.md at f090746)"
  - "https://zju3dv.github.io/INTACT-JEPA/"
  - "https://roboparty.com/documents/party-os?doc=intact&lang=en"
  - "https://lab.roboparty.com/en/projects/intact"
  - "https://arxiv.org/abs/2607.26056"
  - "https://arxiv.org/html/2607.26056"
  - "https://github.com/DavidSunok/CLEAR-LeWM (README.md)"
sources_inaccessible:
  - "https://api.github.com/repos/Roboparty/INTACT-JEPA/compare/zju3dv:main...Roboparty:main (HTTP 404: No common ancestor between zju3dv:main and Roboparty:main)"
  - "Unshipped ClickBell AgileX Piper simulation dataset, training scripts, and real-robot deployment code (absent from zju3dv/INTACT-JEPA and Roboparty/INTACT-JEPA)"
  - "Companion config.json files inside Hugging Face INTACT-JEPA/INTACT/INTACT/ single-task E1 archives (documented as omitted, blocking direct scripts/eval.sh runs)"
maturity: "upstream-fork"
supersedes: []
superseded_by: null
repo_refs: {}
sources:
  - "../raw/articles/2026-12-10-party-os-intact-jepa.md"
related_adrs: []
relations:
  applies_to:
    - "../projects/humanoid-research-tracks.md"
  depends_on: []
  uses: []
  validates: []
  contradicts: []
---

# Source: INTACT (INTACT-JEPA) Paper, Repos & Party OS Docs (2026-12-10)

Strictly factual source card summarizing documentation, project pages, and `arXiv:2607.26056v2` captured in [2026-12-10-party-os-intact-jepa.md](../raw/articles/2026-12-10-party-os-intact-jepa.md). All claims are `literature-claim` extracted from docs and paper HTML without reading implementation source files or executing local runs.

## Provenance

- **Raw Receipt**: [2026-12-10-party-os-intact-jepa.md](../raw/articles/2026-12-10-party-os-intact-jepa.md)
- **Active Upstream Repo**: `zju3dv/INTACT-JEPA` (`fork=False`, MIT, `f090746`, `2026-12-01`)
- **RoboParty Fork**: `Roboparty/INTACT-JEPA` (`fork=True`, `parent=zju3dv/INTACT-JEPA`, MIT, `4da43ff`, `2026-07-30`, diverged with no common ancestor vs `zju3dv:main`)
- **Paper & Portals**: `arXiv:2607.26056v2` (`2026-12-03`), `zju3dv.github.io/INTACT-JEPA/`, `roboparty.com/documents/party-os?doc=intact&lang=en`, `lab.roboparty.com/en/projects/intact`

## Key Takeaways Extracted

1. **Fork & Documentation Drift (`v1` vs `v2`)**: `Roboparty/INTACT-JEPA` and `lab.roboparty.com/en/projects/intact` remain on the `2026-07-30` pre-release snapshot (`Code-Coming_Soon`; `95.33%` Direct, `96.86%` Guarded A, `89.39%` Shared E5, `2.9–5.5 ms`), whereas `zju3dv/INTACT-JEPA`, `roboparty.com/documents/party-os?doc=intact&lang=en`, and `arXiv:2607.26056v2` reflect the `2026-09-14` causal-history fix (`95.61%` Direct, `96.58%` Guarded A, `91.22%` Shared E5, `3.9–4.8 ms`) plus `2026-12-01` SADL integration.
2. **Isomorphic Intent-to-Action Formulation**: Extends LeWM (`ViT-Tiny/14`, 192-d projector, 6-layer causal Transformer Forward Predictor, `18.03M` backbone + `2.91M` 3-layer MLP action operator) using one 4-slot input `[z_s; m; z_s ⊙ m; A_omega(a_s^-)]` shared across local physical transitions (`m^local = z_{s+1} - z_s`) and stop-gradient goal intents (`m^goal = sg(z_g) - z_s`), without pointwise endpoint-matching loss.
3. **Search-Free Direct & Guarded A Inference**: After 1 training epoch on PushT, Cube, Reacher, and TwoRoom, Direct mode (`0` candidates, `3.9–4.8 ms`) achieves `95.61 ± 0.59%` macro SR (~300x faster planner latency than `1,480 ms` Actor-on CEM `300x30`), and Guarded A (`384` local candidates, `203 ms`) reaches `96.58 ± 0.44%`.
4. **Physical Grounding Boundary**: Evaluated on 4 non-humanoid visual benchmarks (`PushT`, OGBench `Cube`, DMC `Reacher`, `TwoRoom`) and a zero-shot sim-to-real `ClickBell` trial on an **AgileX Piper dual-arm platform** (`24/40 = 60%` on RTX 5060, `15–16 ms`); zero humanoid embodiment experiments exist.
5. **Released vs Unshipped Artifacts**: Code, `paper_runtime/`, and `INTACT-JEPA/INTACT` HF checkpoints are public, though single-task E1 archives omit `config.json` and the Piper `ClickBell` data/deploy code is unshipped.

## Wiki Pages Updated

- [INTACT (INTACT-JEPA)](../projects/intact-jepa.md)
