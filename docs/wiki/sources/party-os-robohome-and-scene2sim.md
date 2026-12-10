---
title: "Source: Party OS RoboHome & Scene2Sim Documentation and Paper Survey"
type: source
status: active
confidence: high
evidence_tier: literature-claim
created: 2026-12-10
updated: 2026-12-10
last_verified: 2026-12-10
verified_at: 2026-12-10
sources_read:
  - "https://github.com/Roboparty/RoboHome (README.md, USAGE.md, paper_eval/README.md, LICENSE)"
  - "https://roboparty.github.io/RoboHome/"
  - "https://lab.roboparty.com/en/projects/robohome"
  - "https://arxiv.org/abs/2611.37700"
  - "https://arxiv.org/html/2611.37700v1"
  - "https://github.com/Roboparty/Scene2Sim (README.md, README_EN.md, KNOWN_LIMITATIONS.md, docs/example/RESULTS.md, public_contract/CAPABILITIES.md, LICENSE)"
  - "https://huggingface.co/spaces/Wgeorge321/roboparty-real2sim-showcase"
sources_inaccessible:
  - "https://roboparty.com/documents/party-os?doc=robohome&lang=en (200 silent fallback to Introduction; generate still listed)"
  - "https://roboparty.com/documents/party-os?doc=scene2sim&lang=en (200 silent fallback to Introduction)"
  - "https://lab.roboparty.com/en/projects/scene2sim (404)"
  - "RoboHome Hugging Face dataset & 20K/60K assets (Coming soon; furniture pool & RPLAN seeds unbundled)"
maturity: "upstream-fork"
supersedes: []
superseded_by: null
repo_refs: {}
sources:
  - "../raw/articles/2026-12-10-party-os-robohome-and-scene2sim.md"
related_adrs: []
relations:
  applies_to: []
  depends_on: []
  uses: []
  validates: []
  contradicts: []
---

# Source: Party OS RoboHome & Scene2Sim Documentation and Paper Survey

Strictly factual source card compiled from the READMEs, project pages, limitation docs, and `arXiv:2611.37700` captured in [2026-12-10-party-os-robohome-and-scene2sim.md](../raw/articles/2026-12-10-party-os-robohome-and-scene2sim.md). No implementation source code was inspected (`evidence_tier: literature-claim`).

## Provenance

- **Raw Clipping**: [2026-12-10-party-os-robohome-and-scene2sim.md](../raw/articles/2026-12-10-party-os-robohome-and-scene2sim.md)
- **Repositories & Paper Covered**:
  - `Roboparty/RoboHome` (`fork=false`, `170`★, `RoboHome Noncommercial License 1.0`, `arXiv:2611.37700`)
  - `Roboparty/Scene2Sim` (`fork=false`, `39`★; `LICENSE` file is `MIT`, while `README.md` / `README_EN.md` badge states `Apache-2.0`)

## Key Takeaways Extracted

1. **`RoboHome` Architecture & Release Split**: Combines affordance-constrained whole-home layout (semantic-envelope pre-layout + real-asset joint search on RPLAN floorplans without asset rescaling, exported to Isaac Sim USD) with demonstration-free long-horizon trajectory generation (`Seedance 2.0` -> `GenHOI` + `GMR` -> `Claude Opus 5.5` programs -> **MuJoCo 50 Hz** rollouts under frozen `PartyMimic` -> Isaac Sim renders). The GitHub release ships the scene generation pipeline and 5 demo plans, while the `120K+` asset pool, RPLAN floorplans, `20K+` scenes, `60K+` trajectories (`~750 h`), and trajectory-execution pipeline remain unbundled (`Coming soon`).
2. **`Scene2Sim` Real-to-Sim & Package Interop**: Unlisted in `Party_OS` and `lab.roboparty.com`, `Scene2Sim` freezes 7 input modalities, decomposes 3DGS into UV-textured PBR objects + CoACD concave collisions + excised backgrounds, verifies in MuJoCo, generates Digital Cousins, and exports metric Z-up `ras/scene-package/1` bundles consumed by `RoboRAS` and `RoboHome`.
3. **Portal Drift**: `RoboHome` replaces `generate` on `Party_OS` GitHub (`2026-11-27` on `lab.roboparty.com`), whereas `roboparty.com/documents/party-os` omits both `RoboHome` and `Scene2Sim` and still displays `generate`.

## Wiki Pages Updated

- [Party OS: RoboHome & Scene2Sim](../projects/robohome-and-scene2sim.md)
