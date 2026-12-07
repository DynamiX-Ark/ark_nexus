---
title: "Project: Simulation and Deployment (RL Deploy)"
type: project
status: active
confidence: medium
evidence_tier: code-inspected
created: 2026-12-07
updated: 2026-12-07
last_verified: 2026-12-07
supersedes: []
superseded_by: null
repo_refs:
  dynamix_loop_nexus: "a607131"
sources:
  - "../sources/org-baseline-2026-12-07.md"
related_adrs: []
relations:
  depends_on:
    - "../projects/mimic-portal.md"
    - "../projects/menagerie-lite.md"
  validates:
    - "../handoffs/mimic-portal-to-rl-deploy.md"
---

# Project: Simulation and Deployment (RL Deploy)

## Role in DynamiX Loop

**Simulation and Deployment** is DynamiX Loop's **immediate priority** workstream ([roadmap/README.md](../../../roadmap/README.md#roadmap)), anchored by **RL Deploy** (`../dobot-ws/rl_deploy`, overrideable via `DXL_RL_DEPLOY`) as **Stage 3** of the motion-control pipeline. It owns ONNX policy loading, simulation validation, runtime diagnostics, and the `sim-to-sim -> separately approved hardware validation -> real-to-sim` loop.

> [!NOTE] Workspace Availability
> `../dobot-ws/rl_deploy` was not attached/present in this workspace at the `2026-12-07` baseline capture. Claims here reflect DLN governance docs ([docs/pipeline.md](../../pipeline.md), [GLOSSARY.md](../../../GLOSSARY.md), [docs/runs/TEMPLATE.md](../../runs/TEMPLATE.md)) and upstream [MimicPortal](mimic-portal.md) export code; inspect `rl_deploy` directly via `sync-repo` once attached.

## Validation Gates & Separation of Checks

Per [docs/pipeline.md](../../pipeline.md) and [docs/runs/README.md](../../runs/README.md), validation is strictly staged and tracked in versioned run records (`docs/runs/YYYY-MM-DD-<slug>.md`):

1. **Deployment-only parity check (sim-to-sim)**:
   - Select one known-good Lumo ONNX policy bundle + SHA-256 and one repeatable simulation test case.
   - Run both the current and refactored deployment paths on identical inputs.
   - Define comparison tolerances *before* evaluating input preprocessing, policy outputs, joint commands, and simulation trajectories.
2. **End-to-end simulation check**:
   - Run a motion exported from [Motion Studio](motion-studio.md) through [MimicPortal](mimic-portal.md) training/export into `RL Deploy` simulation.
   - Tracked separately from deployment-only parity.
3. **Hardware validation boundary**:
   - Passing sim-to-sim or end-to-end simulation checks is **never** evidence of a hardware run. Physical robot execution requires separate explicit authorization.

## Open Questions & Verification Gate

- Record the exact deployment stack tolerances (`max joint command delta`, observation error, physics/control rate alignment) before signing off on the deployment refactor.
- Verify joint order, `DEFAULT_JOINT_POS` offset, BeyondMimic PD gains, and action scaling between [Mimic Portal -> RL Deploy](../handoffs/mimic-portal-to-rl-deploy.md) and `rl_deploy` runtime configs.
