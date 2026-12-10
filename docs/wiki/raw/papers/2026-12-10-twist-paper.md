# Raw Paper Digest: TWIST — Teleoperated Whole-Body Imitation System (`arXiv:2505.02833`)

Sanitized full-text digest extracted from `https://arxiv.org/html/2505.02833v1` (plus quantitative values read directly from Figures 6 and 8: `rl+bc_v2.png` and `bar_chart_v2.svg`). No implementation repository source code was inspected.

---

## 1. Bibliographic Metadata & BibTeX

- **Title**: *TWIST: Teleoperated Whole-Body Imitation System*
- **Authors**: Yanjie Ze, Zixuan Chen, João Pedro Araújo, Zi-ang Cao (Stanford University), Xue Bin Peng (Simon Fraser University), Jiajun Wu, C. Karen Liu (Equal contribution & equal advising indicated in paper)
- **arXiv ID & Date**: `arXiv:2505.02833v1 [cs.RO]` (Submitted `2025-05-05`)
- **License**: `CC BY 4.0`
- **URLs**:
  - Abstract: `https://arxiv.org/abs/2505.02833`
  - Full HTML: `https://arxiv.org/html/2505.02833v1`
  - PDF: `https://arxiv.org/pdf/2505.02833`
  - Project Page: `https://humanoid-teleop.github.io`

```bibtex
@article{ze2025twist,
  title={TWIST: Teleoperated Whole-Body Imitation System},
  author={Ze, Yanjie and Chen, Zixuan and Ara{\'u}jo, Jo{\~a}o Pedro and Cao, Zi-ang and Peng, Xue Bin and Wu, Jiajun and Liu, C. Karen},
  journal={arXiv preprint arXiv:2505.02833},
  year={2025}
}
```

---

## 2. Three-Stage Pipeline: MoCap -> Retargeting -> RL+BC Imitation (Section 3)

TWIST formulates whole-body humanoid teleoperation as real-time motion retargeting and local-frame whole-body tracking using a single unified neural network controller across three stages:

### Stage 1: Curating Humanoid Motion Datasets (Section 3.1)
- **Large-Scale Offline Corpus**: `>15,000` clips (`~42 hours`) from **AMASS** and **OMOMO** (filtering out unfeasible motions such as stair climbing), retargeted offline using a PHC-style key-body position optimizer augmented with temporal smoothness optimization.
- **In-House Online MoCap Corpus**: `150` random clips (`~0.5 hours`) captured via the live MoCap setup and retargeted with the **online IK retargeter** (built on **Mink** / MuJoCo) to expose the policy to calibration drift, occlusions, and online retargeting non-smoothness.
- **Online Retargeting Improvement**: Instead of optimizing body orientations alone, TWIST's online retargeter jointly optimizes **3D joint positions and body orientations**, reducing the offline-to-online smoothness gap (sum of tracking error metrics drops from `2.36` / `2.09` to `2.09` / `1.52`, Figure 8 left).

### Stage 2: Two-Stage Teacher-Student RL+BC Training in IsaacGym (Section 3.2)
- **Privileged Teacher Policy ($\pi_{\text{tea}}$)**: Trained with **PPO** in IsaacGym with privileged access to **`2 seconds` of future reference motion frames**, enabling anticipatory smooth gaits. Tracks joint positions and root velocities in the **robot's local frame** (rather than world frame) to reduce accumulated drift and match real-world teleoperation. Reward: $r_{\text{tea}} = r_{\text{track}} + r_{\text{penalty}}$.
- **Deployable Student Policy ($\pi_{\text{stu}}$)**: Uses only proprioception and a **single current reference frame** (no future frames). Jointly optimized via hybrid RL + Behavior Cloning (`RL+BC`):
  $$L(\pi_{\text{stu}}) = L_{\text{RL}}(\pi_{\text{stu}}) + \lambda D_{\text{KL}}(\pi_{\text{stu}} \parallel \pi_{\text{tea}})$$
  where $L_{\text{RL}}$ is the PPO loss under the same reward $r_{\text{tea}}$ and $\lambda$ decays gradually during training.

#### Table 1: Reward & Penalty Terms
| Tracking Reward Terms | Weight | Penalty Terms | Weight |
| --- | ---: | --- | ---: |
| KeyBody Position Tracking | `2.0` | Feet Contact Penalty | `-5e-4` |
| Joint Position Tracking | `0.6` | Feet Slipping Penalty | `-0.1` |
| Joint Velocity Tracking | `0.2` | Joint Velocities Penalty | `-1e-4` |
| Root Pose Tracking | `0.6` | Action Rate Penalty | `-0.01` |
| Root Velocity Tracking | `1.0` | Feet Air Time | `5.0` |

#### Table 2: Domain Randomization Parameters
| Parameter | Range |
| --- | --- |
| Base Mass (kg) | `[-3, 3]` |
| Friction | `[0.1, 2.0]` |
| Motor Strength | `[0.8, 1.2]` |
| Gravity Change ($\text{m/s}^2$) | `[-0.1, 0.1]` |
| Push Robot Base (m/s) | `[-0.1, 0.1]` |
| Push End-Effector (N) | `[0, 20]` |

End-effector force perturbations (`[0, 20] N`) are critical for contact-rich manipulation (e.g., lifting/holding boxes) where pure position-tracking policies would otherwise jitter or drift.

### Stage 3: Real-World Deployment & Timing Specs (Section 3.3 & 4.3)
- **Capture Rate**: **OptiTrack** MoCap captures whole-body human motion at **`120 Hz`**.
- **Online Retargeting & Policy Rate**: Retargets into humanoid motion at **`50 Hz`**; student policy $\pi_{\text{stu}}$ runs at **`50 Hz`** on an **Nvidia RTX 4090 GPU**, outputting target joint positions to the robot's **`1000 Hz`** low-level PD controller.
- **Measured Teleoperation Delay**: **`~0.9 s`** end-to-end (`~0.7 s` generating tracking goals + `~0.2 s` policy inference, Figure 5).

---

## 3. Embodiment Specs, Real-Robot Claims & Sim-to-Sim Transfer (Section 4)

- **Primary Hardware Platform**: **Unitree G1** (`29` DoF, `1.3 m`). Single unified neural network controller zero-shot deployed on physical Unitree G1 performs:
  - **Whole-body manipulation**: Uprighting a fallen trash can, crouching to lift a box from the ground, carrying a toy from table to human.
  - **Legged manipulation**: Kicking a door open/shut while carrying objects in both hands, kicking a soccer ball, transporting a box with feet.
  - **Locomotion**: Sidestepping, backward walking, crouching under obstacles.
  - **Expressive motion & reachability**: Boxing, Waltz dancing with a human partner, reaching hands nearly to toes (Figure 9a).
- **Cross-Embodiment Transfer**: **Booster T1** evaluated in **IsaacGym -> MuJoCo** sim-to-sim (Figure 4: arm swinging with coordinated whole-body joints, deep crouching, walking).

---

## 4. Quantitative Ablations on 50 Unseen MoCap Clips (Section 4.2 & 4.3)

Evaluated on `50` held-out unseen MoCap test clips:

### Figure 6 (left): Controller Ablation Tracking Errors
| Method | Joint Pos (rad) ↓ | Joint Vel (rad/s) ↓ | KeyBody Pos (m) ↓ | Root Pos (m) ↓ | Root Rot (rad) ↓ | Root Vel (m/s) ↓ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| **`RL+BC` (Ours)** | **0.083** | **0.576** | **0.016** | **0.255** | **0.483** | **0.101** |
| `RL` (single-stage) | 0.090 | 0.602 | 0.019 | ~0.270 | 0.554 | 0.115 |
| `RL+BC` w/o MoCap Data | 0.119 | 0.637 | 0.024 | 0.406 | 0.761 | 0.146 |
| `DAgger` | 0.113 | — | — | 0.439 | 0.889 | — |

*(Note: `DAgger` Joint Vel, KeyBody Pos, and Root Vel labels overlap visually in Figure 6 and are omitted here rather than guessed.)*

### Figure 8 (left): Online Retargeter Sum of Tracking Error Metrics
- **Our Retargeter** (3D joint positions + orientations): **`1.52`** (`w/ MoCap Data`) vs **`2.09`** (`w/o MoCap Data`).
- **Origin Retargeter** (orientations only): **`2.09`** (`w/ MoCap Data`) vs **`2.36`** (`w/o MoCap Data`).

### Figure 8 (right): Position Tracking Errors by Body Part (mm ↓)
| Body Part | `RL+BC` (Ours) | `RL` | `RL+BC` w/o MoCap | `DAgger` |
| --- | ---: | ---: | ---: | ---: |
| **Head** | 14.0 | **13.9** | 22.1 | 18.8 |
| **Elbow** | **11.3** | 13.0 | 15.9 | 16.0 |
| **Knee** | **14.2** | 16.7 | 19.2 | 21.9 |
| **Hand** | **17.6** | 20.6 | 28.5 | 25.0 |
| **Feet** | **23.4** | 26.5 | 33.7 | 35.1 |

Lower-body extremities (especially feet at `23.4 mm`) incur the highest tracking errors due to complex contact dynamics.

---

## 5. Limitations Stated by Authors (Section 4.3 & Section 6)

1. **Lack of Robotic Feedback**: No egocentric vision streamed back to the teleoperator (difficult under visual occlusion) and no tactile feedback during grasping.
2. **Hardware Reliability / Thermal Limits**: Real-world Unitree G1 motors tend to overheat after **`5–10 minutes`** of continuous operation (especially during crouching tasks), requiring cooling breaks between runs.
3. **Dependence on OptiTrack MoCap**: Relies on a stationary, non-portable OptiTrack MoCap arena rather than portable RGB/VR sensing (later addressed in follow-up `TWIST2` PICO streaming referenced in `Roboparty/GMR`).
4. **Teleoperation Latency**: `~0.9 s` end-to-end lag (`0.7 s` goal generation + `0.2 s` policy inference).
