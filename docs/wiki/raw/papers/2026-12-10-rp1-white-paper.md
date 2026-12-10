# Raw Technical Report Digest: RP1 White Paper ("System Design and Engineering of the RP1 Humanoid Platform")

Collected on `2026-12-10` from the complete 58-page English edition of the **RP1 White Paper** (`RP1_White_Paper_EN.pdf`, October 2026) and its companion `ROBOTO 01` (`roboto-01`) documentation portal chapters on `roboparty.com`. No local hardware runs, simulation rollouts, or `.py`/`.cpp`/`.cu`/`.rs` source file inspections were performed (`evidence_tier: literature-claim`).

## 1. Document Metadata & Source Provenance

- **Title**: *RP1 White Paper: System Design and Engineering of the RP1 Humanoid Platform*
- **Author / Publisher**: RoboParty
- **Publication Date / Revision**: October 2026 (`white-paper-20261028-v1/RP1_White_Paper_EN.pdf`, `58` pages; covers `RP1.3` / `RP1.3.4`, internally designated `ROBOTO 01`)
- **Primary URLs Read**:
  - `https://roboparty.com/documents/roboto-01?doc=white-paper%2Fintro&lang=en` (portal entry hosting PDF preview & download)
  - `https://roboparty.com/documents/roboto-01?doc=tech-report&lang=en` (canonical catalog alias for the White Paper)
  - `https://roboparty.com/downloads/rp1/white-paper-20261028-v1/RP1_White_Paper_EN.pdf` (full 58-page PDF)
  - `https://roboparty.com/documents/roboto-01?doc=overview%2Fintroduction&lang=en` (RP1 vs. RP1 Pro overview, compute, battery, control cycle)
  - `https://roboparty.com/documents/roboto-01?doc=hardware%2Fcad&lang=en` (PCB part numbers/revisions, power/data architecture, STEP/CNC)
  - `https://roboparty.com/documents/roboto-01?doc=hardware%2Fbom&lang=en` and `doc=hardware%2Fbom-7dof&lang=en` (5-DoF & 7-DoF BOM manifests)
  - `https://roboparty.com/documents/roboto-01?doc=sdk%2Fimu&lang=en`, `doc=sdk%2Fmotors&lang=en`, `doc=sdk%2Frobot&lang=en`, `doc=sdk%2Fros2&lang=en`, `doc=sdk%2Fcamera&lang=en`, `doc=sdk%2Fhand&lang=en` (device interfaces, ROS 2 topics/services, depth perception pipeline, RP Hand limits)
  - `https://roboparty.com/documents/roboto-01?doc=training%2Findex&lang=en`, `doc=training%2Fexport&lang=en`, `doc=deployment%2Findex&lang=en`, `doc=examples%2Fcatalog&lang=en`
- **Inaccessible / Redirected / Unpublished Surfaces**:
  - `https://roboparty.com/docs/roboto-01/white-paper/intro/` (HTTP `308` -> `/docs/roboto-01/white-paper/intro` -> HTTP `302` -> `https://roboparty.com/`; legacy `/docs/` path no longer serves HTML subchapters directly)
  - Internal unpublished references cited in White Paper Appendix D/G: `[8]` Zhao (2026) SolidWorks-to-URDF internal workflow, `[14]` unpublished P-BFM/I-BFM development materials, `[15]` unpublished INTACT materials, `[21]` unpublished RP1 CAD/BOM/PCB/Gerber/arm-test/reliability package (`reliability_v1` workspace dated `2026-10-17`).

---

## 2. Chapter-by-Chapter White Paper Digest (`RP1_White_Paper_EN.pdf`, 58 pp.)

### Abstract & Introduction (pp. 1–2)
- Covers **RP1.3** (third iteration of RP1 / `ROBOTO 01`), citing Mini Cheetah `[4]` and ToddlerBot `[5]` as engineering workflow context.
- Highlights three engineering contributions: (1) serviceable actuator-based body with separated hip axes and parallel ankles, (2) segmented CAN-FD communication with a common joint-command interface, and (3) integrated model-preparation, motion-learning, and deployment workflow.
- **Scope caveat**: Module-level endurance (`120 h` cumulative unloaded upper-limb swing; `10 min` dynamic single-arm `5.5 kg` operation) does **not** establish whole-robot service life or a continuous payload rating; `PartyOS` remains under development.

### Section 1: Mechanical Structure (pp. 3–24)

#### 1.1–1.2 Configurations & Platform Positioning
- **DoF Configurations (Table 1.1)**:
  - **24-DoF body**: `6` active DoF/leg (`3` hip, `1` knee, `2` ankle) + `2` active waist DoF (`roll`, `yaw`) + `5` active DoF/arm = `24` DoF; weighed URDF mass sum **`39.1093 kg`** (includes structure, actuator modules, electrical components, and wiring).
  - **28-DoF body**: identical `14`-DoF lower/waist base + `7` active DoF/arm (adds `2` wrist orientation axes per arm) = `28` DoF; weighed URDF mass sum **`40.7264 kg`**.
  - **Modular Extensions**: `+2`-DoF head (`30` active DoF) + two `6`-axis RP Hands (`42` active DoF total, excluding passive/coupled finger motion).
- **Platform Positioning**: `135 cm` nominal height (`1.35 m`, Appendix E entry `E21` among `49` humanoids spanning `26.9–190 cm`). Motivates `1.35 m` via $\tau \propto L^4$ geometric scaling (static mass $\propto L^3 \times$ moment arm $\propto L$; rotational inertia $\propto L^5 \times \ddot{\theta} \propto L^{-1}$).

#### 1.3 Human Correspondence & Motion Mapping
- Two-stage retargeting workflow: (1) anatomical mapping of human hips, knees, ankles, shoulders, elbows, and wrists to robot joints, followed by (2) constraint correction for joint limits, ground contact, and self-collision.
- Maps `54`-joint `SMPL-X` human reference onto `30` RP1 actuator modules arranged in `14` functional groups (3 human spine segments map onto one `2`-module torso group).

#### 1.4 Joint Module Selection (`ROMOMO` Series)
- **Actuator Topology (Tables 1.2–1.5)**: Selects **rotary inner-rotor motors + two-stage NGW planetary reducers** (single-stage efficiency `> 0.97`, planetary backlash `10–15 arcmin` in source comparison, ratio near `20`) over linear screw/linkage actuators (`35–70 mm` stroke, $\tau = F r \sin\theta$), harmonic drives (flexspline compliance/fatigue), RV reducers (heavier/costlier), and NW planetaries (larger radial envelope).
- **Table 1.6 — Nominal `ROMOMO` Actuator Specifications on `RP1.3`**:

| Parameter | `5552` | `6562` | `8463` | `10062` |
| --- | ---: | ---: | ---: | ---: |
| Gear ratio | `36:1` | `19.5:1` | `20:1` | `22:1` |
| Rated torque (`N*m`) | `9` | `10` | `20` | `44` |
| Peak torque (`N*m`) | `30` | `35` | `80` | `160` |
| Rated speed (`rpm`) | `130` | `60` | `60` | `80` |
| Max no-load speed (`rpm`) | `160` | `200` | `155` | `156` |
| Outer dia. × height (`mm`) | `55 × 52` | `65 × 62` | `84 × 63` | `100 × 62` |
| Hollow bore dia. (`mm`) | `4.5` | `4.5` | `4.5` | `7.5` |
| Mass (`kg`) | `0.38` | `0.53` | `0.78` | `1.196` |

- **Sizing & T–n Notes**: Industry `1.3–1.4 m` reference envelope (`G1`, `PM01`) gives `120–140 N*m` peak hip/knee torque and `<200 rpm`. Sec 1.6.1 separately lists `5757, 6562, 8462, 10062` covering `25–140 N*m`, noting `T-n` curve operating points of **`75 N*m`** (doubled effective peak torque of the two-motor `6562` parallel ankle), **`67 N*m`** (`8462`), and **`165 N*m`** (`10062`).
- **Mechanical Integration**: Split-clamp mounts with locating grooves permit removal without dismantling adjacent flanges; hollow motor bore routes cables internally. Reports an unmeasured **`5-minute`** module replacement target.

#### 1.5 Joint Axis Layout, Limits & Limb Geometry
- **Table 1.7 — RP1 Joint Range of Motion (ROM, degrees)**:
  - Head/neck: `Pitch +45 / -30 (75)`, `Yaw +30 / -30 (60)`
  - Waist: `Yaw TBD`, `Roll TBD` (no independent waist pitch; forward bending is distributed across hips/knees)
  - Arm (`J1–J7` model order): `J1` Shoulder pitch `+135 / -195 (330)`, `J2` Shoulder roll `+171 / -27 (198)`, `J3` Shoulder yaw `+165 / -165 (330)`, `J4` Elbow `+71 / -91 (162)`, `J5` Wrist roll `+147 / -147 (294)`, `J6` Wrist yaw `+85 / -85 (170)`, `J7` Wrist pitch `+70 / -70 (140)`
  - Leg: `hip_pitch +164 / -164 (328)`, `hip_roll +149 / -42.5 (191.5)`, `hip_yaw +158.5 / -158.5 (317)`, `knee +4 / -162.5 (166.5)`, `ankle_pitch +35 / -45 (80; Fig 1.18/1.19 caption states +45 dorsiflexion / -35 plantarflexion)`, `ankle_roll +15 / -15 (30)`
- **Hip & Limb Geometry**:
  - **Hip Serial Order (Table 1.8)**: `RP1` uses **`FAR` (`Pitch -> Roll -> Yaw`)** with separated joint origins (`61 mm` lowered roll offset in CAD Fig 1.14 to clear space beside hanging arms), rather than `ARF` (`Roll -> Yaw -> Pitch`).
  - **Projected Joint-Origin Spacings**: Left arm CAD sagittal projection (Fig 1.12): `225.816 mm` (shoulder pitch to elbow) and `232.488 mm` (elbow to wrist pitch). Left leg URDF zero-pose sagittal projection (Fig 1.17): **`355.038 mm`** (hip pitch to knee) and **`306.931 mm`** (knee to functional ankle-pitch reference).
  - **Parallel Ankle & Feet (Fig 1.20)**: `RP1.3.4` parallel ankle couples two motors to foot pitch and roll; foot free-body diagram gives reference heights `63.92 mm` (ankle pitch) and `45.00 mm` (ankle roll) with `AL7075` foot plates.

#### 1.6–1.7 DFM/DFA/DFS & CAD-to-URDF Pipeline
- **Material Tiers (Table 1.9)**: `AL6061-T6` (torso/limb frames), `AL7075` (foot plates), `Steel` (joint stops, universal-joint parts), `Engineering polymers` (shells, harness supports, electrical insulation).
- **Serviceability**: Interchangeable wrist end effectors (Fig 1.26), removable head perception module (perception / data-collection / motion-control heads, Figs 1.27–1.28), quick-release shoulder/leg clamps, and patent disclosure for a separable shank-and-ankle fixation method.
- **SolidWorks to URDF (`RP1_description`)**: Groups rigid parts, sets local joint `Z` axis to housing rotation relative to fixed flange, uses physically weighed link masses (noting mass alone does not validate CoM/inertia), and applies two-stage collision mesh simplification (pre-export feature suppression + post-export edge-collapse / QEM decimation while protecting foot edges and joint clearances).

### Section 2: Electrical System (pp. 24–28)

#### 2.1–2.2 Boards, Impedances, Compute & MCAP Storage
- **Dual Power Branches**: Main battery feeds parallel `MAIN` and `BACKHUB` branches; `HOTSWAP` + `BACKHUB` retain critical power during battery swap.
- **Principal Boards (Table 2.1 & `roboto-01?doc=hardware/cad` revisions)**:
  - `MAIN` (`RBE-MAIN-RK3588S`, `YCL.E000278`, rev `V1.6.1pro`, **6 layers**): application computing, motion scheduling, distribution.
  - `BACKHUB` (`RBE_PWR_BACKHUB`, `YCL.E000191`, rev `V2.1`, **6 layers**): rear expansion, USB/GbE, 30 V backup charge/discharge, optional Jetson NX slot.
  - `HOTSWAP` (`RBE-PWR-HOTSWAP`, `YCL.E000268`, rev `V2.0`, **4 layers**): backup power & ideal-diode transfer.
  - `HANDPlusPro` (`RBE-PWR-HANDPlusPro`, `YCL.E000211`, rev `V1.0`, **4 layers**): hand wiring interconnect.
  - `MCAP` (`RBE-PWR-MCAP`, `YCL.E000057`, rev `V3.1`, **2 layers**): local actuator energy storage.
  - `FAN` (`V2.0`), `IMU` (`RBE-SENS-IMU` `V1.0`), `HEAD` (`RBE-PWR-HEAD` `V2.0`), `433TX` (`RBE-COMM-433TX` `V1.0`), `MINGMEI-BC` (`V1.1`), `140WCHG` (`V1.0`), `FPC` (`V1.0` USB 3.0).
- **Target Impedances & Trace Sizing (Table 2.2, IPC-2221)**: `120 Ohm` diff (CAN-FD), `90 Ohm` diff (USB 2.0/3.0), `100 Ohm` diff (ETH1/ETH2 1000BASE-T), `50 Ohm` single-ended (FR4 $\varepsilon_r \approx 4.2$, `0.2 mm` dielectric, `0.3 mm` width, `0.035 mm` Cu $\approx 54\ \Omega$ calc). `20 mil` ext trace $\approx 1.46\text{ A}$, `55 mil` trace $\approx 3.05\text{ A}$ ext / `1.52 A` int (`10 °C` rise).
- **Compute & Perception (Sec 2.2.2)**: **`RK3588`-series host (`8 GB RAM`, `32 GB eMMC`)** on `MAIN` handles `24/28`-axis alignment, IMU/camera alignment, actuator middleware, and segmented CAN commands; extension computers handle heavy vision/point clouds. Body and camera IMUs retain separate extrinsics and time sources.
- **MCAP Storage & Soft-Start (Sec 2.2.3, calculated)**: `5,000 uF` per leg = **`10,000 uF` total** -> `11.5 J` stored at `48 V`, **`~3.5 J` usable** down to `40 V` (`~7 ms` for a `500 W` transient deficit). Unmitigated `48 V / 50 mOhm` inrush = `960 A`; MOSFET-gate RC soft-start (`~198 kOhm` × `100 nF`, $\tau \approx 20\text{ ms}$) limits inrush.

#### 2.3 Bus Segmentation & Interfaces (Table 2.3)
- **4 USB-to-CAN-FD segments (`CAN0–CAN3`, ISO 11898-1)**: Arbitration **`1 Mbit/s`**, data **`5 Mbit/s`** (CAN-FD max `8 Mbit/s`). Motor grouping: **`7/7/7/7`** for `28`-axis; **`7/7/5/5`** for `24`-axis. At `1 kHz` (`8`-B cmd + `8`-B fb), payload rate is `~0.9 Mbit/s` (`7` motors) / `3.6 Mbit/s` (`28` motors).
- **Other Interfaces**: USB 2.0/3.0 (`480 Mbit/s` / `5 Gbit/s`), `ETH1/ETH2` `1000BASE-T` (`1 Gbit/s`), Type-C PD (`140 W` charger), `433 MHz` RF stop, `Wi-Fi 802.11ax` (`AP6275S`, `1,200 Mbit/s` 2T2R), `BT 5.3` (`~2 Mbit/s` LE).

#### 2.4 Hot-Swap Battery & 3-Channel Stop Logic
- **Main Battery**: **`13S2P` ternary-lithium**, `46.8 V` nominal (`54.6 V` charge limit, `39 V` cutoff), **`10 Ah` typical** (`9.8 Ah` min, **`~500 Wh`**), `30 A` continuous (`25 °C`), `80 A` peak `<=1 s`; OCP thresholds `50 A/3 s`, `80 A/1 s`, `140 A/250 ms`.
- **Backup Battery**: **`30 V` (`8S1P` pouch)**, `30.4 V` long-term, `~450 mAh` (`~15 Wh`). Ideal-diode switchover preserves critical supply on swap; target `120 s` at `100 W` (`12,000 J` / `~0.111 Ah` at `30 V` pre-loss); test record reports **`>120 s`**.
- **Stop & Braking Budget**: Wired MCU path + `433 MHz` MCU path + software confirmation -> all assert `Drive Disable`. Illustrative stopping distance at `1.0 m/s`, `2.0 m/s^2` decel: `0.35 m` (`0.1 s` latency) or `0.55 m` (`0.3 s` latency) — calculated, not measured.

### Section 3: Embedded Software (pp. 28–32)
- **3.1 Execution & CAN/USB Budget**:
  - Packaged config: **`250 Hz` control** (`4 ms`) + **`50 Hz` policy** (`20 ms`).
  - Illustrative **`500 Hz`** (`2 ms`) 7-motor CAN-FD budget: 1 × `64 B` batched command + 7 × `12 B` feedback -> `B_CAN = (64 + 7*12)*500 = 74,000 B/s = 74 kB/s`; at `5 Mbit/s`, `T_payload = 102.4 + 7*19.2 = 236.8 us` -> **`11.84%`** payload-only occupancy. USB HS (`76 B` = `12 B` hdr + `64 B` data, incl 1 echo) -> `B_USB = 9*76*500 = 342 kB/s` = **`2.736 Mbit/s`** (`~0.57%` of `480 Mbit/s`). Serial budget: `T_sched + T_queue + T_USB + T_bridge + T_CAN + T_device + T_sw <= T`.
- **3.2 HAL, Armbian BSP & OTA**:
  - HAL layers (Table 3.1): `MotorDriver`, `IMUDriver` (`HIPNUC`, `MCT7123`), `BmsDriver`, `HandDriver`; `CAN/CAN-FD` SocketCAN; `Decouple` parallel-mechanism kinematics; `RobotInterface`.
  - Armbian RT BSP patches `gs_usb` RX resubmission & error counters; targets `RoboPi2`, `RDK X5`, `Orange Pi`, `Radxa`, `NanoPi`. GitHub Actions -> Debian `.deb` -> APT OTA + `robopi-config`.
- **3.3 Logging & Stress Checks**: `robopi-analyze` logs 8 streams (power/BMS, CAN state, kernel, bridge FW, raw USB, CAN frames `.asc`/DBC, inference, thermal) with SHA-256 session archives. Table 3.2 defines script configs (`4 h` CAN stress, `4 h` MIT motor comm stress, `100`-cycle USB hub reset, `vcan`/mock unit checks) — explicitly noted as script defaults, not acceptance proof.

### Section 4: Algorithms (pp. 32–41)
- **4.1 `hhtools` Motion Retargeting (`commit 6e6588c`)**:
  - Combines NVIDIA `SOMA-Retargeter` (`Newton` + `Warp` + CUDA Graph IK for flat-ground mimic) and Amazon `holosoma` (`MuJoCo` + `OSQP` SQP Interaction-Mesh with `2 mm` penetration tolerance, 1-frame MPC horizon, default `0` Laplacian weight for object/terrain).
  - Auto-maps `17` human joints from URDF, calibrates `8` skeleton conventions (`SMPL`, `SMPL-X`, `GVHMR`, `SOMA BVH`, `LAFAN BVH`, `mocap BVH`, `Xsens`, `GLB`) at `1.65 m` normalized height, ingests `12+` datasets (Table 4.2: `AMASS`, `LAFAN1`, `100STYLE`, `SOMA/SEED`, `Motion-X`, `PHUMA`, `GVHMR`, `OMOMO`, `OmniContact`, `holosoma`, `PARC MS`, `MotionDecode` `120 Hz` G1-to-RP1), scores plausibility `/100`, exports CSV (`xyzw` quat) and PKL (`wxyz` quat).
- **4.2 Training Framework (`Isaac Lab 3.0`)**:
  - Supports Manager-based & Direct envs across `PhysX` and `Newton/MJWarp`. Eq. (1) normalizes asymmetric actor/critic histories (`H_t^pi`, `H_t^V`) and bakes normalizer into ONNX export.
  - Upstream `Isaac Lab 3.0-EA` humanoid benchmarks (`8,192` envs, Fig 4.3): `Newton/MJWarp` `2.24x` (Direct) and `2.08x` (Manager) throughput over `PhysX`; at `4,096` envs, `Warp` cuts step time by `22.63%` (Direct) and `29.16%` (Manager) vs Torch.
  - **Four-quadrant torque-speed envelope (Eq. 2, Fig 4.4)** & **PACE CMA-ES sys-ID (Eq. 3)**: fits per-joint added inertia, viscous friction, Coulomb friction, encoder offset `b_j`, and shared discrete delay against fixed-base chirp/sweep data.
- **4.3 Deployment Framework & Parallel Ankle Kinematics**:
  - **Table 4.3 (24-DoF RP1)**: Velocity tracking (`81/frame × 3` `obs_major` -> `243` inputs, `24` outputs); Reference tracking (`1` frame w/ `48` ref pos+vel -> `126` inputs, `24` outputs). Eq. (4) formalizes `obs_major` vs `frame_major`.
  - **Closed-Form Parallel Ankle Solver (Eqs. 5–11, Fig 4.6)**: Exact loop-closure $b_i(q) = R_y(p)(a + R_x(r)(b_{i0} - a))$ and $d_i(\vartheta_i)$ solved analytically via $\vartheta_i = \phi_i \pm \arccos(-C_i^*/\rho_i) - \vartheta_{0i}$ (Eq. 7); velocity Jacobians $J_{m\to q} = G_q^{-1} G_m$ (Eq. 8); virtual-work torque mapping $\tau_m = J_{m\to q}^T \tau_q$ (Eq. 9); damped numerical FK ($\eta = 0.5$, Eq. 10); joint-space PD mapped to motor torque targets $\tau_m^* = J_{m\to q}^T (K_p(q_d - q) + K_d(\dot{q}_d - \dot{q}) + \tau_{\mathrm{ff}})$ (Eq. 11).
- **4.4 Whole-Body Intelligence (WBI)**:
  - Teleoperation via VR or `Noitom Pnlink-FB-G` inertial capture + visual hand mapping (`5 kg` bucket curl demo in Fig 4.8).
  - **Table 4.4 Example Recording (`28`-DoF)**: Left/right stereo egocentric video (`1600 × 1300` each), `28` joint pos/vel/torque, `28` joint targets + `35` whole-body tracking values, `4`-D body quat + `3`-D body/ego gyro & accel, `6` values/hand.

### Section 5: PartyOS (pp. 41–42)
- Summarizes `System0` (partly open-sourced), `System1` (planned intent/primitives), `System2` (LLM+VLA orchestration), and Infrastructure (`hhtools` `~30 s`, `MimicLite` `8 × RTX 4090` `~3 h` / #1 of 15 / `1/420` SONIC cost, `UFO` `45 -> 6 h` across 6 humanoids incl RP1, internal/unpublished interaction BFM `89.3%` vs `1.3%` `[14]`, `gpt-6-astra-real2sim-workflow` `~2 min` vs `3 h`, `LabWeft`).

### Section 6: System Testing — Quantitative Endurance & Payload Metrics (pp. 42–47)
- **Aggregate Bench Hours**: **`~900 h`** summed across 4 module benches (`~205 h` single-arm, `~251 h` upper-body, `~230 h` single-leg, `~217 h` lower-body) — non-continuous, excludes parallel runs, pauses, cooling, maintenance, and prototype swaps.
- **Table 6.1 — Representative Physical Module Records**:

| Validation Item | Test Conditions | Recorded Outcomes |
| --- | --- | --- |
| Periodic upper-limb swing | Unloaded; trajectories from `3 m/s` simulated running; `8 h/session` | **`120 h` cumulative** operation without a recorded fault |
| Repeated leg squatting | **`60 kg` load** (~3× upper-body mass) | **`8 h` continuous** stable operation; **`>100 h` cumulative** |
| Separate leg squat record (Fig 6.3) | **`50 kg` external load** shared by both legs (motion + hold) | **`61.94 min`** 12-axis temperature & bilateral knee feedback record |
| Continuous single-arm dynamic loading (`2.5 kg`) | 7-DoF left arm; payload CoM `11 cm` from J7; `8` task classes; **`1.5×` ref speed** (`2.25×` accel) | **`125.7 min`** continuous; `0` fault codes across 7 analyzed joints |
| Continuous single-arm dynamic loading (`3.5 kg`) | 7-DoF left arm; `4` task classes; `1.5×` ref speed | **`120.0 min`** continuous; `0` fault codes across 7 analyzed joints |
| Short-duration single-arm dynamic loading (`5.5 kg`) | 7-DoF left arm; `4` task classes; `1.5×` ref speed | **`10 min`** short-duration dynamic loading (explicitly **not** a continuous-duty rating) |

- **Evidence Software (`reliability_v1`, Sec 6.4)**: Separates real-time PLC/CAN gateway from offline archiving; local CSV + `SQLite` staging -> chunked resumable upload -> `PostgreSQL` hashes/review/approval versions + read-only raw CSVs + Min/Max viewport decimation vs full-res queries.

### Section 7–8 & Appendices A–G (pp. 48–58)
- **Appendix C (RP Hand)**: `147.54 × 73.53 × 26.35 mm`, `379 ± 10 g`, `11` mechanical / `6` active + `5` coupled DoF, thumb abduction `0–87.5°` / flexion `0–65°`, other fingers `0–72°`, `1°` resolution, `12 V (-10%)` to `48 V (+10%)`, `<=0.1 A` quiescent / `<=2.5 A` max, `<=0.7 s` open/close, 6-pin CAN-FD wrist connector (`1,2=VDC`, `5,6=GND`, `3,4=CANH/CANL`). Flags internal supplier-draft contradiction (**linkage** in prose vs **worm gear** in Table C.1).
- **Appendix E**: Nominal height index (`E01–E49`, `26.9–190 cm`; `RP1` `E21` `135 cm`).

---

## 3. Companion `roboto-01` Portal Specs (Compute, ROS 2, Depth Pipeline, SDK)

Extracted from `https://roboparty.com/documents/roboto-01?doc=...&lang=en`:

- **Compute & Interaction (`overview/introduction`, `hardware/cad`)**:
  - `RP1`: `RK3588 ×1` (`6 TOPS NPU`, `8 GB LPDDR4x`, `32 GB eMMC` + **`480 MHz` real-time MCU** on `RBE-MAIN-RK3588S` V1.6.1pro), speaker, dummy hands, `0` head DoF (`24` active DoF, `~39 kg`, `500 mm` arm).
  - `RP1 Pro`: `RK3588 ×1 + A733`, speaker + mic + MIPI interaction display, monocular RGB, `2`-DoF head + `7`-DoF arms (`30` active DoF, `~41 kg`, `670 mm` arm).
  - Optional: **`Jetson Orin NX 16G`** (PCIe/USB slot on `BACKHUB`), `Intel D435i`, `3D LiDAR` (perception head), stereo RGB (data-collection head).
  - Note: `hardware/cad` states **`5 CANFD channels`** between `RBE-MAIN-RK3588S` and motor drivers (vs. `4` segments `CAN0–CAN3` in White Paper Sec 2.1/2.3), and `overview/introduction` states **`6 Ah` dual-battery (`3 h` run, `1.5 h` charge)** (vs. `13S2P 46.8 V 10 Ah ~500 Wh` in White Paper Sec 2.4.1).
- **Device SDKs (`sdk/imu`, `sdk/motors`, `sdk/robot`, `sdk/hand`)**:
  - `imu_py.IMUDriver` (`HIPNUC` serial/CAN, `wxyz` quat, manual `extrinsic_R`), `motors_py.MotorDriver` (`DM`, `EVO`, `LRO`, `RP`, `XYN`; `NONE/MIT/POS/SPD`; Python `motors_mit_cmd` capped at `8` slots), `robot_py.RobotInterface` (`robot.yaml`, `urdf2motor`, `close_chain_motor_idx`, `apply_action`), `dexhand_py.HandDriver` (`roboparty_dexhand`, Ubuntu `24.04`/Python `3.12` standalone vs Ubuntu `22.04`/Python `3.10`/ROS 2 Humble `/dexhand_{left,right}/cmd` without state/`/joint_states` pub yet).
- **ROS 2 Inference Interfaces (`sdk/ros2`)**:
  - `KeepLast(1)`, `best_effort`, `volatile` QoS; `std_srvs/srv/Trigger` services (`init_motors`, `deinit_motors`, `start_inference`, `stop_inference`, `read_joints`, `read_imu`, `refresh_joints`, `reset_joints`, `set_zeros`, `clear_errors`).
  - Subscriptions: `/joy` (`Joy`), `/cmd_vel` (`Twist`), conditional `perception_obs_topic` (`Float32MultiArray`, e.g. `/depth_obs` for RPO parkour), `/joint_ref_states` (`JointState`). Publications: `/action`, `/joint_states` (`JointState`), `/imu` (`Imu` — orientation & angular_velocity populated, `linear_acceleration` unpopulated).
- **Depth Perception Pipeline (`sdk/camera`)**:
  - C++ `DepthProvider(rclcpp::Node&, Ort::Env&, std::size_t expected_output_size)` + ROS 2 `depth_node` (`Float32MultiArray` + `clear_depth_history` `Trigger`); **no Python camera SDK yet**.
  - Default RPO parkour config: `depth_topic=/camera/camera/depth/image_rect_raw`, `depth_obs_topic=/depth_obs`, `depth_process_hz=50.0`, `use_depth_encoder=true`, `depth_encoder_model_name=encoder.onnx`, `depth_encoder_output_dim=128`; `D435i` launch files included, explicitly noted as RPO parkour pipeline requiring a matching RP1 perception policy before RP1 use.
- **Training/Deployment Readiness (`training/index`, `training/export`, `deployment/index`)**:
  - `roboparty_train@613193a725b5` (`Python 3.11`, `Isaac Sim 5.1.0`, `Isaac Lab 2.3.2`, `RoboLab 1.0.0`, `RSL-RL 3.3.0`) wires `24`-DoF `RP1.3-Flat` (`144` state), `RP1.3-Rough` (`331` state), `RP1.3-BeyondMimic` (`126 -> 24`, anchor `waist_yaw_link`), and `sim2sim_rp1.3[_bm].py` (`frame_major` 3-frame TorchScript vs `obs_major` 3-frame ONNX in `rp1_24dof/default`). `28`-DoF (`rp1/default`, `930`-dim 10-frame `frame_major`) lacks `policy.onnx`, training tasks, and Sim2Sim entry point; `30/42`-DoF pipelines are unavailable.
