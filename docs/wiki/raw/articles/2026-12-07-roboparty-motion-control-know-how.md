# Raw Study Receipt: RoboParty Lab — Humanoid Motion Control Know-How

- **Document Title**: 人形机器人运动控制 Know-How / Humanoid Motion Control Know-How
- **Authoring Organization**: RoboParty Lab (Party OS Documentation, `Locomotion` group)
- **Canonical URLs**:
  - Chinese (authoritative original): https://roboparty.com/documents/party-os?doc=motion-control-know-how&lang=zh
  - English (site mirror): https://roboparty.com/documents/party-os?doc=motion-control-know-how&lang=en
- **Retrieved**: `2026-12-07`
- **Privacy & Copyright Handling**: Metadata, structural outline, cited bibliography, open-source repository index, and attributed factual claims extracted cleanly for study and cross-comparison. Prose and schematic assets are not reproduced verbatim.

---

## 1. Pedagogical Structure (6 Chapters, 70 Sections, 17 Code Blocks)

Each algorithmic unit uses a consistent 3-part pattern: **Method Principle (Model + Constraints + Objective)** -> **Minimal Pseudocode / Code Pointers** -> **Method Limitations & Why the Paradigm Evolved**.

1. **Chapter 1 — Development Trends (`§1`)**:
   - Rapid 3-year shift (`MPC -> RL -> BFM`) across three axes: Hardware (anthropomorphic vs beyond-human DoF; Unitree G1 as current research baseline), Data (BFM scaling law, acquisition/quality/volume challenges), and Algorithm Paradigm (Physical AI vs LLM priors; supervised RL vs unsupervised RL; evaluation & privileged-filtering ambiguity).
   - Scaling comparison table (`Traditional IL` vs `Behavior Foundation Model [BFM]` vs `LLM`, citing Yuan et al., arXiv:2506.20487):
     - Inference parameters: `1M–3M` / `40M` / `7B`
     - Training data scale: `0.4M` (full LAFAN) / `10M–100M` (`AMASS+LAFAN`: `10M`, `62 h`) / `100T`
     - Training compute: `RTX 4090` / tens to ~100 GPUs for days / hundreds of GPUs for weeks
     - Inference hardware: `CPU` / `Orin GPU, 50 Hz` / `A100 cluster`
     - Data modality: `MoCap` / `MoCap + SMPL + multimodal` / `Text`
     - Manual intervention: `High` / `Retargeting & fine-tuning only` / `Low`
2. **Chapter 2 — Learning Paths (`§2–4`)**:
   - **Traditional Model-Based Path**: Robotics modeling & control (`Robot Dynamics Lecture Notes`) -> kinematics/floating-base dynamics -> Pinocchio + Unitree URDF + MuJoCo -> CMU Optimal Control (LQR vs QP vs MPC, `OSQP`/`qpOASES`) -> custom QP-WBC stand/step/squat -> `qiayuanl/legged_control` & ETH `OCS2` -> MIT *Underactuated Robotics*, ETH *Optimal and Learning Control* (arXiv:1708.09342), and Wensing et al. (T-RO 2023).
   - **RL Learning Path**: RL fundamentals -> end-to-end locomotion deploy pipeline -> `IsaacLab` simulation -> running open-source stacks (`Roboparty/roboto_origin`, `fan-ziqi/robot_lab`, `unitreerobotics`, `zitongbai/legged_lab`, `HybridRobotics/whole_body_tracking`, `AI4Animation`) -> task specialization.
3. **Chapter 3 — First Principles & Sim2Real (`§5–11`)**:
   - `Modeling + Solving` unifying view: state `X` (`7 + n` for position with quaternion orientation to avoid gimbal lock and $SO(3)$ discontinuity) + control `U` (`n`-dim torque/position); explicit dynamics `Xt+1 = F(Xt, Ut)` vs RL `env.step()` implicit simulator dynamics.
   - `Sim2Real` gap sources: contact approximation (collision hull simplification, spring-damper vs time-stepping integrators, implicit vs explicit integration), actuator mismatch, unmodeled latencies/multi-contact.
   - Kinematic feasibility != Dynamic feasibility (retargeted clips lack ground reaction force and motor torque/acceleration feasibility).
   - Structural comparison vs autonomous cars (high-DoF serial coupling), quadrotors (contact-driven dynamics mutation vs differential flatness), quadrupeds (bipedal low stability margin + dual-purpose arms), fixed-base manipulators (floating base), and simulated avatars (`橡皮人`: perfect state, 3-DoF spherical joints, unbounded torques, zero Sim2Real gap).
4. **Chapter 4 — Technical Framework Roadmaps (`§12`)**:
   - Classical ETH/BD stack: `Navigation -> Planning (TO) -> Controller (WBC) -> Estimator`.
   - 5 architectural candidates analyzed: (1) Whole-body Teleop -> VLA (teleop data bottleneck), (2) Upper/Lower Decoupled -> Arm VLA (whole-body dynamic coupling vs workspace sacrifice), (3) Decoupled `VLN + VLM (SMPL) + Retargeting + Universal Blind BFM Controller` (exploiting blind human motion data abundance), (4) Wheeled-Humanoid tradeoff, (5) Need for physics-grounded Physical AI.
5. **Chapter 5 — Model-Based Control (`§13–38`)**:
   - Optimal Control (`OCP`): DP (`DDP -> iLQR -> LQR`) vs NLP (`Shooting/Collocation -> SQP -> QP`) and receding-horizon `MPC`.
   - `LIP + ZMP` (`§15–18`), `SLIP + VMC` (`§19–22`), `WBD + WBC/TSID` (`§23–26`, Weight vs Null-Space, CLF/CBF, Pinocchio+CasADi), `SRBD + Convex MPC + WBC` (`§27–30`), `CD + NMPC + WBC` (`§31–34`, CMM $A_g(q)$), and `State Estimation` (`§35–38`, contact force via sensors or QDD Jacobian, CoM velocity fusion via Leg Odometry + IMU KF/EKF and KF–LQR duality).
6. **Chapter 6 — Learning-Based & BFM Control (`§39–75`)**:
   - RL/OCP theory (`§40`: Bellman optimality, Policy Gradient, Actor-Critic, PPO-Clip).
   - `Teacher-Student & DAgger` (`§41–44`), `DreamWaQ` (`§45–48`: QDD vs SEA context, velocity estimation dominance), `PIE` (`§49–52`: Warp raytracing, raw depth + latency randomization, Transformer+GRU, explicit+implicit terrain), `Attention-Based Foothold Optimization` (`§53–56`: CNN + relative coords Key/Value + MHA + 2-stage curriculum; note `lang=en` mistranslated this as "Attention Focus Optimization").
   - `Human-Robot Retargeting` (`§57–59`: SMPL/SMPL-H/SMPL-X, Z-up/pelvis align, shape fitting, `PHC` vs `GMR` vs `OmniRetarget` vs full TO/MPC), `DeepMimic` (`§60–62`: Human2Humanoid, BeyondMimic, adaptive sampling, RSI, ET), `AMP` (`§63–66`: Discriminator, `Expert ≈ +0.9` vs `Policy ≈ -0.9` vs `±0.2` observation, 5 mode-collapse mitigations).
   - `Behavior Foundation Models (BFM)` (`§67–75`): 3-class taxonomy (`FB`, `DeepMimic`, `Intrinsic/RND`); Multi-Teacher + Hard Mining + Distillation + Residual RL-Finetune (`TWIST`, World-Model Finetune); `SONIC` scaling (`100M` frames, `FSQ`, RoboParty G1 reproduction on `0.4M`/`10M` frames); `BFM-Zero / FBCPR` (`FB + GAN + penalty`, zero-shot Goal/Tracking/Reward + test-time latent-$z$ adaptation).

---

## 2. Attributed Empirical Claims & Author Observations

- **G1 `SONIC` Reproduction Setup & Ranking**: `BeyondMimic` codebase modified to concatenate multi-motion clips on `Unitree G1` (`50 Hz`, plain MLP actor without extra encoder):
  - `0.4M`-frame LAFAN training required `8×4096` parallel envs; `10M`-frame `LAFAN + AMASS` required `48×4096` envs (reported compute: `6× H20` GPUs for `5` days).
  - Empirical impact ranking: `Adaptive Sampling > Num Envs > Network Capacity > Future Frames` (future frames notably help fall recovery and standing up).
- **`AMP` Training Diagnostic**: Even converged, human-like `AMP` walking policies typically display `Expert score ≈ +0.9` and `Policy score ≈ -0.9` against raw Mocap (because statistical/high-frequency differences remain linearly separable to the discriminator); using a trained policy rollout as reference drops scores toward `±0.2`.
- **`DreamWaQ` Ablation**: CoM velocity estimation produces the largest blind-locomotion gain (often sufficient without auxiliary terrain/height reconstruction), whereas its impact on pure whole-body motion imitation tracking is far smaller.
- **Retargeting Priority**: `Hardware Embodiment > Retargeted Trajectory Continuity (pos+vel+acc) > RL Algorithm`.

---

## 3. Cited Literature & Open-Source Repositories

### Cited Papers, Books & Courses
- Kajita, S., & Tani, K. (1991). *Study of dynamic biped locomotion on rugged terrain* (IEEE ICRA) & Kajita *Humanoid Robots*.
- Raibert, M. *Legged Robots that Balance* & Pratt, J., et al. (2001). *Virtual Model Control* (IJRR).
- Mistry, M., Buchli, J., & Schaal, S. (2010). *Inverse dynamics control of floating base systems* (IEEE ICRA).
- Tassa, Y., Erez, T., & Todorov, E. (2012). *Synthesis and stabilization of complex behaviors through online trajectory optimization* (IROS).
- Orin, D. E., Goswami, A., & Lee, S. H. (2013). *Centroidal dynamics of a humanoid robot* (Autonomous Robots).
- Del Prete, A., et al. (2015). *Task Space Inverse Dynamics (TSID)*; Galloway, K., et al. (2015) *CLF-QP*; Abe, Y., et al. (2007); Dietrich, A., et al. (2015); Herzog, A., et al. (2016); Saab, L., et al. (2013); Escande, A., et al. (2014).
- Bellicoso, C. D., et al. (2016) *Whole body control and hierarchical optimization*; Grandia, R., et al. (2023) *Perceptive locomotion through NMPC* (T-RO).
- Wensing, P. M., et al. (2017) *MIT Cheetah proprioceptive actuator (QDD vs SEA)* (T-RO); Wensing, P. M., Posa, M., Hu, Y., et al. (2023) *Optimization-based control for dynamic legged robots* (T-RO).
- Buchli, J., et al. (2017) *Optimal and learning control for autonomous robots* (arXiv:1708.09342); CMU *Optimal Control* (Zac Manchester); MIT *Underactuated Robotics* (Russ Tedrake).
- Di Carlo, J., et al. (2018) *Convex MPC* (IROS); Bledt, G., et al. (2018) *MIT Cheetah 3*; Kim, D., et al. (2019) *WBIC* (arXiv:1909.06586).
- Camurri, M., et al. (2017) *Probabilistic contact estimation*; Brubaker, M. A., et al. (2009).
- Lee, J., et al. (2020) *Learning quadrupedal locomotion over challenging terrain* (Science Robotics).
- Nahrendra, I., et al. (2023) *DreamWaQ* (arXiv:2301.10602); Wang, Z., et al. (2024) *DreamWaQ humanoid key estimation* (IROS).
- Luo, S., et al. (2024) *PIE: Parkour with Implicit-Explicit Learning Framework* (RA-L); ETH *Attention-Based Map Encoding for Learning Generalized Legged Locomotion*.
- Peng, X. B., et al. (2018) *DeepMimic* & (2021) *AMP* (ACM ToG).
- Luo, Z., et al. (2023) *PHC* (ICCV) & (2025) *SONIC: Supersizing Motion Tracking*.
- He, T., et al. (2024) *Human2Humanoid* (arXiv:2403.04436), *OmniH2O* (arXiv:2406.08858), *ASAP* (arXiv:2502.01143); Ze, Y., et al. (2025) *TWIST* (arXiv:2505.02833).
- Araujo, J. P., et al. (2025) *GMR: Retargeting Matters* (arXiv:2510.02252); Yang, L., et al. (2025) *OmniRetarget* (arXiv:2509.26633).
- Yuan, M., et al. (2025) *Behavior Foundation Model: Towards Next-Generation Whole-Body Control* (arXiv:2506.20487); *Track Any Motions under Any Disturbances* (arXiv:2509.13833); *BFM-Zero* (arXiv:2511.04131).

### Referenced Codebases
- `https://github.com/Roboparty/roboto_origin` (and `Roboparty` org)
- `https://leggedrobotics.github.io/ocs2/`, `https://github.com/qiayuanl/legged_control`, `https://github.com/mit-biomimetics/Cheetah-Software`
- `https://stack-of-tasks.github.io/pinocchio/`, `https://deepwiki.com/acados/acados/7.2-python-examples`
- `https://isaac-sim.github.io/IsaacLab/main/index.html`, `https://github.com/leggedrobotics/rsl_rl`
- `https://github.com/fan-ziqi/robot_lab`, `https://github.com/zitongbai/legged_lab`, `https://github.com/HybridRobotics/whole_body_tracking`
- `https://github.com/LeCAR-Lab/human2humanoid`, `https://github.com/YanjieZe/GMR`, `https://github.com/amazon-far/holosoma`
- `https://github.com/facebookresearch/metamotivo`, `https://github.com/myismyname/awesome-bfm-papers`
