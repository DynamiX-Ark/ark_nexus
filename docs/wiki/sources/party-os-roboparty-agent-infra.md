---
title: "Source: RoboParty Agent & RSI Infrastructure (LabWeft, roboparty_mcp, roboparty_skills)"
type: source
status: active
confidence: high
evidence_tier: literature-claim
created: 2026-12-10
updated: 2026-12-10
last_verified: 2026-12-10
verified_at: 2026-12-10
sources_read:
  - "https://github.com/Roboparty/LabWeft (README.md, docs/LIMITATIONS.md)"
  - "https://github.com/Roboparty/roboparty_mcp (README.md)"
  - "https://github.com/Roboparty/roboparty_skills (README.md, README_EN.md)"
  - "https://roboparty.com/documents/party-os?doc=introduction&lang=en"
sources_inaccessible: []
maturity: "upstream-fork"
supersedes: []
superseded_by: null
repo_refs: {}
sources:
  - "../raw/articles/2026-12-10-party-os-roboparty-agent-infra.md"
related_adrs: []
relations:
  applies_to: []
  depends_on: []
  uses: []
  validates: []
  contradicts: []
---

# Source: RoboParty Agent & RSI Infrastructure (LabWeft, roboparty_mcp, roboparty_skills)

Strictly factual source card compiled on `2026-12-10` from the READMEs and limitations documentation captured in [2026-12-10-party-os-roboparty-agent-infra.md](../raw/articles/2026-12-10-party-os-roboparty-agent-infra.md). No implementation source files (`.py`, `.ts`, `.mjs`) were inspected (`evidence_tier: literature-claim`).

## Provenance

- **Raw Receipt**: [2026-12-10-party-os-roboparty-agent-infra.md](../raw/articles/2026-12-10-party-os-roboparty-agent-infra.md)
- **Repositories**: `Roboparty/LabWeft` (`MIT`, `6` stars), `Roboparty/roboparty_mcp` (`GPL-3.0-only`, `0` stars, release `v0.1.9`), `Roboparty/roboparty_skills` (`GPL-3.0-only`, `8` stars).
- **Portal Visibility**: All three repositories are public under `Roboparty/*` but unlisted in `Roboparty/Party_OS` and `lab.roboparty.com`.

## Key Takeaways Extracted

1. **`LabWeft` (Alpha `0.1.0`, MIT)**: Local-first research workspace, `trace` stdlib SSH probe, and `verify-map` evidence auditor. Reports `40/45 (88.9%)` on `CORE-Bench Easy` (tying shell agents, vs `30/45` `repomix` and `27/45` `gitingest`), `~70%` fewer tool calls and `~1/8` runtime on large (`~600k`-file) projects, and `~11 min` audit on `613k` files (`11.5 GB`). Custom robotics logs require adapters; not on PyPI.
2. **`roboparty_mcp` (`v0.1.9`, GPL-3.0-only)**: Unified stdio MCP server exposing `docs_*` (Node TS), `control_*` (Python `rp_server` v2 client, default `readonly: true`, isolated `RP_SERVICE_TOKEN`), and `system1_*` (local `~1.7 GB` Laya ONNX downloaded via `--fetch-model`). Published via GitHub Release `.tgz`; npmjs publishing pending.
3. **`roboparty_skills` (GPL-3.0-only)**: `43` `SKILL.md` skills and plugin manifest covering `Roboto Origin` (`rpo-*`) and `RP1` (`rp1-*`) lifecycles, strictly decoupled from `roboparty_mcp` execution and `rp_server` tokens/leases.
4. **Shipped Tooling vs. Agent RSI Vision**: Party OS Directions 4 (`Agentic Humanoid`) and 5 (`Agentic RSI System`) describe an unshipped organizational/control vision; these three repositories provide early operational MCP/Skills and research-verification scaffolding rather than autonomous closed-loop RSI or VLA+Loco task planners.

## Wiki Pages Updated

- [RoboParty Agent & RSI Infrastructure](../projects/roboparty-agent-infra.md)
