---
title: "Pillar 4: Model-Free RL Locomotion & Imitation"
type: concept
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
  - "../sources/roboparty-motion-control-know-how-2026.md"
related_adrs: []
relations:
  depends_on:
    - "../concepts/model-based-humanoid-control.md"
    - "../concepts/motion-retargeting-methods.md"
  applies_to:
    - "../embodiments/lumo-29dof.md"
    - "../embodiments/unitree-g1-and-rp1.md"
  uses:
    - "../concepts/humanoid-control-know-how.md"
---

# Pillar 4: Model-Free RL Locomotion & Imitation

Model-free Deep Reinforcement Learning bypassed classical MPC's modeling and online-solver bottlenecks by treating parallel GPU simulation as an implicit dynamics oracle. Every method in this pillar (`literature-claim` synthesis) highlights what enabled real-world deployment—and **which exact scaling or gradient bottlenecks** drove the shift toward differentiable world models and Behavior Foundation Models in [Pillar 5](world-models-bptt-and-bfm.md).

---

## 1. RL as Non-Convex Dynamic Programming (`Actor-Critic + PPO-Clip`)

Like classical `DDP`, RL builds on Markov Decision Processes and **Bellman optimality** ($V(x)$ and $Q(x, u)$). Instead of differentiating explicit equations of motion, **policy gradient** estimates gradients from discounted returns $G_t = \sum_{k \ge 0} \gamma^k r_{t+k}$. Subtracting a learned Critic baseline $V_\phi(s_t)$ yields low-variance advantage $\hat{A}_t = G_t - V_\phi(s_t)$, while **PPO-Clip** bounds policy updates via the probability ratio $\rho_t(\theta) = \frac{\pi_\theta(a_t \mid s_t)}{\pi_{\theta_{\text{old}}}(a_t \mid s_t)}$:

$$L^{\text{CLIP}}(\theta) = \mathbb{E}_t\left[\min\Big(\rho_t(\theta)\hat{A}_t,\; \text{clip}(\rho_t(\theta), 1-\epsilon, 1+\epsilon)\hat{A}_t\Big)\right]$$

```python
# Standard Actor-Critic + PPO-Clip update loop
obs = env.reset()
for it in range(num_iters):
    rollout = collect_steps(env, actor, steps_per_env)  # proprio + commands
    adv, ret = compute_gae(rollout.rewards, critic(rollout.obs), rollout.dones, gamma, lam)
    for epoch in range(ppo_epochs):
        ratio = torch.exp(actor.log_prob(rollout.actions) - rollout.old_log_probs)
        loss_pi = -torch.min(ratio * adv, torch.clamp(ratio, 1 - eps, 1 + eps) * adv).mean()
        loss_v = mse(critic(rollout.obs), ret)
        step_optimizers(loss_pi, loss_v)
```

---

## 2. Robust Blind & Perceptive Locomotion (`rsl_rl` Lineage)

### `Teacher-Student` & Online `DAgger` (Lee et al., *Science Robotics* 2020)
- **Principle**: Train a **privileged Teacher** $\pi_T(s_{\text{priv}})$ with exact simulator terrain heights, CoM velocity $v_{\text{CoM}}$, noise magnitude, and external pushes. Distill into a deployable **Student** $\pi_S(o_{\text{hist}})$ using **online `DAgger`** (stepping the simulation with $\pi_S$ while supervising `MSE(a_S, pi_T(s_priv))`), preventing covariate shift suffered by offline behavioral cloning.
- **Limitations**: Double training cost, and student performance is upper-bounded (often compressed) by action-matching MSE without reward preference.

### `DreamWaQ` — One-Stage Blind Locomotion (Nahrendra 2023; Wang IROS 2024)
- **Principle**: Enabled both by **QDD hardware** maturity (less Sim2Real actuator compliance gap than legacy SEA platforms) and an **explicit–implicit estimator (`CENet`)** inside 1-stage PPO: an observation-history encoder predicts explicit unavailable quantities ($v_{\text{CoM}}$, base height, local foot terrain) plus latent $z_t$, regularized by a decoder predicting next proprioceptive state $o_{t+1}$.
- **Key Empirical Takeaway**: In velocity-commanded blind locomotion, **estimating CoM velocity dominates performance** (often sufficient even without auxiliary heightmap terms). By contrast, in **whole-body motion imitation**, CoM velocity estimation produces a much smaller marginal gain.
- **Limitations**: Optimized for velocity tracking rather than multi-modal locomotion or precise choreography.

### `PIE` — One-Stage Perceptive Parkour (Luo et al., *RA-L* 2024)
- **Principle**: Adds depth sensing on top of `DreamWaQ` (`Vision + Proprio + DreamWaQ`).
- **Practical Engineering Tricks**:
  - **NVIDIA Warp raytracing** replaces slow VRAM-heavy Gym camera rendering, scaling parallel environments cleanly.
  - **Raw unfiltered depth + randomized latency/camera pose** mimics hardware RealSense spatial/temporal/hole-filling output better than clean smoothed renders.
  - **`Transformer` + `GRU` memory**: Pure multi-frame stacking learned stiff `trot` stepping even across gaps; adding a **GRU** unlocked natural parkour gaits.
  - **Hybrid terrain target**: Pure VAE collapsed; pure latent AE stalled at gaps; **explicit 4-foot clearance estimation + implicit elevation encoding** balanced generalization vs. exploratory drive.
- **Limitations**: Close-range depth occlusion (`< 0.1 m` / tall grass), forward-only camera FOV, tall boxes (`> 0.75 m`) mistaken for jumpable obstacles when close, and OOD open-grate stairs.

### Attention-Based Foothold Optimization (`落足点优化`, ETH)
- **Principle**: Uses a lightweight CNN on a robot-centric local heightmap, appends relative 3D coordinates $(x,y,z)$ as **Keys/Values**, and queries with proprioceptive/velocity commands via **Multi-Head Attention (`MHA`)**—producing interpretable attention heatmaps concentrated on viable footholds. Trained in 2 stages: noiseless perception warmup -> noisy/drifting deployment curriculum.
- **Limitations**: Multi-day training wall time, onboard inference overhead, 2.5D heightmaps cannot represent overhangs/caves, and degraded LiDAR/depth (`smoke`, glare) can perform worse than blind policies.

---

## 3. Imitation RL: `DeepMimic` & `AMP`

Once lower-body RL stabilized walking, human motion-capture corpora shifted objectives from heuristic CoM velocity rewards to **whole-body motion tracking**.

### `DeepMimic` (`Human2Humanoid` -> `BeyondMimic`)
- **Principle**: Replace locomotion heuristics with multi-term exponential tracking rewards over root pose/twist, joint angles/velocities, and body-link positions/orientations. Propagated into humanoid whole-body control via **`Human2Humanoid` (`CMU`)** and **`BeyondMimic` (`HybridRobotics/whole_body_tracking`)**.
- **Five Critical Training Levers**:
  1. Capable hardware + physically grounded PD gains ([Pillar 1](embodiment-dynamics-and-actuator-modeling.md)).
  2. Smooth, kinematically consistent retargeting ([Pillar 3](motion-retargeting-methods.md)).
  3. **Adaptive failure-weighted clip sampling**: Slice motions (e.g., `1 s` windows) and bias resets toward segments with high recent failure rates.
  4. **Reference State Initialization (`RSI`)**: Reset environments across all clip phases rather than only $t=0$.
  5. **Early Termination (`ET`)**: Terminate on torso collapse/divergence so broken ground-flailing transitions do not pollute policy gradients.
- **Limitations**: Clip-bound generalization, weak unmodeled terrain adaptation, and requires full-body reference inputs at deployment (unless distilled or reconstructed).

### `AMP` — Adversarial Motion Priors (Peng et al., *ToG* 2021)
- **Principle**: Trains an **`Actor-Critic + Discriminator`** ($D_\psi(s_t, s_{t+1})$) so an adversarial style reward blends with a simple task reward (joystick velocity), achieving **human-like walking with zero reference trajectory input at deployment**:

```python
# AMP step: discriminator learns expert vs policy transitions; actor receives blended reward
d_exp = disc(sample_expert_transitions())
d_pol = disc(buffer.transitions)
loss_D = lsgan_loss(d_exp, +1) + lsgan_loss(d_pol, -1) + w_gp * gradient_penalty(disc, exp)
r_style = torch.clamp(1.0 - 0.25 * (disc(trans) - 1.0) ** 2, min=0.0)
total_reward = w_task * r_task + w_style * r_style  # optimized via PPO-Clip
```

- **Crucial Practical Diagnostic (`literature-claim`)**: Even when `AMP` walking looks natural and converged, `Expert score` commonly stays around **`+0.9`** and `Policy score` around **`-0.9`** against raw Mocap (because high-frequency/statistical quirks remain linearly separable to $D$). Using rollouts from a trained reference policy as the "expert" pulls scores toward **`±0.2`**. Do **not** misdiagnose `±0.9` scores as training failure!
- **Five Mode-Collapse Mitigations**: Keep clip styles homogeneous; pair style with explicit gait/task rewards; apply discriminator weight/gradient penalties; tune transition frame count; assign separate discriminators per distinct style.
- **Limitations**: Learns *style* rather than *exact pose tracking*; even more sensitive than `DeepMimic` to foot slip/jumps in retargeted clips; still fails on stairs/slopes without matching terrain clips.

---

## Bridge to Pillar 5: Why Model-Free Imitation Hits a Ceiling

1. **Sample complexity & gradient interference**: On multi-motion corpora mixing quasi-static balance, walking, and high-dynamic kicks/flips, single-stage model-free PPO experiences conflicting policy gradients and demands massive parallel environments (`8×4096` to `48×4096`).
2. **Imagination vs. Rollout efficiency**: Differentiable learned world models ([Pillar 5](world-models-bptt-and-bfm.md)) provide analytic trajectory gradients via `BPTT`, cutting training time and position tracking error dramatically on [Dobot Lumo](../embodiments/lumo-29dof.md).
