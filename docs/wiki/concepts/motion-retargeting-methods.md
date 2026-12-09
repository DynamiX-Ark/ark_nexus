---
title: "Pillar 3: Humanoid Motion Retargeting & Corpus Curation"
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
  mimic_portal: "5dfda1d"
sources:
  - "../sources/org-baseline-2026-12-07.md"
  - "../sources/roboparty-motion-control-know-how-2026.md"
related_adrs: []
relations:
  applies_to:
    - "../embodiments/lumo-29dof.md"
    - "../embodiments/unitree-g1-and-rp1.md"
  depends_on:
    - "../concepts/embodiment-dynamics-and-actuator-modeling.md"
    - "../concepts/humanoid-control-know-how.md"
  uses:
    - "../projects/motion-studio.md"
    - "../datasets/humanoid-motion-and-manipulation-corpora.md"
---

# Pillar 3: Humanoid Motion Retargeting & Corpus Curation

Human-to-humanoid retargeting in [Motion Studio](../projects/motion-studio.md) bridges human motion capture / video reconstruction (`SMPL`, `SMPL-H`, `SMPL-X`, `SOMA`, `BVH`, `HiPHI`) to robot joint trajectories consumed by [MimicPortal](../projects/mimic-portal.md). As both external experience and Ark Nexus ablations confirm, **trajectory smoothness (`pos + vel + acc`) and dataset hygiene directly determine downstream tracking precision and reward sensitivity**.

---

## 1. Canonical Human-to-Robot Retargeting Pipeline (`literature-claim`)

Parametric human body models standardize pose $\theta$ and body shape $\beta$: **`SMPL`** (`24×3` body pose + `~10`-dim $\beta$), **`SMPL-H`** (`52×3` adding 14 joints/hand), and **`SMPL-X`** (`55×3` adding `MANO` hands + `FLAME` face). A typical pipeline executes five steps:

1. **Extract Parameters**: Load root pose/translation, body pose $\theta$, and shape $\beta$ (`hiphi2smplx` converts HiPHI/Wendy BVH into SMPL-X in Motion Studio).
2. **Coordinate Unification**: Convert world vertical axis (`Y-up` in graphics/SMPL datasets -> `Z-up` in robotics/MuJoCo) and align the human pelvis origin (`wxyz` root orientation in Ark Nexus).
3. **Functional Correspondence Map**: Pair functional body segments (`pelvis`, `torso`, `hips/knees/ankles`, `shoulders/elbows/wrists`) rather than forcing 1:1 joint-count equality; regularize extra robot DoFs.
4. **Shape ($\beta$) Calibration Before Pose Solving**: Match limb proportions first—either by optimizing $\beta$ on canonical poses (`PHC`: T-pose keypoint alignment) or applying height/segment ratios (`GMR`: global + per-link scaling).
5. **Per-Frame / Multi-Frame Pose Fitting**: Solve joint angles $q_t$ and root states satisfying joint limits, orientation targets, and contact constraints (`z_foot` floor clamping).

---

## 2. Active Ark Nexus Solvers & Literature Tradeoff Matrix

| Method / Solver | Mechanism & Formulation | Ark Nexus Status (`code-inspected` vs `literature-claim`) | Strengths & Engineering Tradeoffs |
| --- | --- | --- | --- |
| **`UMR`** (`externals/UMR`, `d1cdaed`, `cao_unified_2026`) | Learned point-cloud surface correspondence (`S3`) + constrained surface matching | **Active in Motion Studio** (`code-inspected`, 4 technical studies) | Handles mismatched topologies via surface anchors; requires explicit **fixed-head objective vs torso-frame** decisions and **wrist/palm housing calibration** (see §3 below). |
| **`ProtoMotions + PyRoki`** (`f69fdca` / `388e43e`) | Kinematic trajectory optimization (`JAX`/Levenberg-Marquardt) over G1 keypoints/URDF | **Pinned in `manifest.json`** (`code-inspected`, source-documented only; no `motion_studio` adapter or local checkout) | Clean multi-cost trajectory interface; note `unitree_g1_29dof_box_feet.xml` in `menagerie_lite` is a ProtoMotions simulation asset. |
| **`hhtools`** (`c998001`) | Multi-mode retargeter: `mimic`, `intermimic`, `meshmimic`, `R2R` (e.g., 120 Hz G1 transfer) | **Active in Motion Studio** (`code-inspected`) | Covers flat tracking, object interaction, terrain/parkour, and robot-to-robot transfer. |
| **`PHC` / `OmniH2O`** (`human2humanoid`) | Unconstrained GPU Adam keypoint fitting | `literature-claim` (studied reference) | Fast batch GPU optimization across thousands of clips, but lacks hard kinematic/contact limits. |
| **`GMR`** (`YanjieZe/GMR`) | Strict `Mink` differential IK (`Pinocchio` derivative) | `literature-claim` (studied reference) | Enforces kinematic constraints at **real-time speed** (teleoperation-ready), weaker on multi-contact scenes. |
| **`OmniRetarget`** (`holosoma`) | Laplacian-energy mesh preservation + dense keypoint **CVXPY SQP** | `literature-claim` (studied reference) | Preserves scene/object interaction & multi-contact constraints cleanly, at slower offline solve speed. |
| **Multi-Frame TO / MPC** | Jointly optimizes $(q, \dot{q}, \ddot{q})$ over temporal windows | `literature-claim` (design guideline) | Eliminates velocity/acceleration spikes; empirical priority: **`Hardware > Retarget Continuity > RL Algorithm`**. |

### Literature Map (`motion_studio/references/retargeting.bib`, `code-inspected`)

| Method / Paper | Year | BibTeX Key | Focus |
| --- | --- | --- | --- |
| Unified Motion Retargeting (`UMR`) | 2026 | `cao_unified_2026` | Learned point-cloud correspondence across embodiments (`arXiv:2609.02134v2`) |
| `PriMoRetarget` | 2026 | `ioannidis_primoretarget_2026` | Prioritized humanoid motion transfer |
| `DMP` | 2026 | `lee_dmp_2026` | Directable motion retargeting via motion paraphrasing |
| `ReActor` | 2026 | `muller_reactor_2026` | RL for physics-aware motion retargeting |
| `SPARK` | 2026 | `wang_spark_2026` | Skeleton-parameter aligned kinodynamic trajectory optimization |
| `DynaRetarget` | 2026 | `dhedin_dynaretarget_2026` | Dynamically feasible sampling-based trajectory optimization |
| Retargeting Matters (`GMR`) | 2025 | `araujo_retargeting_2025` | General motion retargeting for humanoid tracking |
| Skeleton-Aware Networks | 2020 | `aberman_skeleton-aware_2020` | Deep skeleton-aware motion retargeting |

---

## 3. Ark Nexus Deep Study Findings on Lumo (`code-inspected` in `motion_studio/references/`)

Four internal technical studies (`umr-paper-study-v1.md`, `umr-smplx-soma-weights.md`, `umr-fixed-head-and-dex3-hands.md`, `umr-wrist-hand-static-correction.md`) establish concrete embodiment pitfalls for [Dobot Lumo](../embodiments/lumo-29dof.md):

1. **Fixed Head $\neq$ Redundant Objective**: Both 29-DoF Lumo (`lumo.xml`, `nq=36/nv=35` fusing `head_link` directly into `torso_link`) and its 43-DoF Dex3-1 variant (`lumo_with_hands.xml` / `astro_p2_43dof_dex3_1`, `nq=50/nv=49` with `head_link` as a jointless child body rigidly welded to `torso_link` / `waist_roll_link`) have zero neck hinges. Head surface residuals remain non-redundant in UMR because different target positions/normals/weights still torque the upstream torso chain; dropping vs keeping head anchors is an explicit task-priority choice.
2. **Wrist Housing vs. Hand Slot Offset**: UMR pairs ordered human surface slots against unordered robot points without an anatomical wrist boundary. On Astro/Lumo, the palm frame sits **`159.5 mm`** distal to `wrist_roll` in neutral configuration, so naive region boundaries include wrist housing geometry inside hand-zone correspondence unless statically calibrated.
3. **`SMPL-X` vs `SOMA` Weight Semantics**: Switching human source rigs (`SMPL-X` vs `SOMA` in `BONES-SEED`) changes body-part correspondence labels and weighting behavior independently of robot MJCF geom additions (adding collision geoms shifts geom IDs, so verification must match by body/mesh identity).

---

## 4. Corpus Curation & Discontinuity Filtering (`code-inspected` in `mimic_portal`)

External observations emphasize that noisy datasets (`AMASS`, raw video lifts) cap policy quality regardless of tracker strength (`LAFAN1` vs `AMASS`). [MimicPortal](../projects/mimic-portal.md) quantifies this at scale in its [Humanoid Motion Corpora](../datasets/humanoid-motion-and-manipulation-corpora.md):
- Starting from **`154,277` raw clips (`1,468.26 h`)** across `BONES-SEED` (`49,547`), `MotionDecode` (`69,407` at `120 Hz` G1 R2R), `HIPHI55` (`35,018`), `HIPHI51` (`228`), and `LAFAN1` (`77`), automated curation retains **`117,994` clean clips (`969.18 h`)** by:
  1. Trimming anomalous start prefixes;
  2. Dropping `2,575` scene-dependent clips;
  3. **Rejecting `33,708` clips containing `~30°` joint jumps** *instead of artificially over-smoothing broken Mocap*.
- Stratifying ~10% by source, motion category, and 4 duration buckets produces the **`11,193`-clip (`92.12 h`)** training set and **`110`-clip (`0.88 h`)** held-out benchmark at **50 Hz** (`wxyz`, MJCF `joint_names` order).

## Assumptions, Limitations & Next Step

- **Kinematic plausibility $\neq$ dynamic feasibility**: Even clean, smooth retargeted clips require rollout validation through [Pillar 4](rl-locomotion-and-imitation.md) or [Pillar 5](world-models-bptt-and-bfm.md) (see [Motion Studio -> Mimic Portal](../handoffs/motion-studio-to-mimic-portal.md)).
