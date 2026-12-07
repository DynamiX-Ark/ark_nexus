---
title: "Datasets: Humanoid Motion, Manipulation & Agent Corpora"
type: dataset
status: active
confidence: high
evidence_tier: code-inspected
created: 2026-12-07
updated: 2026-12-07
last_verified: 2026-12-07
supersedes: []
superseded_by: null
repo_refs:
  mimic_portal: "5dfda1d"
  dynamix_loop_nexus: "a607131"
sources:
  - "../sources/org-baseline-2026-12-07.md"
related_adrs: []
relations:
  applies_to:
    - "../embodiments/lumo-29dof.md"
    - "../embodiments/unitree-g1-and-rp1.md"
  uses:
    - "../concepts/motion-retargeting-methods.md"
---

# Datasets: Humanoid Motion, Manipulation & Agent Corpora

DynamiX Loop maintains both a **curated Lumo training/evaluation funnel** inside [MimicPortal](../projects/mimic-portal.md) and a broader **48-dataset organization catalog** in [roadmap/README.md](../../../roadmap/README.md#datasets).

## MimicPortal Lumo 29-DoF Motion Corpus

All trajectories are unified onto the 29-DoF [Dobot Lumo](../embodiments/lumo-29dof.md) skeleton at **50 Hz** root poses and joint angles:

- **Raw corpus**: `154,277` clips (`1,468.26 h`) across 5 sources.
- **Cleaning pipeline -> `117,994` clips (`969.18 h`)**:
  1. Trim anomalous start prefixes.
  2. Remove `2,575` scene-dependent clips.
  3. Drop `33,708` clips containing `~30°` joint jumps (without extra smoothing or re-retargeting).
- **Stratified training subset**: `11,193` complete trajectories (`92.12 h`), stratified (~10%) by source, motion category, and 4 duration buckets from the `111,933` training clips (`919.73 h`).
- **Held-out test set**: `110` clips (`0.88 h`) spanning flat-ground locomotion, jumping, and ground-to-stand.

| Source | Raw Clips | Retained | Train Subset | Held-Out Test |
| --- | ---: | ---: | ---: | ---: |
| `BONES-SEED` (SOMA) | `49,547` | `41,223` | `3,916` | `75` |
| `MotionDecode` (120 Hz G1 R2R) | `69,407` | `67,452` | `6,396` | `15` |
| `HIPHI55` | `35,018` | `9,299` | `880` | `14` |
| `HIPHI51` | `228` | `5` | `0` | `1` |
| `LAFAN1` | `77` | `15` | `1` | `5` |

## Broader Organization Dataset Catalog (48 Entries)

- **Motion Control (15)**: `AMASS` (SMPL-X), `LAFAN1` (BVH), `BONES-SEED` (SOMA), `100STYLE` (60 Hz BVH), `HiPHI`, `MotionDecode` (120 Hz G1 R2R), `Motion-X`, `PHUMA`, `GVHMR`, `OMOMO` (`intermimic`), `OmniContact` (90 Hz `intermimic`), `holosoma` (`meshmimic`), `PARC MS` (`meshmimic`), `Parkour Mocap` (120 Hz `meshmimic`), `any4hdmi`.
- **Manipulation (19)**: Cross-embodiment (`Open X-Embodiment`, `DROID`, `BridgeData V2`, `AgiBot World`, `RoboMIND`, `Galaxea Open-World`), Humanoid (`Humanoid Everyday`, `GR00T X-Embodiment Sim`, `Unitree open datasets` in LeRobot format), Egocentric human/hand-object (`Ego4D`, `EgoDex`, `HOT3D`, `ARCTIC`, `OakInk2`, `DexYCB`, `GigaHands`), and Sim benchmarks (`LIBERO`, `RoboCasa`, `BEHAVIOR-1K`).
- **Agent & Task Intelligence (14)**: Planning (`ALFRED`, `EgoPlan-Bench`, `RoboVQA`, `ShareRobot/RoboBrain`, `EmbodiedBench`), EQA (`EQA`, `OpenEQA`), VLN (`R2R`, `RxR`, `VLN-CE`, `HM3D`), and 3D scene QA (`ScanNet`, `ScanQA`, `SQA3D`).

## Provenance & Git Rules

- **Never commit datasets or binary motion archives** (`.npz`, `.npy`, `.bvh`, `.fbx`, `.h5`, `.pkl`) into DLN (`dynamix_loop_nexus/.gitignore`).
- Always verify upstream licenses and record dataset version, retargeting configuration, and train/test splits alongside run records ([docs/runs/](../../runs/README.md)).
