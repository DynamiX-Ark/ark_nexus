---
title: "Source: RP1 White Paper — System Design and Engineering of the RP1 Humanoid Platform (2026-10)"
type: source
status: active
confidence: high
evidence_tier: literature-claim
created: 2026-12-10
updated: 2026-12-10
last_verified: 2026-12-10
verified_at: 2026-12-10
maturity: "hardware-target"
sources_read:
  - "https://roboparty.com/documents/roboto-01?doc=white-paper%2Fintro&lang=en"
  - "https://roboparty.com/documents/roboto-01?doc=tech-report&lang=en"
  - "https://roboparty.com/downloads/rp1/white-paper-20261028-v1/RP1_White_Paper_EN.pdf"
  - "https://roboparty.com/documents/roboto-01?doc=overview%2Fintroduction&lang=en"
  - "https://roboparty.com/documents/roboto-01?doc=hardware%2Fcad&lang=en"
  - "https://roboparty.com/documents/roboto-01?doc=hardware%2Fbom&lang=en"
  - "https://roboparty.com/documents/roboto-01?doc=hardware%2Fbom-7dof&lang=en"
  - "https://roboparty.com/documents/roboto-01?doc=sdk%2Fimu&lang=en"
  - "https://roboparty.com/documents/roboto-01?doc=sdk%2Fmotors&lang=en"
  - "https://roboparty.com/documents/roboto-01?doc=sdk%2Frobot&lang=en"
  - "https://roboparty.com/documents/roboto-01?doc=sdk%2Fros2&lang=en"
  - "https://roboparty.com/documents/roboto-01?doc=sdk%2Fcamera&lang=en"
  - "https://roboparty.com/documents/roboto-01?doc=sdk%2Fhand&lang=en"
  - "https://roboparty.com/documents/roboto-01?doc=training%2Findex&lang=en"
  - "https://roboparty.com/documents/roboto-01?doc=training%2Fexport&lang=en"
  - "https://roboparty.com/documents/roboto-01?doc=deployment%2Findex&lang=en"
  - "https://roboparty.com/documents/roboto-01?doc=examples%2Fcatalog&lang=en"
sources_inaccessible:
  - "https://roboparty.com/docs/roboto-01/white-paper/intro/ (HTTP 308 -> /docs/roboto-01/white-paper/intro -> HTTP 302 -> https://roboparty.com/; legacy /docs/ route replaced by /documents/roboto-01?doc=white-paper%2Fintro&lang=en and RP1_White_Paper_EN.pdf)"
  - "RoboParty internal unpublished references cited in White Paper Appendix D/G ([8] Zhao 2026 SolidWorks-to-URDF doc, [14] unpublished P-BFM/I-BFM materials, [15] unpublished INTACT materials, [21] unpublished RP1 CAD/BOM/PCB/arm-test/reliability_v1 package)"
supersedes: []
superseded_by: null
repo_refs: {}
sources:
  - "../raw/papers/2026-12-10-rp1-white-paper.md"
related_adrs: []
relations:
  applies_to:
    - "../projects/roboparty-hardware-platforms.md"
    - "../embodiments/unitree-g1-and-rp1.md"
  depends_on: []
  uses: []
  validates: []
  contradicts: []
---

# Source: RP1 White Paper — System Design and Engineering of the RP1 Humanoid Platform (2026-10)

Strictly factual single-source episodic card compiled on `2026-12-10` from the complete 58-page **RP1 White Paper** (`RP1_White_Paper_EN.pdf`, RoboParty, October 2026) and its companion `ROBOTO 01` (`roboto-01`) documentation chapters digested in [2026-12-10-rp1-white-paper.md](../raw/papers/2026-12-10-rp1-white-paper.md). No local hardware runs, simulation checks, or implementation source files were inspected (`evidence_tier: literature-claim`; `maturity: hardware-target`).

## Provenance

- **Raw Receipt**: [2026-12-10-rp1-white-paper.md](../raw/papers/2026-12-10-rp1-white-paper.md)
- **Primary Report**: *RP1 White Paper: System Design and Engineering of the RP1 Humanoid Platform* (RoboParty, October 2026, `58` pp., `RP1_White_Paper_EN.pdf`), hosted at `roboparty.com/documents/roboto-01?doc=white-paper%2Fintro&lang=en` (`doc=tech-report&lang=en`), covering `RP1.3` / `RP1.3.4` (`ROBOTO 01`).
- **Route & Internal Access Notes**: Legacy `roboparty.com/docs/roboto-01/white-paper/intro/` redirects (`308` -> `302`) to `https://roboparty.com/`; internal RoboParty engineering artifacts (`[8]`, `[14]`, `[15]`, `[21]` / `reliability_v1`) are unpublished.

## Key Takeaways Extracted

1. **Mechanical Body, Hip Layout & Parallel Ankle**: `RP1.3` (`135 cm`) spans a **`24`-DoF body** (`39.1093 kg` weighed URDF mass; `2x6` leg, `2` waist, `2x5` arm) and a **`28`-DoF body** (`40.7264 kg`; `2x7` arm), rising to `30` active DoF with a `2`-DoF head and `42` active DoF with two `6`-axis RP Hands. Uses `FAR` (`Pitch -> Roll -> Yaw`) hip order with a `61 mm` lowered roll offset, waist roll/yaw (`TBD` in Table 1.7; no waist pitch), `AL6061-T6` / `AL7075` / `Steel` / polymer tiers, and closed-form analytical parallel-ankle kinematics (`Eqs. 5–11`, `0.5`-damped numerical FK, virtual-work torque mapping).
2. **ROMOMO Actuation & Electrical/CAN-FD Architecture**: Selects inner-rotor + two-stage `NGW` planetary modules (`>0.97` single-stage eff; Table 1.6 `5552/6562/8463/10062` up to `160 N*m` peak). Distributes power across `MAIN` (`RBE-MAIN-RK3588S` V1.6.1pro, 6-layer, `RK3588` `8 GB / 32 GB` + `480 MHz` RT MCU) and `BACKHUB` (V2.1, 6-layer, optional `Jetson NX`), `HOTSWAP` (V2.0), `HANDPlusPro` (V1.0), and `MCAP` (V3.1, `10,000 uF` total, `~3.5 J` usable `48->40 V`, `~20 ms` RC soft-start). Runs **`4` CAN-FD segments (`CAN0–CAN3`, `1/5 Mbit/s`)** (`7/7/7/7` or `7/7/5/5` motors), powered by a `13S2P` `46.8 V` `10 Ah` (`~500 Wh`) main pack and `30 V` `8S1P` (`~450 mAh`) backup (`>120 s` swap record), with 3-channel (`wired`, `433 MHz`, `software`) Drive Disable E-stop.
3. **Embedded Control, ROS 2 & Depth Perception**: Packaged `250 Hz` control (`dt=0.004 s`, `50 Hz` policy) vs. `500 Hz` CAN/USB budget (`74 kB/s`, `11.84%` payload-only CAN occupancy; `342 kB/s` = `2.736 Mbit/s` USB). `roboparty_deploy` exposes `RobotInterface`, `imu_py`, `motors_py`, `dexhand_py`, ROS 2 `KeepLast(1)`/`best_effort` topics (`/joy`, `/cmd_vel`, `/action`, `/joint_states`, `/imu`) and `Trigger` services, plus C++ `DepthProvider` / `depth_node` (`50.0 Hz`, `encoder.onnx` `128`-dim -> `/depth_obs`, currently configured for RPO parkour with `D435i`).
4. **Module-Level Endurance & Payload Validation (Section 6)**: Reports `~900 h` aggregate module-bench testing (`~205 h` single-arm, `~251 h` upper-body, `~230 h` single-leg, `~217 h` lower-body; non-continuous): **`120 h` cumulative** unloaded `3 m/s` arm swing without fault; **`8 h` continuous / `>100 h` cumulative** `60 kg` leg squatting (plus `61.94 min` `50 kg` 12-axis thermal trace); and 7-DoF single-arm dynamic loading at `1.5x` ref speed (`11 cm` CoM offset from J7) for **`125.7 min` @ `2.5 kg`**, **`120.0 min` @ `3.5 kg`**, and **`10 min` @ `5.5 kg`** (`0` faults across 7 joints; explicitly **not** a continuous-duty rating or whole-robot MTBF).
5. **Cross-Source Discrepancies Flagged**: Identifies mismatches between the White Paper and `roboparty.com` overview / `ROMOMO` / `roboparty_train` READMEs across control rate (`250 Hz` packaged vs `500 Hz` SVG/budget vs `1 kHz` calc), CAN-FD channel count (`4` vs `5`), battery capacity (`10 Ah ~500 Wh` vs `6 Ah`), limb lengths (`355.038/306.931 mm` sagittal URDF vs `250/300 mm`), `ROMOMO` `8462/8463` & `10062` specs, `Isaac Lab` version (`3.0` vs `2.3.2`), and `RP Hand` transmission (`linkage` vs `worm gear`).

## Wiki Pages Updated

- [Project: RoboParty Hardware Platforms & Robot Stacks](../projects/roboparty-hardware-platforms.md)
