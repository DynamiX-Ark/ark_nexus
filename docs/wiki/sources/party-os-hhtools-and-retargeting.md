---
title: "Source: Party OS hhtools, GMR & GVHMR Documentation and Paper Survey"
type: source
status: active
confidence: high
evidence_tier: literature-claim
created: 2026-12-10
updated: 2026-12-10
last_verified: 2026-12-10
verified_at: 2026-12-10
sources_read:
  - "https://github.com/Roboparty/human-humanoid-tools (README.md, docs/datasets.md, docs/cli.md, docs/agent.md, docs/gvhmr.md, framework.md, NOTICE)"
  - "https://roboparty.github.io/human-humanoid-tools/"
  - "https://roboparty.com/documents/party-os?doc=hhtools&lang=en"
  - "https://lab.roboparty.com/en/projects/hhtools"
  - "https://github.com/Roboparty/GMR (README.md)"
  - "https://github.com/zju3dv/GVHMR (README.md, LICENSE)"
  - "https://arxiv.org/abs/2409.06662"
  - "https://arxiv.org/html/2409.06662v1"
  - "https://zju3dv.github.io/gvhmr"
sources_inaccessible:
  - "https://lab.roboparty.com/en/projects/gmr (404)"
  - "https://lab.roboparty.com/en/projects/gvhmr (404)"
  - "https://roboparty.com/documents/party-os?doc=gmr&lang=en (200 silent fallback to Introduction)"
  - "https://roboparty.github.io/human-humanoid-tools/ highlight videos (Video coming soon placeholders)"
maturity: "upstream-fork"
supersedes: []
superseded_by: null
repo_refs: {}
sources:
  - "../raw/articles/2026-12-10-party-os-hhtools-and-retargeting.md"
related_adrs: []
relations:
  applies_to: []
  depends_on: []
  uses: []
  validates: []
  contradicts: []
---

# Source: Party OS hhtools, GMR & GVHMR Documentation and Paper Survey

Strictly factual source card compiled from the documentation, READMEs, project portals, and arXiv paper captured in [2026-12-10-party-os-hhtools-and-retargeting.md](../raw/articles/2026-12-10-party-os-hhtools-and-retargeting.md). No implementation source code was inspected (`evidence_tier: literature-claim`).

## Provenance

- **Raw Clipping**: [2026-12-10-party-os-hhtools-and-retargeting.md](../raw/articles/2026-12-10-party-os-hhtools-and-retargeting.md)
- **Repositories & Paper Covered**:
  - `Roboparty/human-humanoid-tools` (`fork=false`, `306`★, `Apache-2.0`, pushed `2026-12-10`)
  - `Roboparty/GMR` (`fork=false` in GitHub metadata, `32`★, `MIT`; modified copy of `YanjieZe/GMR` + `HUST-3W/GMR_autoik`)
  - `zju3dv/GVHMR` (`2,378`★, ZJU CAD&CG non-commercial research license; SIGGRAPH Asia 2024, `arXiv:2409.06662`)

## Key Takeaways Extracted

1. **`hhtools` Scope & Solver Evolution**: Provides WebUI, Desktop GUI (`0.1.6(beta)`), CLI, and Agent (`hhtools agent` / `hhtools-mcp`) interfaces for H2R, R2R, V2M (via isolated `GVHMR`), and dataset analysis (`S_phy` physical quality scoring and subset recommendation). Recent docs (`README.md`, `cli.md`, `agent.md`, `NOTICE`) introduce **FRAX** (`StanfordASL/frax` + `Beat-in-our-hearts/EMR`) as the default solver alongside **Newton IK** and **MPC/SQP Interaction-Mesh**, whereas `framework.md` and `roboparty.com?doc=hhtools` document only Newton IK and Interaction-Mesh.
2. **Coordinate & Dataset Boundaries**: `hhtools` uses `Z-up`, `+X` forward, `xyzw` quaternions internally and in CSV exports, while accepting `wxyz` `base_quat_w` in IsaacLab NPZ R2R inputs (default `50 Hz`, requiring `--source-fps 120` for `MotionDecode`). Its `docs/datasets.md` lists `12` adapters (vs `14` in `Party_OS` and `15` in Ark Nexus).
3. **`Roboparty/GMR` & `zju3dv/GVHMR` Grounding**: `GMR` uses `mink` + `mujoco` (`wxyz`) at `60–70 FPS` (Threadripper 7960X) / `35–45 FPS` (i9-13900K) for G1 (29/43 DoF) and RPO (23 DoF). `GVHMR` uses Gravity-View coordinates and a RoPE Relative Transformer (`0.28 s` core network + `46.0 s` preprocessing for 1430 frames on RTX 4090) to achieve `78.8 / 126.3 mm` (`WA/W-MPJPE_100`) on RICH and `111.0 / 276.5 mm` on EMDB-2.

## Wiki Pages Updated

- [Party OS: hhtools, GMR & GVHMR](../projects/hhtools-and-retargeting.md)
