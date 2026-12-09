---
title: "Pillar 2: Model-Based Humanoid Control & Estimation Intuition"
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
    - "../concepts/embodiment-dynamics-and-actuator-modeling.md"
  applies_to:
    - "../embodiments/lumo-29dof.md"
    - "../embodiments/unitree-g1-and-rp1.md"
  uses:
    - "../concepts/humanoid-control-know-how.md"
---

# Pillar 2: Model-Based Humanoid Control & Estimation Intuition

Although modern humanoid whole-body policies rely heavily on RL and differentiable world models ([Pillar 4](rl-locomotion-and-imitation.md) and [Pillar 5](world-models-bptt-and-bfm.md)), classical model-based control (`literature-claim`) provides the **physical modeling abstractions, constraint geometry, and state-estimation intuition** that directly inform modern observation spaces, contact rewards, and controller architectures. Each method below follows a disciplined progression: *Model + Constraints + Objective -> Minimal Algorithmic Skeleton -> Failure Mode -> What Survives Today*.

---

## 1. Discrete Optimal Control (`OCP`) & Solver Taxonomy

Discretizing continuous dynamics over $N$ steps ($x_{k+1} = F(x_k, u_k)$ via Euler, RK4, or implicit integration) splits classical OCP solving into two families:

- **Dynamic Programming (`DP`) Branch**: Exploits Markovian step-by-step recursion (`Bellman optimality`) via value-to-go derivatives -> **`DDP`** -> **`iLQR`** (Gauss-Newton Hessian approximation) -> local **`LQR`**. *(Deep RL sits on this same DP root, replacing model gradients with policy-gradient sampling.)*
- **Nonlinear Programming (`NLP`) Branch**: Stacks all trajectory variables $z = [x_{0:N}, u_{0:N-1}]$ into a single sparse problem via `Direct Shooting` or `Direct Collocation` -> **`SQP`** -> **`QP`** subproblems (`OSQP`, `qpOASES`, `acados`, `OCS2`).

**Receding-Horizon `MPC`**: Solves an $N$-step finite-horizon OCP at time $t$, executes only $u_0^*$, re-measures $x_{t+1}$, and re-solves—converting open-loop trajectory optimization into closed-loop feedback capable of anticipating overshoot before it occurs.

---

## 2. Template Models: `LIP + ZMP` and `SLIP + VMC`

### `LIP + ZMP` (Linear Inverted Pendulum + Zero Moment Point — Kajita 1991, HRP-2 / ASIMO)
- **Model & Constraints**: Concentrates robot mass into a point CoM at constant height $z_c$, neglects upper-body angular momentum ($\dot{L}=0$), and decouples horizontal axes: $\ddot{x} = \frac{g}{z_c}(x - p_x)$. Ground stability requires the **ZMP** $p = (p_x, p_y)$ (point where horizontal moments of inertial + gravitational forces vanish) to lie strictly inside the foot support polygon box bounds: $p_{\min} \le p \le p_{\max}$.
- **Objective & Solver**: Quadratic tracking of CoM/ZMP reference yields a tiny convex `QP` or closed-form preview controller, driving joint position commands via IK.
- **Limitations**: Rigid flat-ground & constant-CoM-height assumptions forbid aerial phases, running, and large push recovery; effectively treats legs as grounded manipulators rather than a force-controlled floating base.

### `SLIP + VMC` (Spring-Loaded Inverted Pendulum + Virtual Model Control — Raibert, Pratt 2001)
- **Model & Control Law**: Splits gait into **stance** (virtual spring-damper forces supporting CoM height and body `roll/pitch`) and **swing** (Raibert linear-velocity foothold heuristic $x_f = \frac{1}{2}v_{\text{CoM}} T_{\text{st}} + k_v(v_{\text{CoM}} - v_{\text{cmd}})$). Maps virtual task wrench $F_{\text{virt}}$ to joint torques via virtual work: $\tau = J(q)^\top F_{\text{virt}}$.
- **Minimal Swing/Stance Switching Logic**:
  ```python
  if in_stance:
      F_virt = kp_com * (x_des - x_com) + kd_com * (v_des - v_com) + gravity_comp
      tau = J_stance.T @ F_virt
  else:
      x_foot_des = raibert_foothold(v_com, v_cmd, t_stance)
      tau = J_swing.T @ pd_task(x_foot_des, x_foot, v_foot)
  ```
- **Limitations**: Heuristic foot placement ignores friction/joint limits, gain tuning does not scale cleanly to 29-DoF whole-body coordination, and pure Jacobian transpose lacks full-body dynamic coupling.

---

## 3. Instantaneous Whole-Body Control: `WBD + WBC / TSID`

Linearizes the exact [Pillar 1](embodiment-dynamics-and-actuator-modeling.md) floating-base equations at the current state $q, \dot{q}$ (treating mass/Coriolis/Jacobian matrices as constants over one control tick) to solve for instantaneous decision variables $z = [\ddot{q}, f_c, \tau]^\top$ at **`500–1000 Hz`**:

$$\min_{z} \sum_{i} w_i \| A_i z - b_i \|^2 \quad \text{s.t.} \quad \begin{cases} M\ddot{q} + h = S^\top \tau + J_c^\top f_c \\ J_c \ddot{q} + \dot{J}_c \dot{q} = 0 \;\; (\text{stance contact}) \\ |f_{c,x}|, |f_{c,y}| \le \mu f_{c,z}, \;\; f_{c,z} \ge 0 \\ \tau_{\min} \le \tau \le \tau_{\max} \end{cases}$$

- **Multi-Task Arbitration**: **Weighted QP** (soft task priorities via weights $w_i$; Del Prete `TSID` 2015) vs. **Null-Space / Hierarchical QP (`HQP`)** (strict lexicographic task priorities, Herzog 2016 / Escande 2014). Nonlinear stability/safety guarantees (`CLF` / `CBF`) still fit inside QP because control-affine dynamics $\dot{x} = f(x) + g(x)u$ stay linear in $u$ at fixed $x$.
- **Minimal Pinocchio + QP Skeleton**:
  ```python
  pin.computeAllTerms(model, data, q, v)
  M, nle = data.M, data.nle
  J_c, dJ_c_v = contact_jacobian_and_drift(model, data, q, v)
  H, g, A_eq, b_eq, A_ineq, b_ineq = assemble_wbc_qp(M, nle, J_c, dJ_c_v, task_targets)
  ddq, f_c, tau_cmd = solve_qp(H, g, A_eq, b_eq, A_ineq, b_ineq)  # OSQP / qpOASES
  ```
- **Limitations**: Myopic single-frame optimization cannot plan multi-step recovery (it reacts to overshoot rather than preventing it), motivating receding-horizon `MPC + WBC` hierarchies.

---

## 4. Hierarchical `MPC + WBC` (`SRBD` vs. `Centroidal Dynamics`)

Running full-body `WBD` inside a multi-step nonlinear `MPC` is typically too slow for real-time 1 kHz deployment. Classical humanoid stacks therefore decouple a **low-frequency predictive `MPC` (`30–100 Hz`)** above a **high-frequency `QP-WBC` (`500–1000 Hz`)**:

| Architecture | High-Level Model & Assumptions | MPC State / Input | Solver Class | Strength vs. Bottleneck |
| --- | --- | --- | --- | --- |
| **`SRBD + Convex MPC + WBC`** (Di Carlo 2018; Kim 2019; BD Atlas `v1.0`) | Top 6 floating-base rows ("potato model"): massless legs, small `roll/pitch`, linearized $\omega \times I\omega$, fixed footholds over horizon | $x=[\Theta, p, \omega, \dot{p}, g]$, $u=f_c$ | Convex multi-step **QP** | Very fast; mature quadruped locomotion, but fails when humanoid arm inertia or loco-manipulation matters. |
| **`CD + NMPC + WBC`** (Orin 2013; Grandia 2023; BD Atlas `v2.0`; ETH `OCS2`) | **Centroidal Momentum Matrix (`CMM`, 质心动量矩阵)**: $h_G = A_G(q)\dot{q}$ captures time-varying link inertias while omitting joint torques from MPC | $x=[h_G, p_{\text{com}}, q_{\text{joints}}]$, $u=[f_c, \dot{q}_{\text{joints}}]$ | **NMPC** (`SQP` / `iLQR`) | Coordinates whole-body balance + manipulation + footholds, at high modeling/C++ autodiff engineering cost (low ROI vs. modern RL/BPTT). |

---

## 5. Classical State Estimation (`Contact` & `CoM Velocity`)

Feedback controllers require states not directly measured by encoders or IMUs:
- **Contact Detection**: Either dedicated foot force/torque sensors (higher hardware cost & impact noise) or QDD motor-current estimation via static Jacobian $f_c = (J_c^\top)^+ \tau$ / momentum-observer residual filtering (Camurri 2017).
- **CoM Velocity Fusion (`Foot Odometry + IMU`)**: Leg-kinematic velocity ($v_{\text{com}} = -J_c \dot{q}$ during stance) has zero long-term drift but high impact noise; IMU acceleration integration is smooth short-term but drifts with bias/temperature. Fusing both via **Linear Kalman Filter (`KF`) / `EKF`** exploits the formal **Estimation–Control Duality** (`KF/EKF <-> LQR/iLQR`):

  ```python
  # Linear KF step (stance leg odometry measurement + IMU acceleration input)
  x_pred = A @ x + B @ a_imu_world
  P_pred = A @ P @ A.T + Q_process
  K = P_pred @ H.T @ np.linalg.inv(H @ P_pred @ H.T + R_meas)
  x = x_pred + K @ (z_leg_odom - H @ x_pred)
  P = (I - K @ H) @ P_pred
  ```

---

## 6. What Survives into Modern Ark Nexus Controllers

| Classical Principle | Modern Descendant in Ark Nexus / Learning-Based Control |
| --- | --- |
| Foot-odometry + IMU Kalman estimation | Learned state-estimation heads (`DreamWaQ` CENet predicting $v_{\text{com}}$, BeyondMimic history encoders) |
| Friction cone & unilateral contact constraints | MuJoCo `condim=3` foot overrides ([Lumo 29-DoF](../embodiments/lumo-29dof.md)) and `MimicPortal` `--contact_reward` / `--foot_stance` |
| Task-space / Centroidal IK & smoothness | Optimization-based retargeters (`PyRoki`, `GMR`, `OmniRetarget`) enforcing velocity/acceleration continuity ([Pillar 3](motion-retargeting-methods.md)) |
| Finite-horizon `MPC` predictive lookahead | Future goal-frame preview (`--goal_frames 10`) & imagined world-model `BPTT` rollouts (`horizon = 32` in [Pillar 5](world-models-bptt-and-bfm.md)) |
