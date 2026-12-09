---
title: "Pillar 5: Differentiable World Models (BPTT) & Behavior Foundation Models"
type: concept
status: active
confidence: high
evidence_tier: sim-validated
created: 2026-12-07
updated: 2026-12-07
last_verified: 2026-12-07
supersedes: []
superseded_by: null
repo_refs:
  mimic_portal: "5dfda1d"
  menagerie_lite: "1ff2506"
sources:
  - "../sources/org-baseline-2026-12-07.md"
  - "../sources/roboparty-motion-control-know-how-2026.md"
related_adrs: []
relations:
  applies_to:
    - "../embodiments/lumo-29dof.md"
    - "../embodiments/unitree-g1-and-rp1.md"
  depends_on:
    - "../concepts/rl-locomotion-and-imitation.md"
    - "../concepts/embodiment-dynamics-and-actuator-modeling.md"
    - "../projects/mimic-portal.md"
  validates:
    - "../comparisons/supermimic-vs-partymimic-vs-dobotmimic.md"
  uses:
    - "../projects/humanoid-research-tracks.md"
---

# Pillar 5: Differentiable World Models (BPTT) & Behavior Foundation Models

To move from single-clip motion trackers to **generalist whole-body humanoid controllers** ("motion cerebellums" spanning locomotion, dance, flips, falls, and loco-manipulation), four major training lineages have emerged. Literature surveys (`Yuan et al., arXiv:2506.20487`) classify three model-free BFM families (`DeepMimic Scaling`, `Unsupervised FB`, `Intrinsic Reward / RND`); DynamiX Ark's core [MimicPortal](../projects/mimic-portal.md) stack proves a fourth **Differentiable World Model + SHAC/BPTT** lineage in simulation across 137 evaluated Lumo models.

---

## 1. Lineage 1 (Ark Nexus Active Core): Differentiable World Model + SHAC/BPTT (`sim-validated`)

Originating from **SuperMimic** (`Liao et al., arXiv:2610.28480`) and **PartyMimic** (`0897936`) and specialized into **DobotMimic / Stable DobotMimic** in [MimicPortal](../projects/mimic-portal.md), this recipe replaces sample-heavy PPO policy gradients with **first-order analytic backpropagation through time (`BPTT`)** across a learned differentiable world model:

### Core Three-Stage Loop (`mimicportal/train.py` & `objective.py`, `code-inspected`)
1. **Collect**: Step `4096` parallel `mjlab` / `MuJoCo Warp` environments (`50 Hz` control, `200 Hz` physics, `buffer_steps = 1000`, `utd = 0.4`), writing transitions to replay.
2. **Fit World Model**: Train dynamics surrogate $\hat{F}_\psi$, reward head, and termination head $d_t$ against real physics transitions.
3. **Imagine & Update (`SHAC` Objective, `horizon = 32`)**: Unroll policy $\pi_\theta$ cleanly inside the differentiable world model and compute soft-survival return (`objective.py`):

$$J = \sum_{t=0}^{H-1} \gamma^t c_t r_t + \gamma^H c_H V_\phi(z_H), \qquad c_t = \prod_{k < t}(1 - d_k)$$

```python
# Conceptual SuperMimic / MimicPortal update cycle (Algorithm A.1)
for it in range(iterations):
    collect_sim_steps(env, policy, replay_buffer, horizon_steps)
    fit_world_model(world_model, reward_head, term_head, replay_buffer)
    z = sample_imagined_starts(replay_buffer, batch=2048)  # default --pi_batch 2048; 4096 in SuperMimic
    r_seq, d_seq = imagine_rollout(world_model, policy, z, horizon=32)  # differentiable!
    J, c_t, c_H = actor_objective(r_seq, d_seq, critic(z_final), gamma=0.99)
    update_actor_bptt(-J.mean())       # analytic gradient through world model
    update_critic_td_lambda(r_seq, d_seq, critic)
```

### Dual Reference Interfaces (`code-inspected`)
- **`--interface joint` (`DeployBlink`)**: Feeds goal frames (`goal_frames = 10`, `hist = 10`) of reference root poses + joint positions/velocities (optional `--obs_err kp` keypoint-error residual head).
- **`--interface sparse5` (`DeploySparse5`)**: Feeds 6 sparse keypoints (`pelvis`, `head/torso`, `left/right_wrist`, `left/right_ankle`) with a frozen IK-like **reference-action skip MLP** $a = \text{kp2q}(\text{goal}) / \alpha + \text{dec}(\cdot)$ (`--kp_skip`) plus auxiliary joint-prediction loss (`--kp_aux`), enabling teleoperation and sparse task planners without full 29-DoF target trajectories.

### Measured Lumo Recipes from 137 Models & 126 Ablations (`sim-validated`)
Evaluated on `110` held-out clips (`51`-clip common pass; full breakdown in [SuperMimic vs PartyMimic vs DobotMimic](../comparisons/supermimic-vs-partymimic-vs-dobotmimic.md)):
- **Tracking Accuracy**: `DobotMimic` reaches **`64.4 mm` link Pos RMSE** and **`58.9 mm` root Pos RMSE** (`95/110` pass)—cutting link error by **`-45.5%`** vs `SuperMimic` (`118.1 mm`, `212.3 min`) and **`-60.5%`** vs `PartyMimic` (`162.8 mm`, `98.3 min`).
- **Highest-Leverage Design Choices**:
  - **Root orientation history/future**: Cuts link RMSE by **`-230.3 mm`** (future) and **`-225.4 mm`** (history); keep Critic relative-position features.
  - **Normalization & Activations**: Adding `LayerNorm` to Actor/Critic cuts **`-43.8 mm`** link RMSE; `GELU` in WM/termination cuts **`-10.1 mm`**; velocity-delta integration degrades (`+27.0 mm`), whereas error scaling recovers **`-20.1 mm`**.
  - **Optimizers**: Keep Actor LR scheduling for both `Muon` and `Adam`; switching Critic alone to full `Adam` adds **`+41.6 mm`**.
  - **Compute vs. Accuracy**: Batched FK/reward saves **`-63.7%`** wall time and CUDA-graph Actor capture saves **`-38.0%`** (`+21.4 mm` tradeoff), whereas halving batch size (`4096 -> 2048`) saves `-47.1%` at a **`+29.2 mm`** RMSE penalty—**optimize kernel execution before shrinking batch size**.
  - **Adaptive Coverage & High-Dynamic Robustness**: Combines `--fail_reset 0.3`, `div_k=24` clusters, and `spot.Cover` LP cluster allocation. Fine-tuning `407` flip clips yields `51/77` complete flips (`DobotMimic`) and `56/77` (`SuperMimic`), while **`Stable DobotMimic`** withstands **`100 / 400 / 700 / 1,000 N` (`0.2 s` `+X`) torso pushes** and self-recovers from falls.

---

## 2. Lineage 2: Multi-Teacher Distillation + Residual RL-Finetune (`literature-claim`)

- **Problem Addressed**: Single-stage PPO on mixed-dynamics corpora (quasi-static balance + walking + high-dynamic kicks) suffers gradient interference on single-GPU budgets.
- **Three-Stage Solution**:
  1. **Specialist Teachers**: Partition motions (manual taxonomy, K-means, or **`PHC` Hard Mining** iteratively freezing earlier teachers and spawning new networks for failing clips) and train specialist `DeepMimic` teachers.
  2. **Supervised Distillation**: Roll out teachers in proportional parallel environments (`e.g., 1000 walk / 2000 run / 3000 jump` matching corpus ratios) and train a unified Student via action MSE or KL (`TWIST`, *arXiv:2505.02833*).
  3. **Residual RL / World-Model Fine-Tuning**: Because supervised students lack fall-avoidance reward penalties, freeze the student and train a small residual policy $\pi_{\text{res}}$ with `PPO + KL` (or world-model guidance, *arXiv:2509.13833*) to restore real-world balance.
- **Limitations**: High 3-stage pipeline complexity, student compression loss vs. teachers, and poor scaling to 100M-frame corpora.

---

## 3. Lineage 3: Single-Stage Scaled `DeepMimic` (`SONIC`, `literature-claim`)

- **Principle**: Proves an imitation **scaling law** (`100M` frames, multi-modal encoders, `FSQ` discrete motion latents, high parallel environment count, and deep networks) where brute-force scale resolves multi-motion gradient conflicts inside one policy.
- **External Unitree G1 Scaling Evidence (RoboParty Reproduction)**: Running plain-MLP `BeyondMimic` with concatenated multi-motion clips at `50 Hz`: `0.4M` LAFAN required `8×4096` envs, whereas `10M` `LAFAN+AMASS` required `48×4096` envs (`6× H20 × 5 days`). Measured priority order: **`Adaptive Sampling > Num Envs > Network Capacity > Future Frames`** (future frames markedly improved fall recovery).
- **Limitations**: Extreme compute/curation cost, and **harsh OOD reactions**: Early Termination induces a fear of threshold violation, causing violent snapping/twitching if pushed OOD during interaction.

---

## 4. Lineage 4: Unsupervised Forward-Backward (`FB` / `FBCPR` / `BFM-Zero` & Ark Nexus `UFO`, `literature-claim`)

- **Principle (`Meta Motivo` -> `BFM-Zero`, *arXiv:2511.04131*; active in Ark Nexus as `UFO`)**: Learns two coupled maps without task rewards by sampling latent skills $z$ (mixed uniform + Backward-encoded states):
  - **Forward map $F(s, a, z)$** predicts discounted future state occupancy under $\pi(s, z)$; **Backward map $B(s')$** embeds target states such that transition occupancy matches $F(s,a,z)^\top B(s')$.
- **Zero-Shot Multi-Modal Inference + Latent Adaptation**:
  1. **Goal Reaching**: $z = B(s_{\text{goal}})$.
  2. **Motion Tracking**: $z_t = B(s^{\text{ref}}_{t+k})$.
  3. **Reward Guidance**: $z = \mathbb{E}_s[B(s)\,r(s)]$.
  4. **Test-Time OOD Adaptation (no weight updates!)**: Given unmodeled payload or balance shift, initialize $z_0 = B(s_{\text{goal}})$ and gradient-optimize **latent vector $z_{\text{adap}}$** directly.
- **`FBCPR` (`FB + GAN + Safety`)**: Adds an `AMP`/GAN style regularizer (`LAFAN`) plus collision/joint-limit penalties so unsupervised compliant policies stay anthropomorphic.

```python
# Forward-Backward (FB) conceptual update (reward-free multi-skill pretraining)
z = sample_mixed_latents(batch, backward_net(s_next))  # uniform + B(s') improves stability
F_curr = forward_net(s, a, z)
F_target = phi_detach(s_next) + gamma * forward_target(s_next, actor(s_next, z), z)
loss_fb = occupancy_mse(F_curr, backward_net(s_future))  # binds (s,a,z) to future states
loss_actor = -torch.sum(forward_net(s, actor(s, z), z) * z, dim=-1).mean()
```

---

## 5. Open Engineering Tension in Ark Nexus

> [!WARNING] Unresolved Tradeoff: Smooth Compliance (`FB`/`UFO`) vs. Agile Precision (`BPTT`/`SONIC`)
> `FB / FBCPR` policies are naturally compliant and friendly during human interaction because occupancy optimization preserves dynamic continuity—yet **averaging future state occupancies over discontinuous dynamics hurts `in-the-air` ballistic/contact-switching motions**. Conversely, `BPTT` (`SuperMimic`/`DobotMimic`) and `SONIC` achieve `64.4 mm` tracking accuracy and `56/77` flips, but depend on explicit recovery tuning (`Stable DobotMimic`, future-frame context) to stay graceful when pushed OOD. Ark Nexus tracks both paths simultaneously across [MimicPortal](../projects/mimic-portal.md) (`BPTT`), `UFO`, `P-BFM`/`I-BFM`, and `INTACT-JEPA` ([Broader Research Tracks](../projects/humanoid-research-tracks.md)).
