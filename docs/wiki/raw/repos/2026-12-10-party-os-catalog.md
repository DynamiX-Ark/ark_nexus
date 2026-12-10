# RoboParty Party OS Official Catalog & Org Inventory (2026-12-10)

Sanitized immutable raw audit receipt compiled on `2026-12-10` across the three official RoboParty / Party OS surfaces plus the full `Roboparty` GitHub organization public repository enumeration (`86` public repositories).

---

## 1. Inspected Official Sources & HTTP / Bundle Audit

### Primary Surfaces Probed

| Source | URL Probed | HTTP Status | Final URL / Redirect | Technical & Bundle Findings |
| --- | --- | --- | --- | --- |
| GitHub `Party_OS` API | `https://api.github.com/repos/Roboparty/Party_OS/commits?per_page=30` | `200` | — | `HEAD` pinned at `e89f186` (`2026-12-09`, `chore: update star history`); `21` blobs on `main` (`README.md`, `README_zh.md`, `docs/mimiclite-vs-partymimic.md`, `docs/mimiclite-vs-partymimic_zh.md`, `scripts/build_roadmap.py`, `scripts/update_stars.py`, `assets/stars/*.json`, roadmap SVGs/PNGs). |
| GitHub `Roboparty` Org API | `https://api.github.com/orgs/Roboparty/repos?per_page=100&page=1` | `200` | — | Returned **86** public repositories (`68` `fork=False`, `18` `fork=True`). |
| Docs Portal (default) | `https://roboparty.com/documents/party-os` | `200` | `https://roboparty.com/documents/party-os` | Next.js App Router (`self.__next_f.push` RSC payload; `__NEXT_DATA__` absent). Title `Introduction \| RoboParty Docs`; renders `Loading documentation...` placeholder before hydrating `Party OS Introduction`. |
| Docs Portal (EN) | `https://roboparty.com/documents/party-os?lang=en` | `200` | Same | `79,258` bytes; `9` sidebar doc slugs verified via HTML + `sitemap.xml` (`127` total URLs on `roboparty.com/sitemap.xml`). |
| Docs Portal (ZH) | `https://roboparty.com/documents/party-os?lang=zh` | `200` | Same | `75,270` bytes; matching `9` Chinese doc slugs. |
| Docs Portal `?doc=<slug>` (9 live) | `?doc={introduction,motion-control-know-how,ufo,mimiclite,i-bfm,p-bfm,predactor,hhtools,intact}&lang={en,zh}` | `200` | Same | All `9` return distinct server-rendered content in both `en` and `zh` (`75 KB` to `1.26 MB`). |
| Docs Portal `?doc=<unknown>` | `?doc={partymimic,sadl,robohome,tech,scene2sim,partydojo,vistream,gpc,smp,motionbricks}&lang={en,zh}` | `200` | Same | **Silent fallback**: returns `200` serving `Party OS Introduction` (`~79 KB` EN / `~75 KB` ZH), not a `404`. |
| Docs Portal Articles & Hardware | `https://roboparty.com/articles/tech`, `/articles/icra-2026-vla`, `/documents/roboto-01`, `/documents/roboto-origin` | `200` | Same | `articles/tech` links `https://assets.roboparty.com/web/documents/articles/tech/TECH.pdf`; `articles/icra-2026-vla` covers `RP_VLA` / `SNAP-RL`. |
| RoboParty Lab Root | `https://lab.roboparty.com`, `/en`, `/zh` | `200` | Same | Next.js App Router (`self.__next_f.push`; `__NEXT_DATA__` absent). Lists `10` projects grouped under `System0` (`6`), `System1` (`2`), `Infra` (`2`). |
| RoboParty Lab Party OS | `https://lab.roboparty.com/en/party-os`, `/zh/party-os` | `200` | Same | Lists the same `10` dated project cards (`2026-07-14` `UFO` through `2026-11-27` `RoboHome`). |
| RoboParty Lab About | `https://lab.roboparty.com/en/about`, `/zh/about` | `200` | Same | Direct `200` on both `/en/about` (`About \| RoboParty Lab`) and `/zh/about` (`关于 \| RoboParty Lab`); no redirect. |
| RoboParty Lab Project Pages (10 live) | `https://lab.roboparty.com/en/projects/{hhtools,i-bfm,intact,mimiclite,p-bfm,partymimic,predactor,robohome,sadl,ufo}` | `200` | Same | Matches all `10` project routes in `https://lab.roboparty.com/sitemap.xml` (`32` total URLs). |
| RoboParty Lab Probes (8 missing) | `https://lab.roboparty.com/en/projects/{partydojo,vistream,gpc,smp,motionbricks,romomo,rp1,kimodo}` | `404` | Same | `404: This page could not be found.` (`7,266` bytes). |

### Gated / Inaccessible / Divergent URLs

| URL / Target | Probe Method | Observed Result | Notes & Public Mirror |
| --- | --- | --- | --- |
| `https://roboparty.feishu.cn/wiki/GvUxwKVeNiGa7kku6vEcvqfKn87` | `GET` (no-redirect) / `HEAD` | `302` (`GET`) / `404` (`HEAD`) | Linked as the Know-how Feishu Wiki in `Party_OS/README.md` and `README_zh.md`; `GET` redirects to `accounts.feishu.cn/accounts/page/login?...`. Public mirror is live at `https://roboparty.com/documents/party-os?doc=motion-control-know-how&lang={zh,en}` (`200`). |
| `Roboparty/MimicLite/.gitmodules` SSH submodules | Raw `.gitmodules` read | SSH URLs (`git@github.com:...`) | Submodules point to `Agent-3154/active-adaptation`, `EGalahad/mimic-lite`, and `EGalahad/sim2real`; all three are accessible via public HTTPS (`200`). |
| `Roboparty/INTACT-JEPA` vs `zju3dv/INTACT-JEPA` compare API | `gh api repos/Roboparty/INTACT-JEPA/compare/zju3dv:main...Roboparty:main` | `404` | `No common ancestor between zju3dv:main and Roboparty:main.` |
| `Roboparty/robolab` on `main` | `raw.githubusercontent.com/.../main/README.md` | `404` | Repo default branch is `master` (contains `robolab/tasks/manager_based/{amp,beyondmimic,parkour}`). |

---

## 2. Bucket A: Shipped Repos & Published Technical Projects / Reports

### A1. Core Party OS Stack (`lab.roboparty.com` 10 Projects + `Party_OS/README.md` + `roboparty.com` Docs)

| Project | Ownership / Repo Status | Code vs. Paper/Page | Party_OS GitHub | `roboparty.com` Docs | `lab.roboparty.com` | Primary Links & Key Notes |
| --- | --- | --- | --- | --- | --- | --- |
| **RoboHome** | First-party `Roboparty/RoboHome` (`fork=False`, `170`★) | **Code shipped** (scene pipeline; furniture asset pool & 20K/60K dataset not bundled, HF "Coming soon") | Infra (`Data generation`, `NEW`) | **Missing** (no `?doc=robohome`) | Infra (`2026-11-27`) | `https://github.com/Roboparty/RoboHome`, `https://roboparty.github.io/RoboHome/`, `arXiv:2611.37700`; Noncommercial license. |
| **hhtools** (`Human-Humanoid Tools`) | First-party `Roboparty/human-humanoid-tools` (`fork=False`, `306`★) | **Code shipped** + GUI binaries (Win/Linux/macOS) | Motion Control Infra (`Retargeting`) | Live (`?doc=hhtools`) | Infra (`2026-09-24`) | `https://github.com/Roboparty/human-humanoid-tools`, `https://roboparty.github.io/human-humanoid-tools/`; ~30 s retargeting, `mimic`/`intermimic`/`meshmimic`/`R2R`. |
| **MimicLite** | `Roboparty/MimicLite` (`fork=False`, `265`★) is a **landing meta-repo** with 3 external submodules (`EGalahad/mimic-lite`, `Agent-3154/active-adaptation`, `EGalahad/sim2real`) + `EGalahad/any4hdmi` | **Code shipped** (in linked/submoduled external repos) + tech report PDF + Drive checkpoints | Motion Control Infra (`Supervised learning`) | Live (`?doc=mimiclite`) | System0 (`2026-07-16`) | `https://github.com/Roboparty/MimicLite`, `mimic-lite.pdf`, `https://github.com/EGalahad/mimic-lite`; PPO / PPO-ROA, 8x4090 ~3 h, 26.7 mm G1 error, 0.08 s lookahead. |
| **PartyMimic** | First-party `Roboparty/PartyMimic` (`fork=False`, `300`★) | **Code shipped** + ONNX/PT checkpoints (`g1_mlp.pt`, `rp1_mlp.pt`, `rp1_dh116s.*`) | Motion Control Infra (`Supervised learning`, `NEW`) | **Missing** (no `?doc=partymimic`) | System0 (`2026-11-07`) | `https://github.com/Roboparty/PartyMimic`, `https://roboparty.github.io/PartyMimic/`, `docs/mimiclite-vs-partymimic.md`; MIT; world-model BPTT, 1x4090 7–30 min, 23.6 mm G1 error. Upstream of Ark Nexus `mimic_portal`. |
| **UFO** | First-party `Roboparty/UFO` (`fork=False`, `358`★) | **Code shipped** + PDF report + HF data/weights (`xuewang/UFO-MotionData`, `xuewang/ufo-g1-policy`) | Motion Control Infra (`Unsupervised learning`) | Live (`?doc=ufo`) | System0 (`2026-07-14`) | `https://github.com/Roboparty/UFO`, `https://roboparty.github.io/UFO/`, `UFO.pdf`; `mjlab` backend, FB-CPR-Aux & TeCH; CC BY-NC 4.0. |
| **TeCH** | Integrated into `Roboparty/UFO` (`--agent tech`); standalone article on `roboparty.com` | **Code shipped inside `UFO`**; standalone **paper/article preview** (`TECH.pdf`) | Folded into `UFO` row | Listed as separate row in `?doc=introduction` + `/articles/tech` | Folded into `UFO` (no `/projects/tech`) | `https://roboparty.com/articles/tech`, `https://assets.roboparty.com/web/documents/articles/tech/TECH.pdf`. |
| **PredActor** | **RoboParty fork** `Roboparty/PredActor` (`fork=True`, `6`★, `identical` `0/0` to `MasterYip/PredActor` `121`★) | **Code shipped** + arXiv + HF artifacts (`MasterYip/PredActor_Artifacts`) | Motion Control Infra (`Action-level diffusion policy`, `NEW`) | Live (`?doc=predactor`) | System0 (`2026-09-21`) | `https://github.com/Roboparty/PredActor`, `https://github.com/MasterYip/PredActor`, `https://masteryip.github.io/predactor.github.io/`, `arXiv:2609.24840` (ICRA); 50 Hz Jetson Orin NX. |
| **I-BFM** | First-party `Roboparty/I-BFM-Code` (`fork=False`, `89`★) | **Code shipped** (training + MuJoCo demos; excludes real-robot deploy) + HF replay (`HanSj77/I-BFM-166560M-replay-buffer`) | Interaction & Perception Infra (`Interaction BFM`) | Live (`?doc=i-bfm`) | System0 (`2026-10-05`) | `https://github.com/Roboparty/I-BFM-Code`, `https://iamhardworking.github.io/I-BFM/`, `arXiv:2610.06129` (ICRA); based on `LeCAR-Lab/BFM-Zero`. |
| **P-BFM** | First-party `Roboparty/P-BFM` (`fork=False`, `145`★) | **Code shipped** + interactive tool (inference requires user-trained weights) | Interaction & Perception Infra (`Perceptive BFM`) | Live (`?doc=p-bfm`) | System0 (`2026-10-11`) | `https://github.com/Roboparty/P-BFM`, `https://roboparty.github.io/P-BFM/`, `arXiv:2610.15833` (ICLR 2027). |
| **INTACT** (`INTACT-JEPA`) | **RoboParty fork** `Roboparty/INTACT-JEPA` (`fork=True`, `17`★; no common ancestor with `zju3dv/INTACT-JEPA` `269`★) | **Code shipped** + arXiv + HF (`INTACT-JEPA/INTACT`) | Whole-Body Manipulation Infra (`JEPA world model`) | Live (`?doc=intact`) | System1 (`2026-07-28`) | `https://github.com/Roboparty/INTACT-JEPA`, `https://github.com/zju3dv/INTACT-JEPA`, `https://zju3dv.github.io/INTACT-JEPA/`, `arXiv:2607.26056` (ICLR). Built on `LeWM` / `DavidSunok/CLEAR-LeWM`. |
| **SADL** | **RoboParty fork** `Roboparty/SADL` (`fork=True`, `0`★, `behind=1` vs `zju3dv/SADL` `106`★) | **Code shipped** + arXiv + HF (`DavidSunok/SADL`) | Representation Learning (`Anti-collapse loss`, `NEW`) | **Missing** (no `?doc=sadl`) | System1 (`2026-11-16`) | `https://github.com/Roboparty/SADL`, `https://github.com/zju3dv/SADL`, `https://zju3dv.github.io/SADL/`, `arXiv:2611.21596`. |
| **Motion Control Know-How** | Documentation / technical handbook (no repo) | **Report / documentation only** (`6` chapters, `70` sections, `17` code blocks) | Know-how (`Feishu` link `302 -> login`) | Live (`?doc=motion-control-know-how`, `zh` & `en`) | **Missing** | `https://roboparty.com/documents/party-os?doc=motion-control-know-how&lang=zh` (`&lang=en` mirror). |

### A2. Additional Public `Roboparty/*` Research, Real2Sim, Agent-Tooling & Robot Platform Repos (Not in `Party_OS` or `lab.roboparty.com`)

| Repo / Group | Ownership (`fork`) | Stars | Code vs. Docs/Paper | Summary & Cross-Source Notes |
| --- | --- | ---: | --- | --- |
| `Roboparty/Scene2Sim` | First-party (`False`) | 39 | **Code shipped** + HF Space (`Wgeorge321/roboparty-real2sim-showcase`) | Agent-native multi-input Real-to-Sim (3DGS -> PBR + Digital Cousins + MuJoCo/USD verify, Apache-2.0); exports `ras/scene-package/1` for `RoboRAS` & `RoboHome`. |
| `Roboparty/RoboRAS` | First-party (`False`) | 2 | **Code shipped** + paper (`arXiv:2612.12589`, `2026-12-08`) | Unified calibration + SAEP domain randomization for Piper, RPW1 (Luna), and RP1; Noncommercial license. |
| `Roboparty/LabWeft` | First-party (`False`) | 6 | **Code shipped** + Skill (`arXiv:2409.11363` badge/ref) | Local research workspace, evidence map, and coding-agent Skill (`AGENTS.md` / Agent RSI tooling). |
| `Roboparty/roboparty_mcp` | First-party (`False`) | 0 | **Code shipped** (TS/Python, GPL-3.0) | Unified RoboParty MCP (`docs_*`, `control_*` via `rp_server`, `system1_*` via Laya ONNX). |
| `Roboparty/roboparty_skills` | First-party (`False`) | 8 | **Code shipped** (`43` `SKILL.md` skills, GPL-3.0) | Agent Skills for Roboto Origin & RP1 operation, calibration, training, deployment. |
| `Roboparty/GMR` | First-party metadata (`False`; copy of `YanjieZe/GMR`) | 32 | **Code shipped** | General Motion Retargeting (`arXiv:2505.02833`, `2510.02252`). |
| `Roboparty/legged_lab` | First-party metadata (`False`; based on `zitongbai/legged_lab`) | 32 | **Code shipped** | Isaac Lab 2.3.1 legged RL workspace. |
| `Roboparty/robolab` | First-party (`False`, `master` branch) | 43 | **Code shipped** | Isaac Lab tasks (`amp`, `beyondmimic`, `parkour`) linked from `RP1/README.md`. |
| `Roboparty/RP1` + RP1 Stack (`RP1_hardware`, `rp1_description`, `RP1_firmware`, `RP1_test`, `roboparty_deploy`, `roboparty_train`, `roboparty_navigation`, `roboparty_xr_teleop`, `roboparty_teleop_wam`, `roboparty_imu`, `roboparty_motors`, `roboparty_inference`, `roboparty_camera`, `roboparty_lidar`, `roboparty_capture`, `roboparty_joystick`, `roboparty_rp_server`, `roboparty_rp_head`, `roboparty_bms`, `roboparty_pmic`, `roboparty_charger`, `roboparty_rp1_3_pmic`, `roboparty_pnlink`, `roboparty_analyze`, `roboparty_onnxruntime`, `roboparty_base`, `roboparty_start`, `roboparty_description`, `roboparty_all`, `roboparty_example`, `roboparty_deb_template`, `Robo_OS`, `Robo-OS-imager`, `EtherCANFD`, `adbd4linux`, `robopi_TUI`, `robopi_addon`, `robopi_firmware`) | First-party (`False`, except `roboparty_rp1_3_pmic` internal fork of `roboparty_charger`) | `1,310` (`RP1`), `224` (`roboparty_train`), `102` (`roboparty_deploy`), `98` (`RP1_hardware`) | **Code & hardware assets shipped** + `roboparty.com/documents/roboto-01` (RP1 White Paper & docs) | Full-stack open-source humanoid RP1 (`24`/`28`/`30`/`42` DoF), ROS 2 deployment, Isaac Lab training, Linux BSP, `Robo_OS` (`RoboOS` Debian/Armbian OS for RK3588/Orin NX/A733). |
| `Roboparty/roboto_origin` + RPO Stack (`rpo_hardware`, `rpo_description`, `rpo_appearance`, `roboparty_firmware`, `roboparty_stm32_usbcan`, `dm_pd_optimizer`) | First-party (`False`) | `2,986` (`roboto_origin`), `167` (`rpo_hardware`), `23` (`rpo_description`) | **Code & hardware assets shipped** + `roboparty.com/documents/roboto-origin` | Open-source DIY humanoid RPO. Listed as `Sim2Real (ROBOTO_ORIGIN)` in `roboparty.com/documents/party-os?doc=introduction`, absent from `Party_OS/README.md`. |
| `Roboparty/ROMOMO` | First-party (`False`) | 35 | **Docs/specs & test reports only** (no firmware/source code) | Joint modules (`RMM10062`, `RMM6562`, `RMM8463`), CAN FD manual, host tool manual (`CERN-OHL-W-2.0` / `CC-BY-SA-4.0`). |
| `Roboparty/rp_dexhand` + `roboparty_dexhand`, `roboparty_dexhand_teleop`, `rphand_gesture_control`, `roboparty_dexhand_ros` *(retired)* | First-party (`False`) | `15` (`rp_dexhand`) | **Code, SDK & CAD/URDF/MJCF shipped** | RP Hand dexterous hand docs, CAN-FD C++/Python/ROS 2 SDK, gesture/skeleton teleop. |
| `Roboparty` Infra / Driver Forks (`14` repos) + `.github` | `fork=True` (14) + org profile (1) | `0–7` | **Forked dependency code shipped** | `rsl_rl` (`leggedrobotics/rsl_rl`), `create_ap` (`oblique/create_ap`), `roboparty_rdk` (`wentywenty/roboto_rdk`), `roboparty_image` (`wentywenty/roboto_image`), `igh-deb` (`wentywenty/igh-deb`), `libsoem` (`wentywenty/soem-deb`), `roboparty_build` (`armbian/build`), `firmware` (`armbian/firmware`), `SOEM` (`OpenEtherCATsociety/SOEM`), `Livox-SDK2` (`Livox-SDK/Livox-SDK2`), `OrbbecSDK_v2` (`orbbec/OrbbecSDK_v2`), `nlink_parser_ros2` (`T2HOPETECHNIK/nlink_parser_ros2`), `livox_ros_driver2` (`Livox-SDK/livox_ros_driver2`), `serial` (`wjwwood/serial`). |

### A3. External / Non-`Roboparty/*` Code Modules & Papers Referenced by Official Sources

| Item | Upstream / Author | Code vs. Paper/Page | Where Referenced & Status |
| --- | --- | --- | --- |
| **VIStream** | `CN-MingZheLiu/vistream` (`3`★) | **Code shipped** (`core/` source-only release `core-code-20261014`, excluding checkpoints/datasets) + `VIStream-paper.pdf` + website | Linked in `Roboparty/RP1/README.md` (ICRA paper); **absent** from `Party_OS/README.md`, `roboparty.com/documents/party-os`, and `lab.roboparty.com` (`/en/projects/vistream` is `404`). |
| **From Hitter to Player** (Table Tennis) | `arXiv:2610.14067` (ICRA) | **Paper-only** (no public code repo linked) | Linked in `Roboparty/RP1/README.md`; **absent** from `Party_OS/README.md` & `lab.roboparty.com`. |
| **RP_VLA / SNAP-RL** | `https://roboparty.com/articles/icra-2026-vla` | **Article/page-only** (no public repo shipped) | Official RoboParty news/tech article on ICRA 2026 VLA Challenge (shelf restocking & sorting). |
| **GVHMR** | `zju3dv/GVHMR` (`2,378`★) | **Code shipped** (external upstream) | Listed as a row inside `Party_OS/README.md` Motion Control dataset table (`mimic` mode, `arXiv:2409.06662`) & `hhtools` docs. |
| **MimicLite Submodule & Ecosystem Repos** | `EGalahad/mimic-lite` (`76`★), `EGalahad/any4hdmi` (`17`★), `EGalahad/sim2real` (`163`★), `Agent-3154/active-adaptation` (`20`★) | **Code shipped** (external author repos) | Actual code repositories behind `Roboparty/MimicLite`. |
| **External Foundations Referenced** | `LeCAR-Lab/BFM-Zero` (`851`★), `DavidSunok/CLEAR-LeWM` (`46`★), `mujocolab/mjlab` (`3,524`★) | **Code shipped** (external upstreams) | Referenced by `I-BFM` (`BFM-Zero`), `INTACT` (`CLEAR-LeWM`), and `PartyMimic`/`UFO`/`P-BFM` (`mjlab`). |

*(Total `Roboparty` public repos accounted for across A1 + A2: `10` core A1 repos [counting `MimicLite` meta-repo, `Party_OS` umbrella itself is the catalog repo] + `1` `Party_OS` umbrella + `75` additional A2 repos = **86** public repositories.)*

---

## 3. Bucket B: Third-Party Datasets & Parity vs. Ark Nexus (48-Dataset Catalog)

`Roboparty/Party_OS` (`README.md` and `README_zh.md`) catalogs **47** external datasets across 3 categories (`14` Motion Control + `19` Manipulation + `14` Agent), compared against **48** entries in Ark Nexus (`docs/wiki/datasets/humanoid-motion-and-manipulation-corpora.md` and `roadmap/README.md`):

1. **Motion Control (`14` in `Party_OS` vs. `15` in Ark Nexus)**:
   - Shared `14`: `AMASS`, `LAFAN1`, `BONES-SEED (SOMA)`, `100STYLE`, `Motion-X`, `PHUMA`, `GVHMR` *(monocular video tool listed in dataset table)*, `OMOMO`, `OmniContact`, `holosoma`, `PARC MS`, `Parkour Mocap` (`120 Hz`, `143` clips), `MotionDecode` (`120 Hz` G1 R2R), `any4hdmi collection` (HF collection).
   - **Exact discrepancy (`-1`)**: Ark Nexus includes **`HiPHI`** (Noitom Robotics optical Mocap of whole-body motion & object interaction, used in `MimicPortal` `HIPHI55`/`HIPHI51` training), which is **absent** from both `Party_OS/README.md` and `hhtools/docs/datasets.md`.
   - **`hhtools/docs/datasets.md` (`12` entries)**: Lists `12` motion datasets (omitting `Parkour Mocap`, `any4hdmi collection`, and `HiPHI`).
   - **Usage column divergence**: `Party_OS` marks `LAFAN1`, `BONES-SEED`, `100STYLE`, `MotionDecode` (held-out eval), and `any4hdmi` as used in Party OS; Ark Nexus `roadmap/README.md` marks `MimicPortal` on `LAFAN1`, `BONES-SEED`, and `100STYLE` only (whereas `MimicPortal` actually consumes `BONES-SEED`, `MotionDecode`, `HIPHI55`, `HIPHI51`, and `LAFAN1`).
2. **Manipulation (`19` in `Party_OS` == `19` in Ark Nexus — exact parity)**:
   - Cross-embodiment (`6`): `Open X-Embodiment`, `DROID`, `BridgeData V2`, `AgiBot World`, `RoboMIND`, `Galaxea Open-World`.
   - Humanoid (`3`): `Humanoid Everyday`, `GR00T X-Embodiment Sim`, `Unitree open datasets`.
   - Egocentric human & hand–object (`7`): `Ego4D`, `EgoDex`, `HOT3D`, `ARCTIC`, `OakInk2`, `DexYCB`, `GigaHands`.
   - Simulation benchmarks (`3`): `LIBERO`, `RoboCasa`, `BEHAVIOR-1K`.
3. **Agent (`14` in `Party_OS` == `14` in Ark Nexus — exact parity)**:
   - Task planning (`5`): `ALFRED`, `EgoPlan-Bench`, `RoboVQA`, `ShareRobot (RoboBrain)`, `EmbodiedBench`.
   - EQA (`2`): `EQA`, `OpenEQA`.
   - VLN (`4`): `R2R`, `RxR`, `VLN-CE`, `HM3D`.
   - 3D scene understanding (`3`): `ScanNet`, `ScanQA`, `SQA3D`.
4. **Additional Hugging Face Datasets Released by Party OS Projects (outside the 47-entry table)**:
   - `xuewang/UFO-MotionData` (`UFO`: 40 G1 / 55 RP1 / 56 RPO LaFAN motions), `HanSj77/I-BFM-166560M-replay-buffer` (`I-BFM`), `MasterYip/PredActor_Artifacts` (`PredActor`), `DavidSunok/SADL` (`SADL`), `INTACT-JEPA/INTACT` (`INTACT`), plus `RoboHome` (`20K+` scenes / `60K+` trajectories announced, HF badge `Coming soon`).

---

## 4. Bucket C: Roadmap-Only / Unshipped Items

Items present in `Party_OS/scripts/build_roadmap.py` and/or `roboparty.com/documents/party-os?doc=introduction` with no dedicated shipped code repo and no standalone paper/project page:

1. **Motion Control Infra**:
   - `Ego Humanoid` (robot-free human capture — roadmap-only placeholder).
   - `generate` (legacy label in `roboparty.com/documents/party-os?doc=introduction`; replaced by `RoboHome` in `Party_OS/scripts/build_roadmap.py` and `README.md`, whereas Ark Nexus maps `generate` to NVIDIA `Kimodo`).
   - `sim2real & real2sim` roadmap box (conceptually spanning `MimicLite`, `PartyMimic`, `UFO`, `roboparty_deploy`, `Scene2Sim`, `RoboRAS`, without a unified `Party_OS` module page).
2. **Interaction & Perception Infra**:
   - `Perceptive Loco` (stable perceptive locomotion — roadmap node; `P-BFM` & `robolab/parkour` address subsets, no standalone `Perceptive Loco` page).
   - `Perceptive Parkour · HSI` (human–scene interaction — roadmap-only placeholder).
   - `Object Interaction · HOI (High-dynamic: ball sports)` — roadmap-only in `Party_OS` (related to paper-only `arXiv:2610.14067` linked in `RP1/README.md`; low-dynamic carrying/moving is covered by `I-BFM`).
3. **Whole-Body Manipulation Infra**:
   - `VLA / WAM` (roadmap-only in `Party_OS`; RoboParty blog `articles/icra-2026-vla` describes `RP_VLA`/`SNAP-RL` with no public repo).
   - `Real2Sim2Real` (roadmap-only in `Party_OS` and `lab.roboparty.com` Infra banner; unlinked `Roboparty/Scene2Sim` and `Roboparty/RoboRAS` implement parts of this).
   - `Onboard Inference Infra` (roadmap-only node in `Party_OS`; partially backed by `roboparty_inference`, `roboparty_onnxruntime`, and `PredActor` 50 Hz Orin NX).
4. **Agentic Humanoid**:
   - `Multi-task Decomposition` (`Polling & RL + SFT`, `EQA & Task Planner`).
   - `Scene Semantics & Navigation` (`Agent VLN` — roadmap-only in `Party_OS`; external `CN-MingZheLiu/vistream` in `RP1/README.md` and `Roboparty/roboparty_navigation` are unlinked from `Party_OS`).
   - `Hardware Infra` (`Time sync · physical latency`).
   - `Loco / VLA Are Our Skills` (`roboparty_mcp` and `roboparty_skills` provide early MCP/skill scaffolding for RP1/RPO, not full VLA+Loco agent orchestration).
5. **Agent RSI System**:
   - `Agents Across the Company` (`Agent Tech · Agent Engineering · Agent Ops · Agent Company`) and `Plan -> Execute -> Verify` (`Values · Authorization · Oversight`) — organizational vision only (`Roboparty/LabWeft` provides an early local research-workspace tool).

---

## 5. Cross-Source Discrepancies Summary

1. **`Party_OS` GitHub vs. `roboparty.com/documents/party-os` (Stale Docs Portal)**:
   - `roboparty.com` docs were last updated in this area on `2026-10-20` and **omit** `PartyMimic` (`2026-11-07`), `SADL` (`2026-11-16`), and `RoboHome` (`2026-11-27`) from both its roadmap table (`generate` still shown instead of `RoboHome`) and its `Available Work` table / sidebar.
   - Conversely, `roboparty.com` `?doc=introduction` lists **`TeCH`** (`Paper (preview), demos`) and **`Sim2Real (ROBOTO_ORIGIN)`** (`Code, documentation`) as standalone `Available Work` rows, whereas `Party_OS/README.md` folds `TeCH` inside `UFO` and omits `roboto_origin` entirely.
   - `Party_OS/README.md` links `Know-how` to a login-gated Feishu URL (`302 -> accounts.feishu.cn`), while `roboparty.com` hosts the full public `Motion Control Know-How` (`zh` and `en`), which in turn is absent from `lab.roboparty.com`.
2. **`Party_OS` GitHub & `lab.roboparty.com` vs. `Roboparty/*` Org (`86` Repos) & `RP1/README.md`**:
   - Shipped RoboParty research/agent/Real2Sim repos **`Scene2Sim`**, **`RoboRAS`** (`arXiv:2612.12589`), **`LabWeft`**, **`roboparty_mcp`**, **`roboparty_skills`**, **`GMR`**, **`robolab`**, **`legged_lab`**, **`Robo_OS`**, plus **`RP1`** / **`roboto_origin`** / **`ROMOMO`** / **`rp_dexhand`** hardware-software stacks are public in `Roboparty/*` but unlisted in `Party_OS/README.md` and `lab.roboparty.com`.
   - `RP1/README.md` links external **`VIStream`** (`CN-MingZheLiu/vistream`) and paper-only **`From Hitter to Player`** (`arXiv:2610.14067`), neither of which appears in `Party_OS/README.md`, `roboparty.com/documents/party-os`, or `lab.roboparty.com`.
3. **RoboParty Originals vs. Forks vs. External Upstreams**:
   - `PredActor` (`ahead=0, behind=0` vs `MasterYip/PredActor`), `INTACT-JEPA` (diverged fork of `zju3dv/INTACT-JEPA`), and `SADL` (`behind=1` vs `zju3dv/SADL`) are `fork=True` mirrors of external academic repos, counted alongside their upstreams in `Party_OS/scripts/update_stars.py`.
   - `MimicLite` has `fork=False` in GitHub metadata but is a meta-repo whose code lives in external submodules (`EGalahad/mimic-lite`, `Agent-3154/active-adaptation`, `EGalahad/sim2real`, plus `EGalahad/any4hdmi`).
   - `GMR` and `legged_lab` have `fork=False` in GitHub metadata despite being derived from `YanjieZe/GMR` and `zitongbai/legged_lab`.
4. **Official Party OS Sources vs. Ark Nexus (`docs/wiki/` & `roadmap/`)**:
   - **Six modules named in Ark Nexus** (`PartyDojo`, `MotionBricks`, `GPC`, `SMP`, `MimicAll`, and `Kimodo` [`nv-tlabs/kimodo`]) **do not appear in any of the three official RoboParty Party OS sources** (`Party_OS` GitHub, `roboparty.com/documents/party-os`, `lab.roboparty.com`), nor on `/en/projects/*` (`404`).
   - **Dataset count**: Ark Nexus catalogs `48` datasets (`+ HiPHI`), whereas `Party_OS` catalogs `47` and `hhtools` lists `12`.
