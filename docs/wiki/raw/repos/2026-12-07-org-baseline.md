# Organization Baseline Snapshot (2026-12-07)

Immutable raw audit receipt captured during the initial bootstrap of the DLN Centroid Learning Node.

## Inspected Repository Revisions

| Repository | Relative Checkout | Branch | Short SHA | Working Tree Status | Source Files Inspected |
| --- | --- | --- | --- | --- | --- |
| `dynamix_loop_nexus` | `.` | `main` | `a607131` | local edits (Antigravity migration) | `README.md`, `AGENTS.md`, `GLOSSARY.md`, `docs/wiki.md`, `docs/pipeline.md`, `roadmap/README.md`, `site/index.html` |
| `menagerie_lite` | `../menagerie_lite` | `main` | `1ff2506` | clean | `AGENTS.md`, `README.md`, `catalog.py`, `unitree_g1/README.md`, `realsense_d435i/README.md` |
| `motion_studio` | `../motion_studio` | `main` | `83fbe0f` | clean | `AGENTS.md`, `README.md`, `externals/manifest.json`, `references/README.md` |
| `mimic_portal` | `../mimic_portal` | `main` | `5dfda1d` | local changes | `README.md`, `src/mimicportal/robot.py`, `src/mimicportal/motion.py`, `src/mimicportal/lumo/lumo_constants.py`, `tools/export_deploy_onnx.py` |
| `rl_deploy` | `../dobot-ws/rl_deploy` | — | — | checkout missing in workspace | `docs/agents/repos.md`, `docs/pipeline.md` |

## Organization Tracks Recorded in DLN Roadmap & Project Website

1. **Know-how — Knowledge base**: DynamiX Loop humanoid control knowledge base (now instantiated in `docs/wiki/`).
2. **Robot & Sensor Models — Menagerie Lite**: MuJoCo 3.11.0 curated catalog (`lumo`, `unitree_g1`, `realsense_d435i`).
3. **Motion Control Infra — Data generation**: NVIDIA Kimodo (text-to-motion) and MotionBricks (Newton keyframe simulation).
4. **Motion Control Infra — Retargeting**: Motion Studio (`UMR`, `ProtoMotions`, `PyRoki`, `hhtools`, `hiphi2smplx`).
5. **Motion Control Infra — Behavioral Foundation Policy**: MimicPortal (SuperMimic / PartyMimic `0897936` / DobotMimic / Stable DobotMimic).
6. **Motion Control Infra — Unsupervised learning & Composition**: `UFO` (in use: FB and TeCH), `GPC`, `SMP`, `PredActor` (action diffusion), `Ego Humanoid` (robot-free capture).
7. **Motion Control Infra — Deployment (Immediate Priority)**: Sim-to-sim, sim-to-real, and real-to-sim validation via `rl_deploy`.
8. **Interaction & Perception Infra**: `P-BFM` (in use: terrain-adaptive locomotion and parkour) and `I-BFM` (in use: object interaction, table tennis, box carrying).
9. **Representation, World Models & Task Intelligence**: `INTACT-JEPA`, `SADL`, and long-horizon Task Intelligence (planning, memory, EQA/VLN/3D scene understanding).
