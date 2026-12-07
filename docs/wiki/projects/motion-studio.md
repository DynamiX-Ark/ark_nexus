---
title: "Project: Motion Studio"
type: project
status: active
confidence: high
evidence_tier: code-inspected
created: 2026-12-07
updated: 2026-12-07
last_verified: 2026-12-07
supersedes: []
superseded_by: null
repo_refs:
  motion_studio: "83fbe0f"
sources:
  - "../sources/org-baseline-2026-12-07.md"
related_adrs: []
relations:
  uses:
    - "../concepts/motion-retargeting-methods.md"
    - "../embodiments/unitree-g1-and-rp1.md"
    - "../embodiments/lumo-29dof.md"
  validates:
    - "../handoffs/motion-studio-to-mimic-portal.md"
---

# Project: Motion Studio

## Role in DynamiX Loop

**Motion Studio** (`../motion_studio`) is **Stage 1** of the DynamiX Loop pipeline: motion preparation, human-to-humanoid retargeting, contact/interaction preservation, visualization, and dataset export into [MimicPortal](mimic-portal.md).

## Owned Components & Entrypoints

- **Adapter-first architecture**: External upstream codebases live as pinned checkouts under `externals/`, while Motion Studio owns typed interfaces, configuration translation, and concrete adapters in `motion_studio/`, thin CLI scripts in `scripts/`, and tests in `tests/`.
- **Local Studio application**: `python3 -B scripts/studio.py` launches persistent robot/pose and motion preparation with native UMR stages and synchronized inspection.
- **UMR G1 baseline reproduction**: `python3 scripts/reproduce_umr_g1.py --output outputs/umr-g1-baseline/<fresh-run-id>` (requires UMR environment, local SMPL-X model, and GPU).
- **Offline documentation**: Static prebundled HTML documentation (`docs.html`, built via `scripts/build_docs.py` and verified via `scripts/verify_docs.py`).
- **Literature & Zotero library**: `references/README.md` + `references/retargeting.bib` + `references/zotero-items.json` tracking 8 retargeting papers and 4 deep UMR study notes.

## Dependencies & Pinned Revisions

From `../motion_studio/externals/manifest.json` (`schema_version: 1`, verified at `83fbe0f`):

| External | Checkout Path | Pinned Revision | Role |
| --- | --- | --- | --- |
| `UMR` | `externals/UMR` | `d1cdaedaf67a827198da71c5fa831f48b2e51f91` | Learned point-cloud surface correspondence and retargeting |
| `hhtools` | `externals/human-humanoid-tools` | `c998001143434a42ab67c2e4b16e169ba5da5e63` | Import, calibration, retargeting (`mimic`/`intermimic`/`meshmimic`/`R2R`), export (contains local Astro edits) |
| `ProtoMotions` | `externals/ProtoMotions` | `f69fdcaabff31846b4d2247207417b57dc788828` | PyRoki retargeting workflows & motion processing (`skip_lfs: true`) |
| `pyroki` | `externals/pyroki` | `388e43e1fc0d0ee382968d3dd2970fd62a0450c` | Kinematic trajectory/pose optimization library used by ProtoMotions |
| `hiphi2smplx` | `externals/hiphi2smplx` | `65e51315ebbc82b2f0ff8e35a94565beb1b345e1` | Active HiPHI/Wendy BVH to SMPL-X conversion |

## Open Questions & Verification Gate

- Each external project currently keeps its own independent runtime and dependencies; shared abstractions are introduced only when demonstrated in real experiments.
- Kinematic retargeting plausibility in Motion Studio does not establish dynamic feasibility in simulation—see [Motion Retargeting Methods](../concepts/motion-retargeting-methods.md) and [Motion Studio -> Mimic Portal](../handoffs/motion-studio-to-mimic-portal.md).
