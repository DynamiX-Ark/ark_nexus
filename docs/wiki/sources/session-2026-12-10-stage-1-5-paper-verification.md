---
title: "Session: Stage 1.5 Paper Verification, Reconciliation & Wiki Cleanup (2026-12-10)"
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
  - "docs/wiki/raw/sessions/2026-12-10-stage-1-5-paper-verification.md"
  - "docs/wiki/sources/paper-hitter-to-player.md"
  - "docs/wiki/sources/paper-gmr.md"
  - "docs/wiki/sources/paper-twist.md"
  - "docs/wiki/sources/paper-rp1-white-paper.md"
  - "docs/wiki/sources/paper-kimodo.md"
  - "docs/wiki/sources/paper-motionbricks.md"
  - "docs/wiki/sources/paper-egohumanoid.md"
  - "docs/wiki/datasets/humanoid-motion-and-manipulation-corpora.md"
  - "docs/wiki/embodiments/unitree-g1-and-rp1.md"
sources_inaccessible: []
supersedes: []
superseded_by: null
repo_refs: {}
sources:
  - "../raw/sessions/2026-12-10-stage-1-5-paper-verification.md"
related_adrs: []
relations:
  applies_to:
    - "../concepts/party-os-map.md"
    - "../projects/humanoid-research-tracks.md"
    - "../projects/vistream.md"
    - "../projects/hhtools-and-retargeting.md"
    - "../projects/roboparty-hardware-platforms.md"
    - "../datasets/humanoid-motion-and-manipulation-corpora.md"
    - "../embodiments/unitree-g1-and-rp1.md"
  depends_on: []
  uses: []
  validates: []
  contradicts: []
---

# Session: Stage 1.5 Paper Verification, Reconciliation & Wiki Cleanup (2026-12-10)

Strictly single-source episodic session card anchored to [2026-12-10-stage-1-5-paper-verification.md](../raw/sessions/2026-12-10-stage-1-5-paper-verification.md), crystallizing the Stage 1.5 multi-agent full-paper verification, dataset/embodiment grounding, stray-folder migration, and hub reconciliation across `docs/wiki/`.

## Provenance

- **Raw Session Digest**: [2026-12-10-stage-1-5-paper-verification.md](../raw/sessions/2026-12-10-stage-1-5-paper-verification.md)
- **Scope**: Reconciles all `12` Stage 1 read papers plus `7` newly deep-read paper/report digests (`From Hitter to Player`, `GMR`, `TWIST`, `RP1.3 White Paper`, `Kimodo`, `MotionBricks`, `EgoHumanoid V1/V2`) into `19` `raw/papers/` + `19` single-source `sources/paper-*.md` cards, adds `14` Agentic/EQA/VLN/3D Scene benchmarks and RP1/G1 specs, and migrates `overview/` + `systems/` into `concepts/`.

## Key Session Outcomes

1. **Full-Paper Reconciliation (`19` Receipts & `19` Source Cards)**: Reconciled `12` Stage 1 papers across `11` project pages (`I-BFM`, `P-BFM`, `PredActor`, `MimicLite`, `UFO`, `TeCH`, `INTACT`, `SADL`, `RoboRAS`, `RoboHome`, `GVHMR`, `VIStream`) and deep-read `6` sub-tracks across `4` project pages (`From Hitter to Player` `arXiv:2610.14067v1`, `GMR` `arXiv:2510.02252v1` + `TWIST` `arXiv:2505.02833v1`, 58-page `RP1.3 White Paper`, and `Kimodo` `arXiv:2603.15546v1` + `MotionBricks` `arXiv:2604.24833v1` + `EgoHumanoid V1/V2` `arXiv:2602.10106v2`/`2609.37181v1`).
2. **Paper-vs-Portal Discrepancies Surfaced**: Documented `From Hitter to Player` `3` vs `4` games and `RP1/README.md` `*ICRA*`/RP1 misattribution; `GMR`/`TWIST` sim-only LAFAN1 G1 scope and `~0.9 s` lag / `5–10 min` overheating omissions; `RP1 White Paper` 5-way spec drift (`24` vs `28/30/42` DoF readiness, `250` vs `500 Hz`, `4` vs `5` CAN-FD, `10 Ah` vs `6 Ah`, `Isaac Lab 3.0` vs `2.3.2`, `RP Hand` linkage vs worm gear); and confirmation that Party OS `Ego Humanoid` does not link to OpenDriveLab while `Kimodo` and `MotionBricks` are external NVIDIA releases absent from Party OS.
3. **Wiki Structure & Hub Hygiene**: Added the `14` external Agentic/EQA/VLN/3D Scene benchmarks to [Datasets](../datasets/humanoid-motion-and-manipulation-corpora.md), added RP1/RPO/`DH116S` & G1/RP1 controller conventions to [Unitree G1 & RP1](../embodiments/unitree-g1-and-rp1.md), migrated the `5` stray pages into `concepts/` ([Party OS Map](../concepts/party-os-map.md)), and updated [index.md](../index.md), [overview.md](../overview.md), and [log.md](../log.md).

## Related Wiki Pages

- [Centroid Overview](../overview.md)
- [Party OS Architectural Taxonomy & DynamiX Ark Roadmap Map](../concepts/party-os-map.md)
- [Project: Broader DynamiX Ark Humanoid Research Tracks](../projects/humanoid-research-tracks.md)
