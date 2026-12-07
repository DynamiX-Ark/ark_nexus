---
title: "Concept: Humanoid Motion Retargeting Methods (UMR, PyRoki & hhtools)"
type: concept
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
  applies_to:
    - "../embodiments/lumo-29dof.md"
    - "../embodiments/unitree-g1-and-rp1.md"
  uses:
    - "../projects/motion-studio.md"
---

# Concept: Humanoid Motion Retargeting Methods (UMR, PyRoki & hhtools)

Human-to-humanoid retargeting in [Motion Studio](../projects/motion-studio.md) bridges human motion capture / video reconstruction (`SMPL-X`, `SOMA`, `BVH`, `HiPHI`) to robot joint trajectories consumed by [MimicPortal](../projects/mimic-portal.md).

## Core Formulation & Active Solvers

1. **UMR (Unified Motion Retargeting — `externals/UMR`, `d1cdaed`)**:
   - Learned point-cloud surface correspondence (`cao_unified_2026`, arXiv `2609.02134v2`).
   - Motion Studio's `references/` track four deep technical studies on UMR:
     - `umr-paper-study-v1.md`: Reproducibility and metric definitions for Astro/Lumo vs G1 comparisons.
     - `umr-smplx-soma-weights.md`: SMPL-X / SOMA rig labels, correspondence weights, and static source-model comparison.
     - `umr-fixed-head-and-dex3-hands.md`: Fixed-head ownership vs surface objectives, static Jacobian evidence, and articulated Dex3-1 hand correspondence.
     - `umr-wrist-hand-static-correction.md`: Wrist/palm kinematic chain normalization and static calibration caveats.
2. **ProtoMotions + PyRoki (`externals/ProtoMotions`, `f69fdca`; `externals/pyroki`, `388e43e`)**:
   - Kinematic trajectory optimization solver paired with `unitree_g1_29dof_box_feet.xml`.
3. **hhtools (`externals/human-humanoid-tools`, `c998001`)**:
   - Supports four explicit retargeting modes referenced across DLN's dataset catalog:
     - `mimic`: Flat-ground whole-body motion tracking.
     - `intermimic`: Human–object interaction sequences.
     - `meshmimic`: Terrain-aligned locomotion and parkour (`holosoma`, `PARC MS`, `Parkour Mocap`).
     - `R2R`: Robot-to-robot trajectory transfer (e.g., `MotionDecode` Unitree G1 at `120 Hz`).
4. **hiphi2smplx (`externals/hiphi2smplx`, `65e5131`)**:
   - Active conversion pipeline from HiPHI / Wendy optical BVH captures into SMPL-X.

## Literature Map (`motion_studio/references/retargeting.bib`)

| Method / Paper | Year | BibTeX Key | Focus |
| --- | --- | --- | --- |
| Unified Motion Retargeting (UMR) | 2026 | `cao_unified_2026` | Learned point-cloud correspondence across embodiments |
| PriMoRetarget | 2026 | `ioannidis_primoretarget_2026` | Prioritized humanoid motion transfer |
| DMP | 2026 | `lee_dmp_2026` | Directable motion retargeting via motion paraphrasing |
| ReActor | 2026 | `muller_reactor_2026` | RL for physics-aware motion retargeting |
| SPARK | 2026 | `wang_spark_2026` | Skeleton-parameter aligned kinodynamic trajectory optimization |
| DynaRetarget | 2026 | `dhedin_dynaretarget_2026` | Dynamically feasible sampling-based trajectory optimization |
| Retargeting Matters (GMR) | 2025 | `araujo_retargeting_2025` | General motion retargeting for humanoid tracking |
| Skeleton-Aware Networks | 2020 | `aberman_skeleton-aware_2020` | Deep skeleton-aware motion retargeting |

## Assumptions, Limitations & Open Questions

- **Kinematic plausibility != dynamic feasibility**: Purely geometric/kinematic solvers (`UMR`, `PyRoki`, `hhtools`) do not guarantee contact stability or torque/velocity feasibility under MuJoCo physics until rolled out in [MimicPortal](../projects/mimic-portal.md).
- **Fixed-head & Dex3-1 correspondence**: Because Lumo's head is rigid on `torso_link` and `lumo_with_hands.xml` adds 14 Dex3-1 hand DoFs, body-surface vs wrist/hand objectives require explicit calibration before standardizing Stage 1 -> Stage 2 exports ([Motion Studio -> Mimic Portal](../handoffs/motion-studio-to-mimic-portal.md)).
