---
title: "Source: RoboParty Party OS Catalog & Org Inventory (2026-12-10)"
type: source
status: active
confidence: high
evidence_tier: literature-claim
created: 2026-12-10
updated: 2026-12-10
last_verified: 2026-12-10
verified_at: 2026-12-10
sources_read:
  - "https://github.com/Roboparty/Party_OS (commit e89f186)"
  - "https://api.github.com/orgs/Roboparty/repos?per_page=100"
  - "https://roboparty.com/documents/party-os?lang=en"
  - "https://roboparty.com/documents/party-os?lang=zh"
  - "https://roboparty.com/sitemap.xml"
  - "https://lab.roboparty.com/en/party-os"
  - "https://lab.roboparty.com/zh/party-os"
  - "https://lab.roboparty.com/en/about"
  - "https://lab.roboparty.com/zh/about"
  - "https://lab.roboparty.com/sitemap.xml"
  - "https://github.com/Roboparty/RP1"
  - "https://github.com/Roboparty/Scene2Sim"
  - "https://github.com/Roboparty/RoboRAS"
  - "https://github.com/CN-MingZheLiu/vistream"
sources_inaccessible:
  - "https://roboparty.feishu.cn/wiki/GvUxwKVeNiGa7kku6vEcvqfKn87 (302 login wall on GET / 404 on HEAD; public mirror on roboparty.com)"
  - "https://lab.roboparty.com/en/projects/partydojo (404)"
  - "https://lab.roboparty.com/en/projects/vistream (404)"
  - "https://lab.roboparty.com/en/projects/gpc (404)"
  - "https://lab.roboparty.com/en/projects/smp (404)"
  - "https://lab.roboparty.com/en/projects/motionbricks (404)"
maturity: "upstream-fork"
supersedes: []
superseded_by: null
repo_refs: {}
sources:
  - "../raw/repos/2026-12-10-party-os-catalog.md"
related_adrs: []
relations:
  applies_to: []
  depends_on: []
  uses: []
  validates: []
  contradicts: []
---

# Source: RoboParty Party OS Catalog & Org Inventory (2026-12-10)

Strictly factual source card summarizing the full inventory and cross-source discrepancies captured in [2026-12-10-party-os-catalog.md](../raw/repos/2026-12-10-party-os-catalog.md) across `Roboparty/Party_OS` (`e89f186`), `roboparty.com/documents/party-os`, `lab.roboparty.com`, and all `86` public `Roboparty` GitHub repositories.

## Provenance

- **Raw Receipt**: [2026-12-10-party-os-catalog.md](../raw/repos/2026-12-10-party-os-catalog.md)
- **Pinned GitHub Umbrella**: `Roboparty/Party_OS@e89f186` (`2026-12-09`)
- **Web Portals Audited (`200`)**: `roboparty.com/documents/party-os` (`9` live `?doc=` slugs in `en` and `zh`), `lab.roboparty.com` (`/en`, `/zh`, `/en/party-os`, `/zh/party-os`, `/en/about`, `/zh/about`, and `10` `/en/projects/*` pages).
- **Gated / Missing Targets**: Feishu Know-how wiki redirects (`302`) to login (`HEAD` returns `404`; public text mirrored at `roboparty.com/documents/party-os?doc=motion-control-know-how`); `lab.roboparty.com/en/projects/{partydojo,vistream,gpc,smp,motionbricks,romomo,rp1,kimodo}` all return `404`.

## Key Factual Findings

1. **Disjoint Three-Bucket Inventory**:
   - **Bucket A (Shipped Repos & Published Projects/Reports)**:
     - **Core 10 `lab.roboparty.com` Party OS projects + Know-How**: `RoboHome` (`Roboparty/RoboHome`, code shipped, `arXiv:2611.37700`), `hhtools` (`Roboparty/human-humanoid-tools`, code + GUI), `MimicLite` (`Roboparty/MimicLite` meta-repo wrapping `EGalahad/mimic-lite`, `Agent-3154/active-adaptation`, `EGalahad/sim2real`, `EGalahad/any4hdmi`), `PartyMimic` (`Roboparty/PartyMimic`, MIT code + checkpoints), `UFO` (`Roboparty/UFO`, code + `UFO.pdf`, integrating `FB` and `TeCH`), `PredActor` (`Roboparty/PredActor` identical fork of `MasterYip/PredActor`, `arXiv:2609.24840`), `I-BFM` (`Roboparty/I-BFM-Code`, code + `arXiv:2610.06129`), `P-BFM` (`Roboparty/P-BFM`, code + `arXiv:2610.15833`), `INTACT` (`Roboparty/INTACT-JEPA` diverged fork of `zju3dv/INTACT-JEPA`, `arXiv:2607.26056`), `SADL` (`Roboparty/SADL` fork `behind=1` of `zju3dv/SADL`, `arXiv:2611.21596`), plus `Motion Control Know-How` (report/docs only on `roboparty.com`) and `TeCH` (code inside `UFO`, standalone article/PDF at `/articles/tech`).
     - **Additional `Roboparty/*` shipped repos outside `Party_OS` (`75` repos)**: Research/Sim2Real (`Scene2Sim`, `RoboRAS` [`arXiv:2612.12589`], `GMR`, `legged_lab`, `robolab`), Agent tooling (`LabWeft`, `roboparty_mcp`, `roboparty_skills`), Robot/hardware stacks (`RP1`, `roboto_origin` [listed as `Sim2Real (ROBOTO_ORIGIN)` on `roboparty.com`], `ROMOMO` [docs/specs only], `rp_dexhand` + SDKs, `Robo_OS`, `roboparty_train`, `roboparty_deploy`), and `14` infra/sensor driver forks.
     - **External non-`Roboparty/*` references**: `VIStream` (`CN-MingZheLiu/vistream`, source-only `core/` release, linked in `RP1/README.md`), `From Hitter to Player` (`arXiv:2610.14067`, paper-only, linked in `RP1/README.md`), `RP_VLA` / `SNAP-RL` (`roboparty.com/articles/icra-2026-vla`, article-only), `GVHMR` (`zju3dv/GVHMR`, code shipped, listed in dataset table), plus upstream dependencies (`LeCAR-Lab/BFM-Zero`, `DavidSunok/CLEAR-LeWM`, `mujocolab/mjlab`).
   - **Bucket B (Third-Party Datasets)**: `Party_OS` lists **47** external entries (`14` Motion Control + `19` Manipulation + `14` Agent), matching `47` of Ark Nexus's **48** entries (`HiPHI` is in Ark Nexus only; `hhtools/docs/datasets.md` lists `12`; both `Party_OS` and Ark Nexus list the tool `GVHMR` inside the Motion Control dataset table).
   - **Bucket C (Roadmap-Only / Unshipped)**: `Ego Humanoid`, legacy `generate` label, `Perceptive Loco`, `Perceptive Parkour · HSI`, `HOI (High-dynamic: ball sports)`, `VLA / WAM`, `Real2Sim2Real` roadmap node, `Onboard Inference Infra`, `Agentic Humanoid` (`Multi-task Decomposition`, `EQA & Task Planner`, `Agent VLN`, `Time sync · physical latency`, `Loco / VLA Are Our Skills`), and `Agent RSI System`.
2. **Major Cross-Source Discrepancies**:
   - `roboparty.com/documents/party-os` omits `PartyMimic`, `SADL`, and `RoboHome` (still showing `generate`), while listing `TeCH` and `Sim2Real (ROBOTO_ORIGIN)` separately and silently returning `Introduction` (`200`) on unknown `?doc=` slugs.
   - `Scene2Sim`, `RoboRAS`, `LabWeft`, `roboparty_mcp`, `roboparty_skills`, `VIStream`, and `From Hitter to Player` are public in `Roboparty` org / `RP1` but unlisted in `Party_OS` and `lab.roboparty.com`.
   - Six module names referenced in Ark Nexus (`PartyDojo`, `MotionBricks`, `GPC`, `SMP`, `MimicAll`, `Kimodo` [`nv-tlabs/kimodo`]) do **not** appear in any of the three official RoboParty Party OS sources.
