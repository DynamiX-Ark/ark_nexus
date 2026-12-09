---
title: "Source: RoboParty Lab Humanoid Motion Control Know-How (2026)"
type: source
status: active
confidence: high
evidence_tier: literature-claim
created: 2026-12-07
updated: 2026-12-07
last_verified: 2026-12-07
supersedes: []
superseded_by: null
repo_refs: {}
sources:
  - "../raw/articles/2026-12-07-roboparty-motion-control-know-how.md"
related_adrs: []
relations:
  applies_to:
    - "../concepts/humanoid-control-know-how.md"
    - "../comparisons/humanoid-control-architectures-and-paradigms.md"
---

# Source: RoboParty Lab Humanoid Motion Control Know-How (2026)

Factual summary card for one external technical reference studied while designing DynamiX Ark's own 6-pillar Humanoid Motion Control Know-How. All empirical figures and design claims on this card come from the linked external document (`literature-claim`) unless cross-linked to verified Ark Nexus code pages.

## Provenance

- **Raw Receipt**: [`2026-12-07-roboparty-motion-control-know-how.md`](../raw/articles/2026-12-07-roboparty-motion-control-know-how.md)
- **Canonical URLs**: https://roboparty.com/documents/party-os?doc=motion-control-know-how&lang=zh (authoritative Chinese original) and `&lang=en` (English mirror; contains minor machine-translation artifacts such as `"Attention Focus Optimization"` for `Attention 落足点优化`).
- **Scope**: 6 chapters, 70 sections, 17 conceptual pseudocode blocks spanning classical OCP/MPC/WBC/estimation, RL locomotion, SMPL retargeting, DeepMimic/AMP, and multi-action BFMs (`Teacher-Student`, `SONIC`, `FB / BFM-Zero`).

## Key Takeaways Extracted

1. **Method Taxonomy & Unified Framing**: Frames both Model-Based Control and Deep RL as Optimal Control (`Modeling + Solving`), where RL trades explicit analytical dynamics `x_{t+1} = F(x_t, u_t)` for simulator rollouts `step()` and acts as a non-convex dynamic-programming solver.
2. **Physical Bottlenecks of Humanoid Control**: Identifies humanoids as floating-base systems combining high-DoF serial nonlinearity (vs autonomous vehicles), contact-driven dynamics mutations (vs differentially flat quadrotors), low bipedal static stability margins with dual-use arms (vs quadrupeds), and missing privileged state (vs simulated graphics avatars), explaining why kinematic retargeting feasibility does not imply dynamic feasibility.
3. **Model-Based Fidelity Progression**: Traces `LIP+ZMP -> SLIP+VMC -> WBD+WBC/TSID -> SRBD+Convex MPC+WBC -> CD+NMPC+WBC` alongside contact and CoM velocity state estimation (`Foot Odometry + IMU` Kalman filtering), documenting how solver ROI motivated learning-based shifts.
4. **Locomotion & Imitation RL Observations**:
   - Attributes viability of 1-stage blind RL (`DreamWaQ`) both to QDD actuator hardware maturity (compared to legacy SEA compliance) and to CoM velocity estimation; reports velocity estimation contributes most in blind locomotion and much less in motion tracking.
   - Documents `PIE` perceptual engineering choices: NVIDIA Warp parallel raytracing, unfiltered low-res depth with latency/pose randomization matching RealSense filters, `Transformer + GRU` temporal encoding, and explicit foot clearance + implicit terrain map hybrid targets.
   - Records `AMP` practical diagnostics: successful policies still maintain `Expert score ≈ +0.9` and `Policy score ≈ -0.9` against raw Mocap (dropping toward `±0.2` against policy-generated references), plus 5 mode-collapse mitigations.
   - States empirical retargeting priority: `Hardware Embodiment > Retargeted Trajectory Continuity (pos+vel+acc) > RL Algorithm`.
5. **Multi-Action BFM Scaling & Tradeoffs**:
   - Reproduces `SONIC`-style single-stage multi-motion tracking on Unitree G1 (`50 Hz`, plain MLP actor on modified `BeyondMimic`): `0.4M` LAFAN required `8×4096` envs while `10M` LAFAN+AMASS required `48×4096` envs (`6× H20 × 5 days`), ranking importance as `Adaptive Sampling > Num Envs > Network Capacity > Future Frames`.
   - Highlights gradient conflicts in 1-stage multi-action PPO (quasi-static balance vs walking vs high-dynamic kicks) motivating 3-stage `Multi-Teacher + Distillation + Residual RL-Finetune`, while noting that `SONIC` / `DeepMimic` Early Termination yields harsh OOD snapping whereas `FB / FBCPR` (`BFM-Zero`) enforces smooth occupancy continuity at the cost of averaging across `in-the-air` dynamics mutations.
6. **Note on Coverage Boundaries**: RoboParty's document does not cover differentiable learned world models with BPTT/SHAC (`SuperMimic` / `DobotMimic`) or reflected multi-stage actuator armature inertia derivation (`J_arm`), both of which are authored from Ark Nexus's own verified repos in our compiled wiki.

## Wiki Pages Updated

- [Humanoid Control Know-How (Hub)](../concepts/humanoid-control-know-how.md)
- [Embodiment Dynamics & Actuator Modeling](../concepts/embodiment-dynamics-and-actuator-modeling.md) *(contrasts Ark Nexus Lumo findings)*
- [Model-Based Humanoid Control & Estimation Intuition](../concepts/model-based-humanoid-control.md)
- [Humanoid Motion Retargeting Methods](../concepts/motion-retargeting-methods.md)
- [Model-Free RL Locomotion & Imitation](../concepts/rl-locomotion-and-imitation.md)
- [Differentiable World Models (BPTT) & BFMs](../concepts/world-models-bptt-and-bfm.md)
- [Sim2Real, Latency & Deployment Engineering](../concepts/sim2real-and-deployment-engineering.md)
- [Decision Atlas: Humanoid Control Architectures & Paradigms](../comparisons/humanoid-control-architectures-and-paradigms.md)
