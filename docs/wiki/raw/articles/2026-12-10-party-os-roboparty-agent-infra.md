# Raw Audit: RoboParty Agent & RSI Infrastructure (`LabWeft`, `roboparty_mcp`, `roboparty_skills`)

Collected on `2026-12-10` from GitHub READMEs, `docs/LIMITATIONS.md`, `gh` repository metadata, and `roboparty.com/documents/party-os?doc=introduction&lang=en`. No implementation source files (`.py`, `.ts`, `.mjs`) were inspected.

## 1. Repository Metadata & Listing Status

| Repository | Fork Status | Default Branch | License | Stars | Party OS / Lab Portal Status |
| --- | --- | --- | --- | ---: | --- |
| `Roboparty/LabWeft` | First-party (`fork=False`) | `main` | `MIT` | 6 | Unlisted in `Roboparty/Party_OS` and `lab.roboparty.com` |
| `Roboparty/roboparty_mcp` | First-party (`fork=False`) | `main` | `GPL-3.0` (`GPL-3.0-only`) | 0 | Unlisted in `Roboparty/Party_OS` and `lab.roboparty.com` |
| `Roboparty/roboparty_skills` | First-party (`fork=False`) | `main` | `GPL-3.0` (`GPL-3.0-only`) | 8 | Unlisted in `Roboparty/Party_OS` and `lab.roboparty.com` |

## 2. Shipped Tooling Details

### `Roboparty/LabWeft` (Alpha `0.1.0`)

- **Purpose**: Local-first, read-only research workspace, evidence-linked semantic map, and coding-agent Skill (`--agent codex|claude|generic`) turning scattered runs/logs/reports into a verifiable research tree (`path:line` citation checking + mean +- SD recomputation over seed replicates).
- **Subsystems**:
  - `trace`: Stdlib-only remote SSH probe (`Python 3.8+`) for large NAS/server directories (`collect`, `outline`, `reconcile`, `fetch`, `propose`, `obligations`, `verify-map`, `publish-map`, `audit`, `worklist`, `mcp` stdio server).
  - Offline UI & Export: Read-only local preview server (`loopback`), `export` / `export-site` HTML (`--include-evidence` capped at `5 MiB` per project).
  - Optional `Shinka` backend (`labweft.py research`, `.[shinka]`): Explicitly invoked same-host local search batches (no SSH/GPU allocation or automatic whole-repo mutation).
- **Benchmarks & Numbers (`LabWeft/README.md` & `docs/LIMITATIONS.md`)**:
  - `CORE-Bench Easy` (`45` tasks, official scoring): `LabWeft` `40/45 (88.9%)` vs shell agent `40/45 (88.9%)` vs `repomix` `30/45 (66.7%)` vs `gitingest` `27/45 (60.0%)`; cited paper baseline `CORE-Agent (GPT-4o)` `60%` (`arXiv:2409.11363`). Caveat: patient shell agent still finds ~1-2 more planted defects; `LabWeft` mainly saves `~70%` tool calls and `~1/8` runtime on large (`~600k`-file) projects (`17/45` packed capsules exceed `200k` tokens).
  - Map verification: `357`, `976`, and `1,021` cited numbers verified on 3 private multi-month research projects; `27/27` on bundled synthetic study (`examples/policy-study`); whole-project audit on `613k` files (`11.5 GB`) ran in `~11 min`.
  - Release gaps: Alpha `0.1.0`, **not published to PyPI**; custom robotics logs, Hydra YAML, TensorBoard, W&B, ClearML, and per-episode formats require adapters or agent-assisted normalization; fresh-chat auto-skill discovery across all clients uncertified.

### `Roboparty/roboparty_mcp` (`v0.1.9`)

- **Purpose**: Unified stdio MCP server (`Node >=20`, TypeScript/Python) consolidating three previously separate servers (`roboparty-docs-mcp`, `roboparty-control-mcp`, `roboparty-system1-mcp`) for Claude Code, Cursor, and Codex.
- **Child Services & Profiles (`--profile docs,control,system1`)**:
  - `docs_*` (`src/docs/`, Node TS): Searches official `roboparty.com` docs and `RP1` GitHub documentation.
  - `control_*` (`src/control/`, Python `3.10+`, `pyyaml`, `protobuf`, `roboparty.v1`): Interfaces with `rp_server` protocol v2 (e.g., `control_get_imu`, `control_get_battery`, `control_policy_start`, `control_stop`). Defaults to `readonly: true`; writes require writable config + `rp_server` control lease. Enforces **credential isolation** (`RP_SERVICE_TOKEN`, `RP_TLS_CERT`, `MCP_CONFIG`, `RP_ALLOW_PLAINTEXT` passed only to control subprocess).
  - `system1_*` (`src/system1/`, Node TS + `onnxruntime-node`): Runs local **Laya** ONNX decision analysis (`system1_laya_analyze`). Output is advisory analysis only, not device authorization.
- **Distribution & Unbundled Assets**: Packaged as GitHub Release `.tgz` (`v0.1.9`; `npmjs` publishing **pending**). The `~1.7 GB` Laya ONNX model is **not bundled** and must be fetched separately via `roboparty-mcp --fetch-model` (`~/.cache/receptron-laya`).

### `Roboparty/roboparty_skills` (`43` Skills)

- **Purpose**: Portable `SKILL.md` operational playbooks and Claude Code plugin marketplace mirror (`.claude-plugin/marketplace.json`, `plugins/roboparty-skills/`) covering **Roboto Origin (RPO)** and **RP1** lifecycles (`rpo-*` and `rp1-*`, plus `article-writer`, `roboparty-docs`).
- **Role Split with MCP**: Skills encode procedures, safety preconditions (stable support, reachable E-stop, current-limited supply, bus health), and troubleshooting; they contain **no control code** and **no robot tokens**, delegating execution to `roboparty_mcp` -> `rp_server`. Write operations (`set_zero.py`, calibration, error clearing, homing) require explicit human authorization.

## 3. Party OS Roadmap Vision (`roboparty.com/documents/party-os?doc=introduction&lang=en`)

- **Direction 4 (`Agentic Humanoid`)**: Multi-task decomposition & polling (`RL + SFT`), `EQA & Task Planner`, `Agent VLN`, low-level `Time sync · physical latency`, and `Loco / VLA is Our Skills`.
- **Direction 5 (`Agentic RSI System`)**: `Plan -> Execute -> Verify` extended to `Values, Authorization, and Oversight` across `Agent technology, Agent engineering, Agent operations, and Agent companies`. This remains an organizational/roadmap vision rather than a shipped autonomous RSI system.
