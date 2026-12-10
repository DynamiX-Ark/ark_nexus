---
title: "Project: RoboParty Agent & RSI Infrastructure (LabWeft, roboparty_mcp, roboparty_skills)"
type: project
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
  - "../sources/party-os-roboparty-agent-infra.md"
  - "../sources/party-os-catalog-2026.md"
related_adrs: []
relations:
  applies_to:
    - "../embodiments/unitree-g1-and-rp1.md"
  depends_on:
    - "../projects/humanoid-research-tracks.md"
  uses: []
  validates: []
  contradicts: []
---

# Project: RoboParty Agent & RSI Infrastructure (LabWeft, roboparty_mcp, roboparty_skills)

> [!IMPORTANT] Code Release & Evidence Status
> **Maturity**: `upstream-fork` (shipped public GitHub code repositories with no local Ark Nexus checkout; `evidence_tier: literature-claim` compiled strictly from READMEs and `docs/LIMITATIONS.md` without inspecting `.py`, `.ts`, or `.mjs` source code).
> - **Shipped tooling**: `Roboparty/LabWeft` (alpha `0.1.0`, `MIT`), `Roboparty/roboparty_mcp` (`v0.1.9` GitHub Release `.tgz`, `GPL-3.0-only`), and `Roboparty/roboparty_skills` (`43` skills, `GPL-3.0-only`).
> - **Unlisted in Party OS portals**: None of the three repositories are linked in `Roboparty/Party_OS`, `roboparty.com/documents/party-os`, or `lab.roboparty.com`.
> - **Roadmap distinction**: These repos are concrete developer/operator tools; Party OS Direction 5 (`Agentic RSI System`) and full `Agentic Humanoid` autonomy remain **roadmap-only visions**.

---

## Role in DynamiX Ark & Party OS Mapping

| Dimension | Classification & Provenance |
| --- | --- |
| **Ownership & License** | All three are **first-party RoboParty** repositories (`fork=False`): `LabWeft` (`MIT`), `roboparty_mcp` (`GPL-3.0-only`), `roboparty_skills` (`GPL-3.0-only`). |
| **Party OS Division & Roadmap Track** | **System 2 (`Agentic Humanoid`)** (`Loco / VLA is Our Skills` scaffolding via `roboparty_mcp` + `roboparty_skills`) and **Party Infra / Direction 5 (`Agentic RSI System`)** (`Plan -> Execute -> Verify` research-evidence auditing via `LabWeft`). |
| **DynamiX Ark Relationship** | Operational parallel to Ark Nexus's `.agents/skills/` and `wiki_lint.py` governance layer. `roboparty_mcp` + `roboparty_skills` target RoboParty's `ROBOTO_ORIGIN` and `RP1` (`rp_server` v2) hardware stacks rather than Dobot Lumo or [RL Deploy](../projects/simulation-and-deployment.md). |

---

## Problem Formulation & Method Architecture

### 1. Shipped Tooling (`LabWeft`, `roboparty_mcp`, `roboparty_skills`)

- **`LabWeft` (Research-Evidence Workspace & Verifier)**:
  - Solves evidence loss in messy multi-month ML/robotics experiment folders where logs, summary tables, and scripts diverge.
  - Combines a stdlib-only remote SSH probe (`trace`, Python `3.8+`) with a coding-agent Skill (`--agent codex|claude|generic`) and a stdio MCP server (`labweft.py mcp`).
  - Agents draft a semantic map linking claims, experimental conditions (`Cells`), and runs to `path:line` locators; `verify-map` checks every cited number against its source line (and recomputes seed-replicate `mean +- SD`), while `audit` flags copied replicates, truncated runs, and seed/checkpoint mismatches.
  - Optional `Shinka` backend (`labweft.py research`) provides explicitly invoked local search-batch scheduling without GPU cluster allocation or autonomous repo mutation.
- **`roboparty_mcp` (Unified Robot & Docs MCP Server)**:
  - Consolidates three legacy servers (`docs`, `control`, `system1`) behind one stdio entrypoint with profile filtering (`--profile docs,control,system1`):
    - `docs_*` (`src/docs/`, Node TS): Searches `roboparty.com` and `RP1` GitHub docs.
    - `control_*` (`src/control/`, Python `3.10+`): Talks to `rp_server` protocol v2 (`control_get_imu`, `control_get_battery`, `control_policy_start`, `control_stop`). Defaults to `readonly: true` and isolates `RP_SERVICE_TOKEN`, `RP_TLS_CERT`, and `MCP_CONFIG` exclusively inside the control child process.
    - `system1_*` (`src/system1/`, Node TS + `onnxruntime-node`): Runs local **Laya** (`~1.7 GB` ONNX) decision analysis (`system1_laya_analyze`). Output is explicitly advisory, never device authorization.
- **`roboparty_skills` (43 Operational `SKILL.md` Playbooks)**:
  - Decouples **"how"** (`SKILL.md` procedures, preconditions, E-stop checks, troubleshooting) from **"execution"** (`roboparty_mcp` -> `rp_server`).
  - Covers full lifecycles for `Roboto Origin` (`rpo-introduction` -> `rpo-safety-guide` -> `rpo-wiring`/`rpo-zero-calibration` -> `rpo-burn-flash` -> `rpo-deploy-sdk`/`rpo-navigation`) and `RP1` (`rp1-overview` -> `rp1-main-controller` -> `rp1-canfd-bus` -> `rp1-rl-training`/`rp1-mimic-dance`/`rp1-bfm`/`rp1-deploy`).

### 2. Shipped Tooling vs. Agentic RSI Vision

> [!WARNING] Roadmap-Only Boundary: Shipped Tools != Autonomous Agentic RSI
> Party OS Direction 4 (`Agentic Humanoid`: `Multi-task decomposition`, `EQA & Task Planner`, `Agent VLN`, `Time sync · physical latency`) and Direction 5 (`Agentic RSI System`: `Values, Authorization, Oversight` across `Agent Tech · Engineering · Ops · Company`) describe an unshipped vision on `roboparty.com/documents/party-os`. By contrast, the three shipped repos are human-in-the-loop developer/operator tools (`LabWeft` is read-only and does not infer scientific intent; `roboparty_mcp` defaults to read-only and enforces `rp_server` lease checks; `roboparty_skills` forbids autonomous motor enabling or zeroing without explicit approval).

---

## Humanoid Physical Grounding

- **Target Embodiments**: `roboparty_mcp` and `roboparty_skills` explicitly target **Roboto Origin (RPO)** (`23` DoF) and **RP1** (`24`/`28`/`30`/`42` DoF, including `rp1-dexhand`), interfaced through `rp_server` protocol v2 rather than direct simulator/joint control.
- **Control & Safety Contract**: `roboparty_mcp` exposes telemetry (`control_get_imu`, `control_get_battery`), policy start/stop (`control_policy_start`, `control_stop`), and advisory System-1 Laya ONNX inference (`system1_laya_analyze`). No control frequency (Hz) or joint-level observation tensor is defined inside MCP/Skills; real-time `200 Hz` (RPO) / `500 Hz` (RP1) loops stay inside `roboparty_deploy` / `rp_server`.
- **LabWeft Robotics Coverage Caveat**: `LabWeft/docs/LIMITATIONS.md` notes built-in automatic parsing covers only documented JSON/TOML/CSV layouts; custom robotics logs, Hydra resolved configs, TensorBoard, W&B, and per-episode formats require adapters or agent normalization.

---

## Benchmark Numbers & Released vs. Unshipped Artifacts

### Literature / README Reported Benchmarks (`LabWeft`)

| Benchmark / Check | Reported Result (README / `LIMITATIONS.md`) | Notes & Caveats |
| --- | --- | --- |
| **CORE-Bench Easy** (`45` tasks, official scoring) | `LabWeft`: **`40/45 (88.9%)`** vs. Shell agent `40/45 (88.9%)`, `repomix` `30/45 (66.7%)`, `gitingest` `27/45 (60.0%)` | Cited `CORE-Agent` GPT-4o paper (`arXiv:2409.11363`): `60%`. Shell agent finds ~1-2 more planted defects; `LabWeft` saves calls/time when packs exceed `200k` tokens (`17/45` capsules). |
| **Large-Project Held-Out QA** (up to `~600k` files) | Equal or better score, **`~70%` fewer tool calls**, **`~1/8` runtime** vs. shell baseline | `repomix` and `gitingest` exceed model context on these projects. |
| **Claim Citation & Scale Checks** | `357`, `976`, `1,021` cited numbers verified on 3 private projects; `27/27` on `examples/policy-study`; `613k`-file / `11.5 GB` audit in `~11 min` | `verify-map` verifies printed precision / seed `mean +- SD` only; does not prove RNG independence or causal validity. |

### Released vs. Unshipped Artifacts

- **Released**: `LabWeft` alpha `0.1.0` source + synthetic tree/policy demos; `roboparty_mcp` `v0.1.9` GitHub Release `.tgz` + TypeScript/Python source; `roboparty_skills` `43` `SKILL.md` files + Claude plugin manifest.
- **Unshipped / External**: `LabWeft` PyPI package (not published); `roboparty_mcp` `npmjs` release (pending) and `~1.7 GB` Laya ONNX weights (downloaded separately via `--fetch-model`, not bundled); `Agentic RSI System` and `EQA / Agent VLN / Task Planner` (roadmap-only).
