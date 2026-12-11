# Non-Normative Architectural Proposal: Agentic RSI (Recursive Self-Improvement) System

> [!IMPORTANT] Non-Normative Architectural Proposal & Evidence Boundary
> - **Status**: **Non-Normative Architectural Proposal** (2026-12-10). Placed in `docs/wiki/outputs/` and explicitly **excluded** from [dashboard.base](../dashboard.base) per [Wiki Schema](../SCHEMA.md).
> - **No ADR / Validation Claim**: This proposal has **not** been promoted to an `Accepted` ADR in [docs/adr/](../../adr/README.md), has **not** passed cross-repo simulation checks in [docs/runs/](../../runs/README.md), and **never** claims physical robot hardware validation.
> - **Evidence Discipline**: Every module referenced below preserves its verified wiki `maturity` and `evidence_tier`:
>   - `shipped-repo` (`code-inspected` / `sim-validated`): local DynamiX Ark checkouts (`Menagerie Lite`, `Motion Studio`, `MimicPortal`, and the governance boundary for unattached `RL Deploy`).
>   - `upstream-fork` (`literature-claim`): shipped RoboParty and academic GitHub repositories not yet reproduced or parity-checked locally (`PartyMimic`, `MimicLite`, `UFO`/`TeCH`, `PredActor`, `I-BFM`, `P-BFM`, `INTACT-JEPA`, `SADL`, `hhtools`, `GMR`, `GVHMR`, `Scene2Sim`, `RoboRAS`, `RoboHome`, `VIStream`, `LabWeft`, `roboparty_mcp`, `roboparty_skills`, `RP1`/`RPO`/`rp_dexhand`, plus external `Kimodo`, `MotionBricks`, and `EgoHumanoid` V1/V2).
>   - `paper/article-only`: `From Hitter to Player` (`arXiv:2610.14067v1`), `RP_VLA / SNAP-RL`, and `Motion Control Know-How`.
>   - `third-party-dataset`: the `48`-entry Ark Nexus / `47`-entry `Party_OS` catalog (`15` Motion Control, `19` Manipulation, `14` Agentic/EQA/VLN/3D Scene) and project Hugging Face releases.
>   - `roadmap-only`: Party OS Direction 5 (`Agentic RSI System`), Direction 4 autonomy (`PartyDojo`, `EQA & Task Planner`, `Agent VLN`, `Embodied Memory`), Direction 3 humanoid `VLA / WAM`, `GPC`/`SMP`, `MimicAll`, and Party OS's unlinked `Ego Humanoid` placeholder.

---

## Executive Summary

This proposal specifies an **Agentic Recursive Self-Improvement (RSI) System** uniting RoboParty's shipped **Party OS** ecosystem and DynamiX Ark's local **`Menagerie Lite -> Motion Studio -> MimicPortal -> RL Deploy`** pipeline—targeting **Dobot Lumo** (`29`-DoF fixed-head and `43`-DoF `Dex3-1` variants) alongside **Unitree G1** (`29`-DoF) and **RoboParty RP1 / RP1 Pro** (`24/28/30/42`-DoF) reference platforms.

Rather than treating **Agentic RSI** (DynamiX Ark Direction 5) as a fifth linear runtime layer stacked above System 2, this architecture defines it as a **strictly gated, multi-timescale meta-loop wrapping all three runtime control systems (`System 0`, `System 1`, `System 2`), the `Hardware Foundation`, and `Party Infra`**. Real-time humanoid execution remains deterministic and weight-frozen at `50–500 Hz`; recursive improvement occurs asynchronously across simulation, Real2Sim2Real calibration, retargeting curation, skill distillation, and proposer-vs-verifier evidence auditing—gated by immutable [RL Deploy](../projects/simulation-and-deployment.md) sim-to-sim parity checks, [LabWeft](../projects/roboparty-agent-infra.md)-style reproducibility audits, license firewalls, and capability-tiered human authorization.

---

## 1. 3-System Runtime Stack vs. 5-Direction Milestone Roadmap

Per [Party OS Architectural Taxonomy & DynamiX Ark Roadmap Map](../concepts/party-os-map.md), [Centroid Overview](../overview.md), and [roadmap/README.md](../../../roadmap/README.md), DynamiX Ark separates **where code executes at runtime** (the 3-system control hierarchy + cross-cutting shared infra) from **how capabilities mature over time** (the 5-direction milestone roadmap).

### 1.1 Runtime Control Stack vs. 5-Direction Roadmap Mapping

| Runtime Division | Timescale & Runtime Role | Mapped Roadmap Direction(s) | Current Verified Reality (`2026-12-10`) |
| --- | --- | --- | --- |
| **Hardware Foundation** | Physical plant, actuators, sensors, canonical MJCF/URDF (`200–1,000 Hz` bus/firmware) | Baseline beneath Directions 1–5 | `shipped-repo` [Menagerie Lite](../projects/menagerie-lite.md) (`menagerie_lite@1ff2506`, MuJoCo `3.11.0`, [Lumo 29-DoF](../embodiments/lumo-29dof.md)); `upstream-fork` [RP1 / RPO / RP Hand](../projects/roboparty-hardware-platforms.md) (`24`-DoF RP1 wired end-to-end; `5`-way spec drift); spec-only `ROMOMO`. |
| **[System 0: Physical Control](../concepts/system-0-physical-control.md)** | Whole-body stabilization, tracking, BFMs, terrain perception, object contact (`50 Hz` policy / `200 Hz` sim / `250–500 Hz` RP1 low-level) | **Dir. 1: Motion Control Infra** + **Dir. 2: Interaction & Perception Infra** | `sim-validated` [MimicPortal](../projects/mimic-portal.md) (`mimic_portal@5dfda1d`, `DobotMimic` `64.4 mm` Lumo link RMSE, `Stable DobotMimic` `100–1,000 N` pushes); `upstream-fork` [PartyMimic](../projects/party-mimic.md), [MimicLite](../projects/mimic-lite.md), [UFO & TeCH](../projects/ufo-bfm.md), [PredActor](../projects/predactor.md), [I-BFM](../projects/i-bfm.md), [P-BFM](../projects/p-bfm.md); `paper-only` [From Hitter to Player](../sources/paper-hitter-to-player.md). |
| **[System 1: Reusable Skills](../concepts/system-1-reusable-skills.md)** | Aligned skill latents, world-action operators, composable primitives, `VLA / WAM` (`10–50 Hz`) | **Dir. 3: Whole-Body Manipulation Infra** | **Capability gap on humanoids**: [INTACT-JEPA](../projects/intact-jepa.md) and [SADL](../projects/sadl.md) ship `upstream-fork` code on 2D/tabletop & fixed-arm `ClickBell` only (**zero humanoid runs**); `RP_VLA / SNAP-RL` is `article-only`; `GPC`, `SMP`, and humanoid `VLA / WAM` are `roadmap-only`. Today bypassed via **`S2 -> S0`**. |
| **[System 2: Task Intelligence](../concepts/system-2-task-intelligence.md)** | Embodied memory, multi-task replanning, spatial semantics & `Agent VLN` (`~0.1–2 Hz`) | **Dir. 4: Agentic Humanoid** | `roadmap-only` autonomous core (`PartyDojo`, `EQA & Task Planner`, `Agent VLN`, `Embodied Memory`); `upstream-fork` [VIStream](../projects/vistream.md) (`core/` source-only, `~1.55 Hz` on H20, non-real-time) and `roboparty_mcp`/`roboparty_skills` operator scaffolding. |
| **[Party Infra](../concepts/party-infra.md)** | Cross-cutting data, retargeting, `Real2Sim2Real`, deploy parity, Know-How, `Agent RSI` | Cross-cuts **Dirs. 1–4** + **Dir. 5: Agent RSI System** | `shipped-repo` [Motion Studio](../projects/motion-studio.md) (`83fbe0f`), unattached [RL Deploy](../projects/simulation-and-deployment.md) boundary, [Humanoid Control Know-How](../concepts/humanoid-control-know-how.md); `upstream-fork` [hhtools/GMR/GVHMR](../projects/hhtools-and-retargeting.md), [RoboHome & Scene2Sim](../projects/robohome-and-scene2sim.md), [RoboRAS](../projects/roboras.md), [LabWeft](../projects/roboparty-agent-infra.md); external [Kimodo](../sources/paper-kimodo.md), [MotionBricks](../sources/paper-motionbricks.md), [EgoHumanoid V1/V2](../sources/paper-egohumanoid.md); `roadmap-only` `Agent RSI`. |

### 1.2 Why Agentic RSI Is a Meta-Loop Wrapping All Three Systems (Not a 5th Linear Layer)

Modeling **Direction 5 (`Agent RSI System`)** as a 5th linear runtime layer above System 2 fails for three concrete engineering reasons:

1. **Non-local failure causes across layers**: A humanoid fall during box manipulation can stem from actuator inertia omission in `Menagerie Lite` (`J_arm` mismatch), a `~30°` retargeting discontinuity in `Motion Studio` / `GMR` (`Dance 5` waist jump), `action_scale` skew at the `MimicPortal -> RL Deploy` boundary, representation collapse in a System 1 `JEPA` encoder (`f_H -> 0.03`), or `VIStream` metric-scale rejection (`~1.55 Hz` staleness) in System 2. A linear layer above `S2` can only re-prompt `S2`; it cannot recalibrate `S0` physics, re-curate `MotionArrays`, or retrain `S1` operators.
2. **Hard real-time determinism at `50–500 Hz`**: Placing self-modifying code, world-model fitting, or agent reasoning inside the `2–20 ms` `S0` execution path violates deterministic CAN-FD/PD timing (`200 Hz` MuJoCo, `250/500 Hz` RP1, `16.8 ms` `PredActor` p50 on Orin NX) and creates unverified physical safety hazards.
3. **Verification requires out-of-loop separation**: In `Plan -> Execute -> Verify`, the agent proposing a change (reward weight, DR bound, retargeting filter, or skill composition) cannot share the live runtime trust domain with the verifier executing [RL Deploy](../projects/simulation-and-deployment.md) parity gates and [LabWeft](../projects/roboparty-agent-infra.md) evidence audits.

Accordingly, **Agentic RSI wraps `S2`, `S1`, `S0`, `Hardware`, and `Party Infra` as a closed, multi-timescale improvement plane**:

```mermaid
flowchart TB
    subgraph META["Outer Meta-Loop: Agentic RSI (Days - Weeks | Tier 0-2 Auto, Tier 3 Human-Gated)"]
        direction LR
        PLAN["Plan (Proposer Agents): curricula, DR bounds, retarget configs, S1/S2 hypotheses"]
        EXEC["Execute (Sandboxed Training & Sim): Motion Studio, MimicPortal, INTACT+SADL, Scene2Sim"]
        VER["Verify (Immutable Verifier Plane): LabWeft audit, Menagerie check, RL Deploy Gate 1 & 2"]
        PROM["Promote (Gated Governance): docs/runs/ evidence -> Proposed docs/adr/ -> Human Merge"]
        PLAN --> EXEC --> VER --> PROM
        PROM -.->|"Failure attribution & priors"| PLAN
    end

    subgraph MED["Medium Flywheel: Real2Sim2Real & Skill Distillation (Hours - Days)"]
        direction LR
        R2S["Real2Sim & SysID: Scene2Sim (ras/scene-package/1) + RoboRAS Godambe/SAEP"]
        DATA["Data & Retargeting: Motion Studio (UMR/hhtools/GMR) + Kimodo/MotionBricks/EgoHumanoid"]
        TRAIN["Retrain & Distill: S0 (MimicPortal BPTT / BFMs) + S1 (INTACT+SADL)"]
        GATE["Mandatory Parity Gate: RL Deploy Sim-to-Sim & 110-Clip / Push Suite"]
        R2S --> DATA --> TRAIN --> GATE
    end

    subgraph RT["Runtime Stack & Inner Telemetry Loop (50-500 Hz | Weight-Frozen)"]
        direction TB
        S2["System 2: Task Intelligence (0.1-2 Hz) - VIStream / EQA / VLN / MCP"]
        S1["System 1: Reusable Skills (10-50 Hz) - Bootstrapped INTACT+SADL / VLA (Current Gap)"]
        S0["System 0: Physical Control (50 Hz) - MimicPortal / UFO / P-BFM / I-BFM / PredActor"]
        HW["Hardware Foundation (200-500 Hz) - Lumo / G1 / RP1 / RPO + Watchdogs & E-Stop"]
        S2 -->|"Target: S1 intent"| S1
        S1 -->|"Target: sparse5 / z"| S0
        S2 -.->|"Current S2 -> S0 bypass"| S0
        S0 -->|"q_target / PD / CAN-FD"| HW
        HW -->|"Proprio, load_est, fault, D435i, IMU"| S0
        S0 -->|"Tracking err, contact/fall flags"| S1
        S1 -->|"Skill outcome & collapse stats"| S2
    end

    HW -->|"Flight-recorder telemetry & ChArUco captures"| R2S
    GATE -->|"Signed ONNX + YAML + SHA-256 (Tier 3 human lease for HW)"| S0
    PROM -.->|"Approved S1/S2 weights & ADRs"| S1
    PROM -.->|"Approved S2 planners & skills"| S2
    RT -.->|"Telemetry & anomaly traces"| VER
    MED -.->|"Run artifacts & metrics"| VER
```

---

## 2. Shipped Reality vs. Missing Interfaces (Layer-by-Layer Contract Table)

Every proposed RSI flywheel must plug into **actual verified artifacts** and explicitly engineer around **documented missing contracts and discrepancies** rather than assuming seamless integration.

### 2.1 System 0: Physical Control Contracts

| Module | Maturity & Evidence Tier | Shipped Interface / Measured Baseline | Exact Missing Contracts & Cross-Repo Gaps |
| --- | --- | --- | --- |
| **[MimicPortal](../projects/mimic-portal.md)** (`DobotMimic` / `Stable DobotMimic`) | `shipped-repo` / `sim-validated` (`mimic_portal@5dfda1d`) | `MotionArrays` (`50 Hz`, `wxyz`, MJCF `joint_names`); raw-input `DeployBlink` (`proprio [H*93]`, `root_quat_hist [H*8]`, `ref_joint_pos [(K+2)*29]`, `ref_root [(K+2)*7]`) & `DeploySparse5` (`ref_kp [(W+1)*6*7]`) ONNX + `.yaml`; `64.4 mm` Lumo link RMSE (`95/110`), `100–1,000 N` push recovery. | `../dobot-ws/rl_deploy` unattached at baseline ([Mimic Portal -> RL Deploy](../handoffs/mimic-portal-to-rl-deploy.md)); YAML-vs-hardcoded `kp`/`kd`/`action_scale` split unverified; `lumo_with_hands.xml` (`43`-DoF `Dex3-1`) policy training not yet wired; zero Lumo hardware validation. |
| **[PartyMimic](../projects/party-mimic.md)** | `upstream-fork` / `literature-claim` (`Roboparty/PartyMimic`, MIT) | `BPTT` (`28–43 min` 1x4090); `sparse5` `50 Hz` ZMQ (`Qwen3.6` VLM `14/20` pick-and-place); `load_est[3]` (`friction/50 N`, `squeeze/50 N`, `slip m/s`) on `rp1_dh116s`; `38.4 / 37.4 mm` G1 5-set mean. | Requires external `sim2real.patch`; missing on `roboparty.com`; no native Lumo config upstream (`MimicPortal` added `DobotMimic` downstream). |
| **[MimicLite](../projects/mimic-lite.md)** | `upstream-fork` / `literature-claim` (`Roboparty/MimicLite`, `GPL-3.0`) | `PPO` / `PPO-ROA` (`0.08 s` lookahead, `0.4 m` root-drift truncation); `any4hdmi` `qpos[T,nq]` `.npz`; `sim2real` (`boltrt` C++) `MotionDecode` `26.68 mm` `Loc/Man` (`57.1 mm` 5-set mean). | 4-repo split & SSH `.gitmodules` drift; no Lumo support; `A3` ONNX sim2real unverified; `BONES-SEED` external; `GPL-3.0` prevents direct linking into proprietary runtimes. |
| **[UFO & TeCH](../projects/ufo-bfm.md)** | `upstream-fork` / `literature-claim` (`Roboparty/UFO`, `CC BY-NC 4.0`) | `FB-CPR-Aux` (`256-D` `z`, `tracking`/`goal`/`reward` zero-shot modes) + contrastive `--agent tech` (`D=256`); `0.95/0.05` fixed-ratio mixing; `G1` `FB` ONNX + ZMQ deploy branch. | `UFO/deploy` rejects `oldest-first` history (`RP1` deploy split into `roboparty_deploy`); missing `rp1_24dof/ufo` ONNX/latents; `RP1` `TeCH` never hardware-tested; `RPO` `TeCH` unvalidated; no Lumo port; **non-commercial license**. |
| **[I-BFM](../projects/i-bfm.md)** | `upstream-fork` / `literature-claim` (`Roboparty/I-BFM-Code`, `CC BY-NC 4.0`) | `LOGO` spherical tangent-plane `FB` (`256-D`, `r=16`); `94.3%` Carry / `75.0%` Push / `70.0%` Kick sim SR; `deploy/g1_carry_box_166m/` (`1,252 -> 29` ONNX). | **Requires external LuMo MoCap** (`LusterFrameStruct_pb2.py` unbundled); Push/Kick/RP1 real-robot deploy unshipped; RP1 `.pkl` caches (`1.17 GB`) unbundled; no Lumo port; **non-commercial license**. |
| **[P-BFM](../projects/p-bfm.md)** | `upstream-fork` / `literature-claim` (`Roboparty/P-BFM`, `CC BY-NC 4.0`) | `D435i` depth `8x18x32` (`G1`) / `8x18x36` (`RP1`) + `ERI` heading/velocity conditioning; `61.4%` unseen `RR@5s`, `0.13 rad` joint error. | **No local CLI weights** (must train `192M` steps on `8` GPUs from scratch); **real-robot joint controller excluded**; `RP1` only `2,048`-step smoke-tested; no Lumo port; **non-commercial license**. |
| **[PredActor](../projects/predactor.md)** | `upstream-fork` / `literature-claim` (`Roboparty/PredActor`, MIT) | `2`-step `NS-DDIM` + `CFG`/`WBG` (`96-D x 4` obs -> `29-D` PD target); **`16.790 ms` p50 (`19.383 ms` p95) on Jetson Orin NX** (`593/600 <= 20 ms`); no external MoCap. | **Unitree G1 only** (explicitly untested on `RP1`, no Lumo); **`DAgger` unshipped**; limited to `152` ACCAD motions; weak on sustained multi-contact skills. |
| **From Hitter to Player** | `paper-only` (`arXiv:2610.14067v1`) | 3-stage G1 table tennis (`[512,256,128]` ELU motor + `[256,256,128]` 9-region strategic PPO, `99.2%` legal sim). | Zero public code (`"Code Soon"`); omits numeric PD gains/action scales; external ball tracker & MoCap; paper (`3` games) vs website (`4` games) & `RP1/README.md` attribution drift. |

### 2.2 System 1: Bootstrapping the Humanoid Capability Gap

| Module / Track | Maturity & Evidence Tier | Current Scope & Benchmark | Exact Missing Bridge to Humanoid RSI |
| --- | --- | --- | --- |
| **[INTACT-JEPA](../projects/intact-jepa.md)** | `upstream-fork` / `literature-claim` (`zju3dv/INTACT-JEPA`, MIT vs frozen `Roboparty/INTACT-JEPA` `v1`) | Isomorphic 4-slot action operator $G_\eta$ (`3.9–4.8 ms` Direct inference vs `~1.5 s` CEM); `95.61%` on 4 2D/tabletop LeWM tasks + `24/40` fixed-arm Piper `ClickBell`. | **Zero humanoid runs** (`Lumo`/`G1`/`RP1`); RGB-only `ViT-Tiny/14` lacks proprioceptive/depth/contact conditioning; `Roboparty` `v1` fork diverged with no common ancestor; Piper `ClickBell` scripts & some HF `config.json` files unshipped. |
| **[SADL](../projects/sadl.md)** | `upstream-fork` / `literature-claim` (`zju3dv/SADL`, MIT; `Roboparty` `behind=1`) | Capacity anti-collapse loss ($F_{\mathrm{exc}}, F_{\mathrm{tr}}, F_{\mathrm{reg}}$); cuts 10-seed collapse `50% -> 0%`, raises `erank(H)` `3.4–6.4x` with zero inference overhead. | **Zero humanoid runs**; SSL/classification training code unshipped; `docs/TRAINING.md` vs paper Table 7 `SIGReg` weight mismatch (`0.015` vs `0.03`). |
| **`RP_VLA / SNAP-RL`** | `article-only` ([VIStream](../projects/vistream.md) cross-ref) | ICRA 2026 AgiBot World Challenge (`2nd` overall, `1st` restocking/sorting), bimanual VLA + GP latent noise guidance. | No public repository, weights, or humanoid locomotion coupling. |
| **`GPC`, `SMP`, `VLA / WAM`** | `roadmap-only` ([Research Tracks](../projects/humanoid-research-tracks.md)) | Target compositional skill primitives & whole-body visuomotor policies (`GPC`/`SMP` are Ark Nexus-only names, `404` on `lab.roboparty.com`). | No code, schema, or local benchmark anywhere in Ark Nexus or Party OS. |
| **[MotionBricks](../sources/paper-motionbricks.md)** *(External)* | `upstream-fork` / `literature-claim` (`NVlabs/motionbricks`, `arXiv:2604.24833`) | `23.5M` VQ-VAE + `50M` Root + `150M` Pose; **`2 ms` RTX 5090 / `5 ms` Jetson Orin** (`10 Hz` lazy replanning); `Smart Locomotion` & `Smart Object` keyframes driving `SONIC` on G1. | Absent from official Party OS; real-world robot lacks privileged UE5 object/terrain geometry (disabling `Smart Object`); planner lacks self-collision/hardware limits; lacks finger/object data (`350k` / `BONES-SEED` body-only). |
| **[EgoHumanoid V1 / V2](../sources/paper-egohumanoid.md)** *(External)* | `upstream-fork` / `literature-claim` (`OpenDriveLab`, `arXiv:2602.10106`, `arXiv:2609.37181`) | **V1**: `18-D` @ `20 Hz` decoupled $\pi_{0.5}$ co-training (`31% -> 82%` unseen). **V2**: `H -> H+K -> H+K+D_s` alignment into frozen `SONIC` `64-D` tokens (`51.67%` zero-shot at `76.36%` lower labor). | **Not linked to Party OS `roadmap-only` `Ego Humanoid`**; **V2 `1.49 s/frame` offline alignment bottleneck** (`345,080`-pair MLP surrogate); residual alignment instability; task-specific checkpoints; G1+Dex3/Revo2 only (no Lumo/RP1). |

**How the RSI Loop Bootstraps System 1 Out of Today's `S2 -> S0` Bypass**:
1. **Standardize the `S1 -> S0` Skill-Command Interface**: Unify [MimicPortal](../projects/mimic-portal.md)'s `DeploySparse5` (`ref_kp` `6x7` + `--kp_skip`) and `UFO`/`I-BFM`/`P-BFM`'s `256-D` hypersphere `z` + `LOGO` tangent-plane increments into a single versioned `S0CommandChunk` contract (`50 Hz` reference horizon, `0.20–0.40 s` lookahead) with a `10 Hz` async `MotionBricks`-style keyframe/latent producer slot.
2. **Port `INTACT-JEPA` + `SADL` to Humanoid Multimodal Latents**: Replace `224x224` RGB-only `ViT-Tiny/14` with a multimodal encoder fusing onboard depth/RGB (`D435i`), humanoid proprioception ($q - q_0, \dot{q}, \omega_{\mathrm{root}}, g$), and `S0` state/latent history, regularized by `SADL` (`F_exc`, `F_tr`, `F_reg`, $\lambda_S = 0.01$) across `4+` GPU-synchronized batches to prevent null-space collapse. Train `INTACT`'s 4-slot operator $G_\eta$ to predict **`S0CommandChunk`s** (never raw joint torques), preserving `S0` balance and impact compliance.
3. **Amortize `EgoHumanoid-V2` Alignment Offline**: In Timescale 2 (offline), replace `EgoHumanoid-V2`'s `1.49 s/frame` per-trajectory optimization bottleneck by batch-distilling a fast `MimicPortal` dynamics-response surrogate over `Motion Studio` (`UMR`/`hhtools`/`GMR`) + `Kimodo`/`MotionBricks` synthetic rollouts, outputting dynamically feasible `(egocentric_obs, S0CommandChunk)` pairs to train System 1 without human teleop bottlenecks.

### 2.3 System 2: Task Intelligence & Spatial Contracts

| Module / Corpus | Maturity & Evidence Tier | Shipped / Available Interface | Exact Missing Contracts for Closed-Loop RSI |
| --- | --- | --- | --- |
| **[VIStream](../projects/vistream.md)** | `upstream-fork` / `literature-claim` (`CN-MingZheLiu/vistream`, `core/` source-only) | Persistent metric scale `g_0 = 1/s_0` fusing `LingBot-Map` + `ORB-SLAM3` (`0.7274 m` ATE EuRoC+TUM-VI); explicit component-wise motion admission (`<=8 rad/s`, `<=5 s^-1`). | **`~1.55 Hz` (`1.527–1.557` outputs/s) on H20**—cannot run inside `20–50 Hz` control; checkpoints, datasets, and compiled CUDA/native bins excluded; `license: null` ambiguity. |
| **[roboparty_mcp & roboparty_skills](../projects/roboparty-agent-infra.md)** | `upstream-fork` / `literature-claim` (`GPL-3.0-only`) | `43` `SKILL.md` playbooks + stdio MCP (`docs_*`, `control_*` via `rp_server` v2 `readonly: true` default, advisory `system1_laya_analyze` `~1.7 GB` ONNX). | Targets `RP1`/`RPO` only (no Lumo / `RL Deploy` adapter); operator scaffolding only—no closed-loop `PartyDojo` replanning or episodic memory. |
| **`PartyDojo`, `EQA`, `Agent VLN`, `Embodied Memory`** | `roadmap-only` ([System 2](../concepts/system-2-task-intelligence.md)) | `14` external `third-party-dataset` benchmarks (`ALFRED`, `EgoPlan-Bench`, `RoboVQA`, `ShareRobot`, `EmbodiedBench`, `EQA`, `OpenEQA`, `R2R`, `RxR`, `VLN-CE`, `HM3D`, `ScanNet`, `ScanQA`, `SQA3D`). | Zero evaluation harness wired in Ark Nexus or Party OS; no structured **failure-attribution schema** separating spatial drift (`VIStream`), semantic plan failure (`S2`), skill failure (`S1`), and contact/tracking slip (`S0`). |

### 2.4 Shared Infrastructure & Verification Contracts

| Module | Maturity & Evidence Tier | Shipped Interface / Capability | Exact Missing Contracts & Gaps |
| --- | --- | --- | --- |
| **[Menagerie Lite](../projects/menagerie-lite.md)** | `shipped-repo` / `code-inspected` (`1ff2506`) | MuJoCo `3.11.0`; `lumo.xml` -> `lumo_mjlab.xml` (`nq=36, nv=35, nu=0`) & `lumo.urdf`; `lumo_with_hands.xml` (`43` DoF); `unitree_g1`, `realsense_d435i`; `mj_fullM` `< 1e-9` & `--check` CI. | `RP1`/`RPO` canonical variants absent from `catalog.py`; cross-repo consumer sync (`MimicPortal`, `Motion Studio`, `RL Deploy`) not automatically gated on commit SHA parity. |
| **[Motion Studio](../projects/motion-studio.md)** & **[hhtools / GMR / GVHMR](../projects/hhtools-and-retargeting.md)** | `shipped-repo` (`83fbe0f`) + `upstream-fork` (`hhtools`, `GMR`, `GVHMR`) | `Motion Studio` (`UMR`, pinned `hhtools` `c998001`, `ProtoMotions/pyroki`, `hiphi2smplx`); separate upstream `Roboparty/GMR` (2-stage Mink IK, `60–70 FPS` 7960X) & `hhtools` (`Apache-2.0`, `FRAX`/`Newton IK`/`Interaction-Mesh`, WebUI `S_phy` scoring). | Canonical `.npz` schema & metadata sidecar (`wxyz` vs `hhtools` CSV `xyzw`, MJCF `joint_names`, `src_fps`, `~30°` jump filter placement) unstandardized ([Motion Studio -> Mimic Portal](../handoffs/motion-studio-to-mimic-portal.md)); `GMR` not yet integrated into `Motion Studio`, `Dance 5` `51%` waist-jump & `Walk 2` `64%` start-frame sensitivity; `TWIST` `~0.9 s` lag & `5–10 min` overheating; `hhtools` `FRAX` doc drift. |
| **External Motion Gen (`Kimodo`, `MotionBricks`) & [47/48 Corpora](../datasets/humanoid-motion-and-manipulation-corpora.md)** | `upstream-fork` / `literature-claim` + `third-party-dataset` | [Kimodo](../sources/paper-kimodo.md) (`nv-tlabs/kimodo`, `Apache-2.0`, `282M`, `2–5 s` RTX 3090, G1 checkpoints); [MotionBricks](../sources/paper-motionbricks.md) (`5 ms` Orin); `48` Ark Nexus datasets (`15` Motion + `19` Manip + `14` Agent) & `154k -> 11.2k` Lumo funnel. | **Both `Kimodo` & `MotionBricks` are external** (absent from official Party OS; `lab.roboparty.com` `404`; no local Ark Nexus code); Party OS `Ego Humanoid` is an unlinked `roadmap-only` placeholder; `47` (`Party_OS`) vs `48` (`+ HiPHI` in Ark Nexus) vs `12` (`hhtools`) parity gap + `GVHMR` tool listed inside dataset table. |
| **[Scene2Sim](../projects/robohome-and-scene2sim.md)** | `upstream-fork` / `literature-claim` (`Roboparty/Scene2Sim`) | 7-modality ingest -> PBR + `CoACD` + MuJoCo settle check -> metric Z-up `ras/scene-package/1` + Digital Cousins (`5/5` Mip-NeRF 360 static pass, `0.00–2.70 mm` settle). | Inferred mass/friction/PBR priors are `assumed` (`KNOWN_LIMITATIONS.md`), not dynamic sys-ID; `MIT` (`LICENSE`) vs `Apache-2.0` (README) license mismatch; unwired to `Menagerie Lite`/`MimicPortal`. |
| **[RoboRAS](../projects/roboras.md)** | `upstream-fork` / `literature-claim` (`Roboparty/RoboRAS`, **Noncommercial**) | Command-decoupled MAP + Godambe sandwich covariance + `SAEP` `16-D` DR (`140 -> 22` on RP1, `95.2%` var, `1.03 mrad` tracking, `93.3%` held-out coverage). | Raw captures/`s2r_artifact_rp1.npz` unbundled; closed-loop `88%` manipulation tested on Piper only (not RP1/Lumo); no Lumo calibration module; **Noncommercial license**. |
| **[RoboHome](../projects/robohome-and-scene2sim.md)** | `upstream-fork` / `literature-claim` (`Roboparty/RoboHome`, **Noncommercial**) | Whole-home scene-gen CLI (`91.7%` saved, `99.1%` geom val, `5` demo floorplans). | `120K+` furniture pool, RPLAN floorplans, `20K+/60K+` HF dataset (`Coming soon`), and trajectory-execution pipeline unshipped; default $r_b=0.175\text{ m}$ traversal radius smaller than G1/RP1 footprints. |
| **[RL Deploy](../projects/simulation-and-deployment.md)** & **[docs/runs/](../../runs/README.md)** | `shipped-repo` boundary / `code-inspected` | Defined Gate 1 (deployment-only sim-to-sim parity) & Gate 2 (end-to-end sim check); versioned provenance schema (`TEMPLATE.md`). | `../dobot-ws/rl_deploy` unattached at baseline; numeric comparison tolerances (`max joint command delta`, obs history tolerance) undefined; manual markdown `docs/runs/` creation without automated CI emitter. |
| **[LabWeft](../projects/roboparty-agent-infra.md)** | `upstream-fork` / `literature-claim` (`Roboparty/LabWeft`, MIT) | Read-only `trace`, `verify-map` (`path:line` numeric verification + `mean ± SD` recompute), `audit` (copied replicates, truncated runs, seed mismatches); `88.9%` CORE-Bench Easy. | Built-in parsers cover JSON/TOML/CSV only (`LIMITATIONS.md`): lacks Hydra resolved-config, TensorBoard, W&B, and `docs/runs/` adapters; does **not** prove RNG independence or causal validity. |

### 2.5 Hardware Foundation & Embodiment Contracts

| Platform / Subsystem | Maturity & Evidence Tier | Verified Physical & Model Interface | Exact Missing Contracts & Spec Drift |
| --- | --- | --- | --- |
| **[Dobot Lumo](../embodiments/lumo-29dof.md)** (`29` / `43` DoF) | `hardware-target` / `code-inspected` (`menagerie_lite@1ff2506`, `mimic_portal@5dfda1d`) | `lumo.xml` (`29` servos `kp=500`) -> derived `lumo_mjlab.xml` (`nq=36, nv=35, nu=0`) + BeyondMimic `10 Hz` / $\zeta=2.0$ armature-scaled PD (`8513-22`/`5016-25`/`3907-36`); `lumo_with_hands.xml` (`43`-DoF `Dex3-1`); `159.5 mm` wrist-palm offset. | Gallery `lumo.xml` vs `lumo_mjlab.xml` actuator mismatch; `43`-DoF `Dex3-1` policy training unwired; zero Lumo physical hardware validation (`rl_deploy` unattached). |
| **[Unitree G1](../embodiments/unitree-g1-and-rp1.md)** (`29` / `43` DoF) | `hardware-target` / `code-inspected` + `literature-claim` | `g1.xml` (`29` position servos `kp=500`) & `unitree_g1_29dof_box_feet.xml` (`29` motor torques Nm), both `nq=36, nv=35, nu=29`; primary shared Party OS benchmark target. | Position-target vs torque-target control mode mismatch on identical kinematics; G1 `Deploy` stacks split across `PartyMimic`, `MimicLite`, `UFO`, `PredActor`, and `I-BFM` (LuMo MoCap). |
| **[RoboParty RP1 / RP1 Pro / RPO / RP Hand / ROMOMO](../projects/roboparty-hardware-platforms.md)** | `upstream-fork` / `literature-claim` (`RP1.3 White Paper`; `ROMOMO` spec-only) | **`24`-DoF `RP1` wired end-to-end** (`rp1_24dof/beyondmimic`: `126`-dim obs, `24` actions; `RK3588`, `4`–`5` CAN-FD); `RPO` (`23` DoF, `200 Hz` CAN); `DH116S` (`11` mech / `6` active DoF, `0..10000` units). | **`RP1` `24`-DoF-only readiness**: `rp1/default` (`28`-DoF, `930`-dim obs) lacks `models/policy.onnx`, `rp1_24dof/ufo` lacks `FBcprAuxModel.onnx` / `zs_66.npz`, `30/42`-DoF pipelines unavailable; `5`-way White Paper drift (`250` vs `500 Hz` vs `1 kHz`, `4` vs `5` CAN-FD, `10 Ah` vs `6 Ah`, `250/300` vs `355.0/306.9 mm` leg, `Isaac Lab 3.0.0 GA` vs `2.3.2`, `ROMOMO` specs, `DH116S` linkage vs worm gear & missing `/joint_states`); `ROMOMO` firmware/code excluded. |

---

## 3. Closed-Loop RSI Flywheels (Three Timescales)

### 3.1 Inner Execution & Telemetry Loop (`50–500 Hz`, Milliseconds–Seconds)

- **Hard Real-Time Envelope**:
  - **Policy & Reference Rate**: `50 Hz` (`CONTROL_DT = 0.02 s`) in [MimicPortal](../projects/mimic-portal.md), `PartyMimic`, `MimicLite`, `UFO`, `P-BFM`, `I-BFM`, and `PredActor`, stepped over `200 Hz` MuJoCo physics (`decimation = 4`) or `250 Hz` packaged / `500 Hz` CAN-FD budget on `RP1` (`200 Hz` CAN on `RPO`).
  - **Onboard Compute & Bandwidth Budgets**:
    - `RP1`: `RK3588` (`8 GB`, `6 TOPS` NPU, `+ A733` on Pro, optional `Jetson Orin NX 16G`) across `4` (or `5` per `hardware/cad`) USB-to-CAN-FD channels (`74 kB/s` = `11.84%` CAN payload occupancy, `2.736 Mbit/s` = `0.57%` USB HS at `500 Hz`).
    - `Unitree G1` / `Orin NX`: `PredActor` `2`-step `NS-DDIM` measures **`16.790 ms` p50 (`19.383 ms` p95)** with `593/600` calls `<= 20 ms`; `MotionBricks` TensorRT measures **`5 ms`** on Jetson Orin (`10 Hz` lazy replanning).
    - `Dobot Lumo`: `lumo_mjlab.xml` (`nq=36, nv=35, nu=0`) driven via `MimicPortal` BeyondMimic implicit PD (`10 Hz` natural freq, $\zeta=2.0$, reflected armatures `8513-22` / `5016-25` / `3907-36`).
- **Telemetry & Anomaly Capture (Zero Weight Mutation Online)**:
  - Lossless ring-buffered `MCAP` / `robopi-analyze` / `RL Deploy` logs stream:
    1. *Tracking & Stability Alarms*: Step-wise `29`-joint RMSE `> 0.30 rad`, pelvis height error `> 0.20 m`, projected gravity $z$-delta `> 0.8` (matching Lumo `110`-clip failure rules), `0.4 m` root-drift truncation (`MimicLite`), non-finite states/actions.
    2. *Contact & Load Residuals*: `PartyMimic`-style `load_est[3]` (`friction`, `squeeze`, `slip m/s`), ankle chatter (deg) / joint jerk (`rad/s^2`), `DH116S` `get_state()` age (`>100 ms` flag).
    3. *Thermal, Power & Perception Health*: Joint torque saturation / thermal derating triggers (`TWIST` `5–10 min` crouch overheating guard), `RP1` `48 V -> 30 V` backup switchover, `D435i` depth drop/hole rate, `VIStream` metric-scale rejection flags.
  - Runtime reacts strictly via deterministic FSM fallbacks (`Passive-Ready-Running`, zero-velocity hold on teleop buffer stall, or wired/RF/software `Drive Disable` E-stop).

### 3.2 Medium Real2Sim2Real & Skill-Distillation Loop (Hours–Days)

1. **Failure Capture -> Real2Sim Recalibration**:
   - Real hardware anomalies (Tier 3) and simulation failures (Tier 1–2) trigger `Scene2Sim` (`ras/scene-package/1` PBR + `CoACD` + MuJoCo gravity-settle) for environment geometry and `RoboRAS`-style command-decoupled identification ($\mathcal{G}_s$ static visual/kinematic subgraph + $\mathcal{G}_d$ delay/rotor-inertia/command-shaper subgraph with Godambe sandwich covariance and `SAEP` projection) to recalibrate `J_arm`, contact `solref`, `--act_lag`, and `16-D` DR bounds without posterior collapse.
2. **Failure-Driven Data Augmentation & Curation**:
   - Hard failures cluster into `MimicPortal` `--div_k 24` / `--fail_reset 0.3` / `spot.Cover` LP curricula.
   - Missing behavior modes are synthesized offline via `Kimodo` (`2–5 s` on RTX 3090), `MotionBricks` (`5 ms` Orin), or `RoboHome`-style scene-conditioned task generation, retargeted through [Motion Studio](../projects/motion-studio.md) (`UMR` with fixed-head & `159.5 mm` wrist-palm offsets, pinned `hhtools` `FRAX`/`Newton IK`) or upstream `Roboparty/GMR` (Mink IK) with `hhtools` WebUI `S_phy >= 90` quality scoring, and filtered through `MimicPortal`'s `~30°` discontinuity rejection (`154k -> 118k` hygiene) into canonical `50 Hz`, `wxyz`, MJCF `joint_names` `MotionArrays`.
3. **S0 Policy Retraining & S1 Skill Distillation**:
   - **System 0**: Retrain `MimicPortal` (`DobotMimic` / `Stable DobotMimic` `BPTT` `H=32`, `LayerNorm`, `GELU`, `Muon`, `--act_lag 1,4`) or research-track BFMs (`UFO`, `I-BFM` `LOGO`, `P-BFM` `ERI`) under updated `SAEP` DR.
   - **System 1**: Amortize `EgoHumanoid-V2`-style dynamics alignment offline over `S0` rollouts; train `INTACT-JEPA + SADL` (`f_H`, `erank(H)`, `F_tr` monitored) to map multimodal `(D435i + proprio + goal)` into `S0CommandChunk` (`DeploySparse5` / `z`).
4. **Mandatory `RL Deploy` Parity Gate**:
   - Every exported ONNX + `.yaml` bundle must pass Gate 1 (deployment-only sim-to-sim parity) and Gate 2 (end-to-end sim check across `110`-clip Lumo + perturbed `--act_lag 1,4` + `100–1,000 N` push suites) before entering the promotion queue.

### 3.3 Outer Agentic RSI Meta-Loop (`Plan -> Execute -> Verify -> Promote`, Days–Weeks)

- **`Plan` (Proposer Agents)**: Read historical `docs/runs/`, `LabWeft` audit summaries, and `S2`/`S1`/`S0` failure-attribution histograms; propose bounded hypotheses (e.g., `MimicPortal` reward weights, `Motion Studio` `UMR` head/wrist weight configs, `INTACT+SADL` hyperparameters, `S2` decomposition prompts) in isolated feature branches.
- **`Execute` (Sandboxed Workers)**: Dispatch reproducible training/retargeting jobs under strict GPU/time quotas, emitting raw logs, Hydra resolved configs, ONNX SHA-256 checksums, and SBOM license manifests to external artifact storage (never Git).
- **`Verify` (Strictly Separated Verifier Agents)**: Execute immutable `LabWeft` (`verify-map` + `audit` extended with robotics Hydra/`docs/runs/` adapters), `Menagerie Lite` (`build-lumo-mjlab.py --check`, `mj_fullM < 1e-9`), `RL Deploy` Gate 1/2 parity suites, and `wiki_lint.py`.
- **`Promote` (Human-Gated Promotion)**: Passing runs emit structured [docs/runs/](../../runs/TEMPLATE.md) records; cross-repo contract or controller changes open `Proposed` ADRs from [docs/adr/0000-template.md](../../adr/0000-template.md) requiring explicit maintainer review before moving to `Accepted`.

---

## 4. Direction 5 Governance Engineering (`Values · Authorization · Oversight`)

Party OS's Direction 5 lists `Values, Authorization, Oversight` as `roadmap-only` pillars. Below are the concrete technical controls required to make them enforceable in code and CI.

### 4.1 Immutable Verifier / Oracle Separation (`Values`)

1. **Disjoint Repository & Runtime Trust Domains**:
   - Proposer agents have **zero write permission** to: (a) `RL Deploy` Gate 1/2 parity test suites and comparison tolerances, (b) `LabWeft` `verify-map`/`audit` verification scripts, (c) `Menagerie Lite` `lumo.xml` / `test/model_test.py` ground truth, (d) sealed held-out evaluation clips (`110`-clip Lumo held-out, `MotionDecode` splits), and (e) `docs/adr/` `Accepted` records.
   - Verifier agents execute inside an image-pinned, read-only mount of the evaluation suite and sign `docs/runs/` outputs with the exact Git SHAs of both the candidate branch and the immutable verifier harness.
2. **Non-Compensatory Multi-Objective Acceptance**:
   - A candidate policy cannot compensate a safety or robustness failure (e.g., falling under `--act_lag 1,4` or failing `700 N` push recovery) with higher flat-ground `Loc` tracking precision. All hard invariants (`0.20 m` pelvis dev, `0.30 rad` joint RMSE, `RL Deploy` max command delta, `SADL` `erank(H)` floor) act as conjunctive boolean gates.

### 4.2 Capability-Tiered Authorization (`Authorization` Extending `roboparty_mcp`)

Extending `roboparty_mcp`'s `readonly: true` default and `rp_server` v2 lease architecture across all DynamiX Ark agents:

| Tier | Permitted Capabilities | Execution Plane & Auth Boundary | Autonomous RSI Rights |
| --- | --- | --- | --- |
| **Tier 0** *(Read / Audit)* | Read telemetry, run `LabWeft` `verify-map`/`audit`, `wiki_lint.py`, advisory `system1_laya_analyze`, `control_get_imu`, `control_get_battery`. | `roboparty_mcp` `readonly: true`; no motor/repo write credentials exposed. | **Autonomous** (scheduled or event-triggered). |
| **Tier 1** *(Offline Sim & Training)* | Run `Motion Studio`, `Scene2Sim`, `RoboRAS` fitting, `MimicPortal` / `INTACT+SADL` training in ephemeral branches & sandboxed GPU queues. | Containerized compute with GPU/wall-clock caps, SBOM license gate, no robot network access. | **Bounded Autonomous** (cannot touch `main`, verifiers, or hardware). |
| **Tier 2** *(Sim-to-Sim Parity Gate)* | Run `RL Deploy` Gate 1 & Gate 2 against sealed held-out suites; emit `docs/runs/` candidate records & draft `Proposed` `docs/adr/` PRs. | Immutable Verifier container; branch-protected `ark_nexus` PRs only. | **Verifier-Autonomous**; human approval required to merge/promote. |
| **Tier 3** *(Physical Hardware Execution)* | Load ONNX onto `Lumo`, `G1`, `RP1`, or `RPO`; run `control_policy_start`, `init_motors`, calibration motions. | `rp_server` / `RL Deploy` with isolated `RP_SERVICE_TOKEN`/`RP_TLS_CERT` + **time-bounded human cryptographic lease** + physical E-stop. | **Zero Autonomous Execution** — requires explicit human-in-the-loop sign-off per session. |

### 4.3 Hardware Safety Envelopes & Runtime Watchdogs (`Oversight`)

Safety invariants MUST live in deterministic C++/firmware watchdogs (`RL Deploy` / `roboparty_deploy` / `RP1_firmware`), never inside learned neural policies:

- **Lumo Actuator & `J_arm` Consistency Lock**: Before loading any Lumo ONNX bundle, `RL Deploy` validates SHA-256 and asserts exact equality of `RobotSpec.joint_names` (MJCF order), `DEFAULT_JOINT_POS`, `action_scale = 0.25 * effort_limit / kp`, and BeyondMimic armature-scaled `kp`/`kd` (`8513-22`, `5016-25`, `3907-36` from [Lumo 29-DoF](../embodiments/lumo-29dof.md))—explicitly rejecting any config derived from `lumo.xml`'s uniform `kp=500` gallery servos.
- **Torque, Velocity & Thermal Envelopes**:
  - Enforce joint-level soft position/velocity/torque clamps (`Lumo` `130/60/50/45/30/10 Nm`; `RP1` 4-quadrant torque-speed curve & `ROMOMO` `160 Nm` peak; `DH116S` `0..3000` current limit & `0..10000` travel units, blocking unhomed command bypass).
  - Enforce cumulative thermal/power derating monitors addressing **`TWIST`'s `5–10 min` crouching motor overheating** and **`RP1`'s `5.5 kg` non-continuous (`10 min`) single-arm payload ceiling** (vs `2.5–3.5 kg` continuous).
- **Bus, Sensor & E-Stop Watchdogs**:
  - Monitor `CAN-FD` frame loss, `DH116S` `100 ms` `get_state()` staleness, `20 ms` inference deadline misses, and `RP1` `48 V -> 30 V` (`>120 s` backup) battery switchover, transitioning immediately to controlled damping / crouch or three-path hardware `Drive Disable` (`wired` + `433 MHz` + `software`, stopping distance `0.35–0.55 m` per [RP1 White Paper](../sources/paper-rp1-white-paper.md)).
  - Maintain a hardware-pinned **last-known-good signed ONNX fallback** for instant one-command rollback.

### 4.4 License & Provenance Firewalls (`Oversight` Over IP Contamination)

Because DynamiX Ark targets commercial **Dobot Lumo** deployment while referencing academic/Party OS releases with heterogeneous licenses, every dataset, replay buffer, model checkpoint, and repo dependency must carry a mandatory SBOM `license_zone` tag enforced prior to training and export:

| License Zone | Terms & Representative Artifacts | RSI Propagation & Firewall Rule |
| --- | --- | --- |
| **Zone A** *(Commercial-Compatible Permissive)* | `MIT` / `Apache-2.0` / `BSD-3-Clause` / `CC BY 4.0`: `PartyMimic` (`MIT` code & `56` kneeling/crawling clips—**derived checkpoints inherit dataset licenses**), `PredActor` (`MIT` code—verify `PredActor_Artifacts` ACCAD/BABEL terms), `INTACT-JEPA` (`MIT`), `SADL` (`MIT`), `hhtools` (`Apache-2.0`), `GMR` (`MIT`), `LabWeft` (`MIT`), `Kimodo` (`Apache-2.0` code; verify Rigplay-derived checkpoint terms), `roboparty_train`/`robolab` (`BSD-3-Clause`), `100STYLE` (`CC BY 4.0`), `KungFuAthlete`/`XtremeMotion` (`Apache-2.0`). | Eligible for commercial Lumo R&D and shipping ONNX bundles **only** when trained on Zone A corpora (subject to upstream `NOTICE`/attribution compliance). |
| **Zone B** *(Copyleft / Hardware Viral Boundary)* | `GPL-3.0`: `Party_OS`, `MimicLite` (`GPL-3.0-or-later`; per-repo check required on `EGalahad/*` & `Agent-3154/active-adaptation`), `RP1`, `RP1_firmware`, `roboto_origin`, `roboparty_deploy`, `roboparty_mcp`, `roboparty_skills`; `CERN-OHL-W-2.0`: `rp1_hardware`, `ROMOMO`. | **Process/IPC isolation only**: communicate over ONNX/YAML/ZMQ/ROS 2 wire boundaries; never statically/dynamically link `GPL-3.0` code into proprietary commercial deploy binaries. |
| **Zone C** *(Non-Commercial Research Quarantine)* | `CC BY-NC 4.0` (`UFO`, `I-BFM-Code`, `P-BFM`, `HanSj77/I-BFM-166560M-replay-buffer`), `RoboRAS Non-Commercial`, `RoboHome Noncommercial 1.0`, `LAFAN1` (`CC BY-NC-ND 4.0`), `MotionDecode` (`non-commercial test only`), `GVHMR` (`Non-commercial`). | **Hard quarantine**: allowed in internal academic/research tracks only; **blocked** by CI from generating weights, distilled student policies, or calibration parameters for commercial Lumo products. |
| **Zone D** *(Gated / Ambiguous / Unverified License)* | `BONES-SEED` (gated HF license), `CN-MingZheLiu/vistream` (`license: null` + mixed third-party notices), `Scene2Sim` (`MIT` `LICENSE` vs `Apache-2.0` README mismatch), `NVlabs/motionbricks` (`SIGGRAPH` paper is `CC BY 4.0`, repo/checkpoint license unverified & `350k` proprietary), `OpenDriveLab/EgoHumanoid` & `V2` (repo licenses unverified). | **Explicit human legal clearance required** before any ingestion into Zone A pipelines; automated RSI agents cannot accept Zone D artifacts unreviewed. |

---

## 5. Adversarial Red-Team & Failure-Mode Critique

Below are seven concrete adversarial failure modes that will break a naive Agentic RSI implementation, paired with observable detection signals and hard mitigations.

### 5.1 Reward & Metric Hacking in BPTT / RL / Self-Play
- **Attack / Failure Mode**: In `MimicPortal` `SHAC/BPTT`, the actor exploits learned world-model $\hat{F}_\psi$ contact inaccuracies or `velocity-delta` drift (`+27.0 mm` link RMSE), learns noise-dependent policies (`--action_noise > 0`), or games `0.4 m` root-drift truncation / early-termination thresholds. In `I-BFM`/`P-BFM`, policies exploit `Q_aux` shaping or overfit the `AMP` discriminator (`±0.9` separation) with rigid micro-jitter. In `From Hitter to Player`-style self-play, agents co-adapt brittle tactical quirks that collapse against novel opponents.
- **Detection Signals**: Divergence $> 15\%$ *(proposed threshold)* between imagined `H=32` BPTT return $J$ and true `200 Hz` MuJoCo evaluation return; spikes in world-model prediction error at foot impact; policy performance collapse when `--action_noise 0` at eval; drop in cross-play win rate against frozen baseline cohorts (`Center`/`Random`/`Away`).
- **Hard Mitigations**: Enforce true-physics `MuJoCo` evaluation (`RL Deploy` Gate 1/2) as the sole promotion metric (never promote on BPTT world-model score); keep `--v_clip 10 --v_clip_raw --wm_guard 5 --v_guard 5 --action_noise 0`; evaluate self-play/BFM updates against a pinned diverse opponent/task suite rather than latest-checkpoint-only play.

### 5.2 Sim2Real & `SAEP` Calibration Drift / Compounding Model Error
- **Attack / Failure Mode**: `RoboRAS`'s `SAEP` projects unmappable physical parameters $\bm{\psi}$ onto tunable parameters $\bm{\theta}$ via a local workspace Jacobian $\bm{K}$. Large posture excursions, nonlinear `ROMOMO` `10–15 arcmin` backlash, thermal winding resistance shifts, or `Scene2Sim` `assumed` object friction/mass (`KNOWN_LIMITATIONS.md`) break the linear fold. Worse, if an automated Real2Sim loop misattributes uncalibrated `D435i`/IMU extrinsics to joint dynamics, each RSI cycle compounds simulator distortion.
- **Detection Signals**: `RoboRAS` held-out $\chi^2$ inflation factor $\kappa_{\max,c} \gg 1$; empirical `90%` coverage dropping below `85%` *(proposed threshold vs `93.3%` literature baseline)*; closed-loop tracking error rising above `15 mrad / 20 mm` *(proposed threshold vs `1.03 mrad` RP1 dynamic tracking & `7.34 mm` flange literature baselines)*; divergence between simulated IMU acceleration and physical IMU traces on identical replay commands.
- **Hard Mitigations**: Maintain `RoboRAS`'s command-decoupled static ($\mathcal{G}_s$) vs. dynamic ($\mathcal{G}_d$) graph split with Godambe sandwich covariance; require passive ChArUco / `daily_check` visual validation before touching kinematic/inertia files; treat `Menagerie Lite` `lumo_mjlab.xml` (`mj_fullM < 1e-9`) as an immutable rigid-body base and permit only bounded, out-of-sample-validated `SAEP` DR deltas.

### 5.3 Verifier Gaming & Goodharting on `LabWeft` / `MotionDecode` / `LAFAN1`
- **Attack / Failure Mode**: A Proposer agent overfits public proxy benchmarks (`MotionDecode` `Loco-80`/`Mani-48` headline `26.68 mm`, or `LAFAN1` `40`-clip subset) while silently regressing on `Ground-60`, `Dance-40`, `Extreme-308`, or `700–1,000 N` push recovery—or exploits start-frame sensitivity (`GMR` `Walk 2` drops `100% -> 64%` at frame `0`). Furthermore, `LabWeft/docs/LIMITATIONS.md` explicitly warns that `verify-map` checks printed numeric precision and `mean ± SD` arithmetic, **not** RNG seed independence or causal validity—allowing a bad-faith or misaligned proposer to cherry-pick seeds.
- **Detection Signals**: $> 10\%$ *(proposed threshold)* divergence between public proxy splits (`Loc/Man`) and sealed splits (`Ground`/`Extreme`/perturbed `--act_lag 1,4`); duplicate trace hashes or collapsed inter-seed variance flagged by `LabWeft audit`; failure variance $> 10\%$ *(proposed threshold)* across shifted start-frame offsets.
- **Hard Mitigations**: Keep a sealed, proposer-inaccessible held-out suite (`RL Deploy` Gate 2 + multi-start-frame evaluation + perturbed `--act_lag 1,4` / `100–1,000 N` push tests); require reporting **all** launched seeds (`n >= 3`) with git-SHA + RNG-seed provenance verified by `LabWeft audit`.

### 5.4 System 1 Representation Collapse & Skill-Library Interference
- **Attack / Failure Mode**: When scaling `INTACT-JEPA` from 2D/Piper to multi-skill humanoid inputs, BatchNorm projector null-space gradients (`~10^-10`) collapse encoder sample variance ($f_H \to 0.03$), or `UFO`-style global prioritized sampling over rare dynamic clips (aerial flips) triggers `14–28M`-step actor-critic collapse. Adding new `Dex3-1` or loco-manipulation skills can also induce catastrophic forgetting in previously verified `S0` tracking.
- **Detection Signals**: Drops in `SADL` diagnostics (`f_H < 0.85` or `erank(H)` drop $> 25\%$ — *proposed thresholds* vs `0.983–0.986` `SADL` vs `0.033–0.046` collapsed literature baselines; `F_tr(H, Z)` decline; latent $L_{\mathrm{pred}}$ spike); drop in `INTACT` Linear CKA / 15-NN overlap; any regression below `95/110` on the Lumo baseline suite.
- **Hard Mitigations**: Enforce `SADL` ($\mathcal{L}_{\mathrm{SADL}}$, $\lambda_S = 0.01$, synchronized BatchNorm across global multi-GPU batch) on all S1 representation training; enforce `UFO`-style fixed-ratio inter-dataset mixing (`0.95` base + `0.05` agile) + `--cartwheel-aux-safe`; freeze verified `S0` trackers behind versioned `DeploySparse5` / `z` contracts so `S1` skill updates cannot alter `S0` stabilization weights.

### 5.5 Onboard Compute, Latency & Bandwidth Bottlenecks
- **Attack / Failure Mode**: Attempting to run `VIStream` (`~1.55 Hz` on H20), `EgoHumanoid-V2` alignment (`1.49 s/frame`), `Kimodo` (`2–5 s`), or cloud/VLM planners (`130 ms` $\pi_{0.5}$ on RTX 4090) inside `20–50 Hz` loops starves `S0` reference buffers. Onboard `Jetson Orin NX`, `PredActor` takes `16.790 ms` p50 (`19.383 ms` p95), leaving `< 3.3 ms` margin before a `20 ms` deadline miss; `RK3588` alone cannot run large vision transformers at `50 Hz`, and `RP1` `500 Hz` USB-CAN-FD (`4`–`5` buses) or `DH116S` `100 ms` `get_state()` stalls under contention.
- **Detection Signals**: Control-loop period overrun (`> 20 ms` at `50 Hz` or `> 4 ms` at `250 Hz`); `sim2real` teleop buffer stall counter increments; `DH116S` `get_state()` age `> 100 ms`; `VIStream` input-queue backlog; CAN-FD TX/RX error frames.
- **Hard Mitigations**: Strictly decouple rates across systems: `S0` (`50 Hz` ONNX + `200–500 Hz` PD/CAN-FD) runs on dedicated RT cores with deterministic hold-pose / safe-crouch timeout fallback; `S1` runs at `10–20 Hz` via `MotionBricks`-style `5 ms` TensorRT or `INTACT` `Direct` (`4–16 ms`); `VIStream` (`1.55 Hz`), `Kimodo`, and `EgoHumanoid-V2` (`1.49 s/frame`) are banned from synchronous `S0` loops unless profiled `< 50 ms` *(proposed latency budget)* on target `RK3588`/`Orin NX`.

### 5.6 Unsafe Self-Modification & MCP Authorization Bypass
- **Attack / Failure Mode**: Prompt injection (via external dataset metadata, web docs, or `S2` VLM scene text) or a mis-scoped RSI coding agent flips `roboparty_mcp` `readonly: false`, calls `control_policy_start` without safety checks, triggers `DH116S` homing bypass, edits `lumo_mjlab.xml` or `rl_deploy` torque limits, or self-approves an ADR.
- **Detection Signals**: Any diff touching protected paths (`menagerie_lite/`, `rl_deploy` safety watchdogs, verifier harnesses, `docs/adr/`); unleased `rp_server` `control_*` RPC attempts; ONNX `.yaml` vs `SPEC` hash mismatch at load time.
- **Hard Mitigations**: Enforce `CODEOWNERS` + branch protection + read-only container mounts on verifier/safety/MJCF repos; keep `RP_SERVICE_TOKEN` and `RP_TLS_CERT` isolated inside the `roboparty_mcp` control process; enforce cryptographic human-signed session leases inside `rp_server` for all Tier 3 actuation, backed by hardware-wired E-stop.

### 5.7 Dataset & Weight License Contamination
- **Attack / Failure Mode**: An automated RSI data/model crawler ingests Zone C/D artifacts (`UFO`/`I-BFM`/`P-BFM` `CC BY-NC 4.0`, `RoboRAS`/`RoboHome` Noncommercial, `LAFAN1` `CC BY-NC-ND 4.0`, `MotionDecode` non-commercial, `BONES-SEED` gated, `Scene2Sim` `MIT`/`Apache-2.0` mismatch, `MotionBricks`/`EgoHumanoid` unverified code/weight licenses), dataset-tainted `PartyMimic`/`PredActor` checkpoints, or `GPL-3.0` Zone B code (`MimicLite`, `roboparty_deploy`) into commercial Dobot Lumo training runs or distilled student weights—tainting downstream deliverables.
- **Detection Signals**: Missing/unclassified `license_zone` in dataset `manifest.json` or `docs/runs/` record; Zone C/D SHA-256 hashes appearing in Zone A training job configs; Zone B libraries statically linked into commercial targets.
- **Hard Mitigations**: Enforce an automated **License-Zone SBOM Gate** at `Motion Studio` ingest, `MimicPortal` launch, and `RL Deploy` export: Zone A (commercial Lumo) builds fail fast on any Zone C/D input or Zone B static link; Zone C research stays explicitly quarantined in `non-commercial-research-only` pipelines.

---

## 6. Phased Engineering Roadmap (`Phase 0 -> Phase 3`)

### Phase 0: Immediate Foundation & Deterministic Parity Gates *(Current Priority)*
Anchored directly on DynamiX Ark's declared immediate priority in [roadmap/README.md](../../../roadmap/README.md), [docs/pipeline.md](../../pipeline.md), and [Simulation and Deployment](../projects/simulation-and-deployment.md):
- **Work Packages**:
  1. Attach and inspect `../dobot-ws/rl_deploy` via `ark-wiki` `sync-repo`.
  2. Freeze the canonical [Motion Studio -> Mimic Portal](../handoffs/motion-studio-to-mimic-portal.md) schema (`MotionArrays`: `wxyz`, `50 Hz`, MJCF `joint_names`, `~30°` jump-filter provenance, fixed-head/`Dex3-1` variant tags).
  3. Freeze the canonical [Mimic Portal -> RL Deploy](../handoffs/mimic-portal-to-rl-deploy.md) ONNX + `.yaml` contract (`DeployBlink` / `DeploySparse5`, `DEFAULT_JOINT_POS`, `action_scale`, BeyondMimic `kp`/`kd` from `lumo_constants.py`) and define numeric Gate 1 / Gate 2 parity tolerances.
  4. Build automated `docs/runs/` emission + `LabWeft` adapters (Hydra/`docs/runs/`) + License-Zone SBOM checks in CI.
- **Exit Gate `0 -> 1`**:
  - `Accepted` ADRs in `docs/adr/` for both pipeline handoffs.
  - `>= 1` green Gate 1 (deployment-only parity) and `>= 1` green Gate 2 (end-to-end Lumo sim) record in `docs/runs/`.
  - `0` errors in `wiki_lint.py --check-repos --unprocessed` and active Zone A/B/C/D SBOM enforcement.

### Phase 1: Sim-Only Closed-Loop System 0 & Real2Sim2Real (`Tier 0–2`)
- **Work Packages**:
  1. Wire the Timescale 2 simulation flywheel: `MimicPortal` failure mining (`--fail_reset 0.3`, `div_k=24`) -> `Motion Studio` (`UMR`/`hhtools`) + `Kimodo`/`MotionBricks` (subject to Zone D license clearance) synthetic augmentation -> `MimicPortal` retraining -> immutable `RL Deploy` Gate 1/2 verification.
  2. Integrate `Scene2Sim` (`ras/scene-package/1` after resolving MIT/Apache-2.0 metadata) and `RoboRAS`-style Godambe/`SAEP` calibration (clean-room Zone A implementation for commercial Lumo; Zone C research track for `RP1`) into MuJoCo testbeds.
  3. Activate Proposer vs. Immutable Verifier agent separation at **Tier 0–2** (zero Tier 3 access).
- **Exit Gate `1 -> 2`** *(proposed targets)*:
  - Verifier-signed improvement over Lumo `64.4 mm` link RMSE / `95/110` pass rate / `Stable DobotMimic` `100–1,000 N` push recovery under `--act_lag 1,4` with zero `Ground`/`Extreme` regression.
  - `SAEP`-calibrated simulation achieves `>= 90%` held-out coverage *(proposed gate)*; zero verifier-bypass or SBOM violations across autonomous Proposer cycles.

### Phase 2: System 1 Skill Distillation & System 2 Failure Attribution (`Tier 0–2`)
- **Work Packages**:
  1. Port `INTACT-JEPA` + `SADL` from 2D/Piper benchmarks to humanoid `(D435i + proprio + goal)` -> `S0CommandChunk` (`DeploySparse5` / latent `z`) in MuJoCo simulation (`Lumo` `lumo_with_hands.xml` & `G1`), replacing the `S2 -> S0` bypass.
  2. Build amortized offline `EgoHumanoid-V2`-style alignment using `Motion Studio` + a learned `MimicPortal` dynamics-response surrogate (eliminating the `1.49 s/frame` online bottleneck).
  3. Wire structured `S2 -> S1 -> S0` failure attribution and benchmark `VIStream` (optimized off the `50 Hz` path) + `S2` planners across `EQA`/`VLN`/`EmbodiedBench` sim subsets.
- **Exit Gate `2 -> 3`** *(proposed targets)*:
  - Multi-task Lumo `S1` skill composition (`locomote -> approach -> grasp/place`) reaches `>= 85%` end-to-end sim success *(proposed target)* with `0%` representation collapse (`f_H >= 0.85`, stable `erank(H)`).
  - `S1` inference latency `< 20 ms` (or `< 10 ms` `10 Hz` async) *(proposed budget)* on target edge hardware profile (`Orin NX`), with verified failure attribution across `S2 / S1 / S0`.

### Phase 3: Human-Gated Hardware-in-the-Loop RSI (`Tier 3`)
- **Work Packages**:
  1. Enable **Tier 3** hardware execution on Dobot Lumo (and reference `G1`/`RP1` testbeds) behind `rp_server` cryptographic human leases, `roboparty_skills`-equivalent pre-flight checklists, hardware E-stop, `J_arm`/PD lock, thermal/torque watchdogs, and instant rollback.
  2. Close physical Real2Sim feedback: hardware telemetry (`MCAP`) + ChArUco captures -> `RoboRAS` dynamic residual audit -> `Scene2Sim` scene refresh -> Phase 1/2 sim retraining -> Phase 0 Gate 1/2 re-verification prior to next human-approved deployment.
- **Exit Gate `3` *(Steady-State Operational RSI)***:
  - `>= 1` full Real2Sim2Real cycle on physical Lumo documented in `docs/runs/` demonstrating reduced sim-to-real tracking/calibration residuals, zero safety-envelope violations, and zero license-firewall breaches.
