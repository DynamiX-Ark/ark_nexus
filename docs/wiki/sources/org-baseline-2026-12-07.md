---
title: "Source: DynamiX Loop Organization Baseline (2026-12-07)"
type: source
status: active
confidence: high
evidence_tier: code-inspected
created: 2026-12-07
updated: 2026-12-07
last_verified: 2026-12-07
supersedes: []
superseded_by: null
repo_refs:
  ark_nexus: "a607131"
  menagerie_lite: "1ff2506"
  motion_studio: "83fbe0f"
  mimic_portal: "5dfda1d"
sources:
  - "../raw/repos/2026-12-07-org-baseline.md"
related_adrs: []
relations:
  applies_to:
    - "../embodiments/lumo-29dof.md"
    - "../embodiments/unitree-g1-and-rp1.md"
  validates:
    - "../projects/menagerie-lite.md"
    - "../projects/motion-studio.md"
    - "../projects/mimic-portal.md"
    - "../projects/simulation-and-deployment.md"
    - "../projects/humanoid-research-tracks.md"
---

# Source: DynamiX Loop Organization Baseline (2026-12-07)

## Provenance

- **Raw receipt**: [2026-12-07-org-baseline.md](../raw/repos/2026-12-07-org-baseline.md)
- **Inspected commits**: `dynamix_loop_nexus@a607131` (renamed to `ark_nexus` under `DynamiX Ark` on 2026-12-09), `menagerie_lite@1ff2506`, `motion_studio@83fbe0f`, `mimic_portal@5dfda1d`.
- **Unattached checkout**: `rl_deploy` (`../dobot-ws/rl_deploy` absent in this workspace snapshot).

## Key Takeaways Extracted

1. **Lumo model divergence across repo boundaries**: [menagerie_lite](../projects/menagerie-lite.md) owns `lumo/lumo.xml` (`kp=500, dampratio=1` gallery servos) and derives standalone unactuated `lumo/lumo_mjlab.xml` (`nq=36, nv=35, nu=0, nbody=31, ngeom=89`), whereas [mimic_portal](../projects/mimic-portal.md) wraps `lumo_mjlab.xml` with BeyondMimic-style armature-scaled implicit PD (`10 Hz`, `damping_ratio=2.0`), `DEFAULT_JOINT_POS` offsets, and foot contact overrides (`condim=3, priority=1`).
2. **Concrete MimicPortal motion & ONNX interfaces**: `MotionLib` resamples retargeted clips to `50 Hz` (`CONTROL_DT = 0.02`, `wxyz` quaternions), and `export_deploy_onnx.py` emits either `DeployBlink` (`--interface joint`) or `DeploySparse5` (`--interface sparse5`) graphs over raw inputs.
3. **Full organization map**: Beyond the 3-stage pipeline + Menagerie Lite, Ark Nexus's roadmap and site define active research tracks across motion generation, unsupervised skill primitives (`UFO`), perceptive/interactive BFMs (`P-BFM`, `I-BFM`), representation/world models (`INTACT-JEPA`, `SADL`), and task intelligence.

## Wiki Pages Updated

- Projects: [menagerie-lite.md](../projects/menagerie-lite.md), [motion-studio.md](../projects/motion-studio.md), [mimic-portal.md](../projects/mimic-portal.md), [simulation-and-deployment.md](../projects/simulation-and-deployment.md), [humanoid-research-tracks.md](../projects/humanoid-research-tracks.md)
- Embodiments: [lumo-29dof.md](../embodiments/lumo-29dof.md), [unitree-g1-and-rp1.md](../embodiments/unitree-g1-and-rp1.md)
- Concepts & Comparisons: [motion-retargeting-methods.md](../concepts/motion-retargeting-methods.md), [supermimic-vs-partymimic-vs-dobotmimic.md](../comparisons/supermimic-vs-partymimic-vs-dobotmimic.md)
- Datasets & Handoffs: [humanoid-motion-and-manipulation-corpora.md](../datasets/humanoid-motion-and-manipulation-corpora.md), [motion-studio-to-mimic-portal.md](../handoffs/motion-studio-to-mimic-portal.md), [mimic-portal-to-rl-deploy.md](../handoffs/mimic-portal-to-rl-deploy.md)
