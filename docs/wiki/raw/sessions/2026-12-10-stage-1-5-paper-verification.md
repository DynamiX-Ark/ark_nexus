# Session Digest: Stage 1.5 Full-Paper Verification, Reconciliation & Wiki Cleanup (2026-12-10)

- **Date**: `2026-12-10`
- **Scope**: Multi-agent Stage 1.5 verification and reconciliation across `docs/wiki/` (Phase 1 audit, Phase 2 deep-read & reconciliation, Phase 3 stray-folder migration, hub updates, and `wiki_lint.py` verification).
- **Primary Sources Verified**: Full texts of `arXiv:2610.14067v1` (*From Hitter to Player*), `arXiv:2510.02252v1` (*GMR*), `arXiv:2505.02833v1` (*TWIST*), `RP1_White_Paper_EN.pdf` (58 pp. + 13 `roboto-01` portal docs), `arXiv:2603.15546v1` (*Kimodo*), `arXiv:2604.24833v1` (*MotionBricks*), `arXiv:2602.10106v2` (*EgoHumanoid V1*), and `arXiv:2609.37181v1` (*EgoHumanoid-V2*), plus reconciliation of 12 already-read Stage 1 papers and `raw/repos/2026-12-10-party-os-catalog.md`.

---

## 1. Phase 1 Audit Buckets

1. **Bucket A — Full Paper / Technical Report Already Read in Stage 1 (12 works across 11 project pages)**:
   - Reconciled without re-scraping into `docs/wiki/raw/papers/` and single-source `docs/wiki/sources/paper-*.md`:
     1. `i-bfm.md`: *I-BFM* (`arXiv:2610.06129v1`)
     2. `p-bfm.md`: *P-BFM* (`arXiv:2610.15833v1`)
     3. `predactor.md`: *PredActor* (`arXiv:2609.24840v3`)
     4. `mimic-lite.md`: *MimicLite* (`mimic-lite.pdf`, 19 pp.)
     5. `ufo-bfm.md` *(UFO)*: *UFO* (`UFO.pdf`, 24 pp.)
     6. `ufo-bfm.md` *(TeCH)*: *TeCH* (`TECH.pdf`, 10 pp.)
     7. `intact-jepa.md`: *INTACT* (`arXiv:2607.26056v2`, 15 pp.)
     8. `sadl.md`: *SADL* (`arXiv:2611.21596v1`, 49 pp.)
     9. `roboras.md`: *RoboRAS* (`arXiv:2612.12589v1`)
     10. `robohome-and-scene2sim.md` *(RoboHome)*: *RoboHome* (`arXiv:2611.37700v1`)
     11. `hhtools-and-retargeting.md` *(GVHMR)*: *GVHMR* (`arXiv:2409.06662v1`)
     12. `vistream.md` *(VIStream)*: *VIStream* (`VIStream-paper.pdf`)
2. **Bucket B — Existing Papers / Reports Deep-Read in Phase 2 (4 project pages / 6 sub-tracks -> 7 paper digests & source cards)**:
   - `vistream.md` -> **From Hitter to Player** (`arXiv:2610.14067v1` + project site; previously abstract-only).
   - `hhtools-and-retargeting.md` -> **GMR** (`arXiv:2510.02252v1`) + **TWIST** (`arXiv:2505.02833v1`) (previously `Roboparty/GMR/README.md`-only).
   - `roboparty-hardware-platforms.md` -> **RP1.3 White Paper** (`RP1_White_Paper_EN.pdf`, 58 pp. + `roboto-01` portal docs; previously overview/training/deployment slugs only).
   - `humanoid-research-tracks.md` -> **Kimodo** (`arXiv:2603.15546v1`), **MotionBricks** (`arXiv:2604.24833v1`), and **EgoHumanoid V1 & V2** (`arXiv:2602.10106v2`, `arXiv:2609.37181v1`) (previously unverified Ark Nexus names / `roadmap-only` slot).
3. **Bucket C — No Standalone Paper / Report Exists (Tool / Infra / Docs-Only)**:
   - `PartyMimic`, `Scene2Sim`, `hhtools`, `RP_VLA / SNAP-RL` (article-only), `LabWeft` (cites external *CORE-Bench* `arXiv:2409.11363`), `roboparty_mcp`, `roboparty_skills`, `roboto_origin`, `ROMOMO` (CAD/spec PDFs + Pre-DV docs), `rp_dexhand`, `robolab`, `roboparty_train`/`deploy`, `legged_lab`, and `roadmap-only` tracks (`GPC`, `SMP`, `PartyDojo`, `MimicAll`, `Perceptive Loco`, `Perceptive Parkour · HSI`, `VLA / WAM`, `Agentic Humanoid`, `Agent RSI`).

---

## 2. Phase 2 Key Paper Findings & Surfaced Discrepancies (`> [!WARNING]`)

- **From Hitter to Player (`arXiv:2610.14067v1`, `vistream.md`)**:
  - Three-stage separation on **Unitree G1** (`29`-DoF `50 Hz` `[512, 256, 128]` ELU motor $\pi_L$ `130-D` + model-based strike planner $\mathcal{P}$ over `9` `100 Hz` ball samples without spin/Magnus + `[256, 256, 128]` `21-D` `9`-region strategic PPO $\pi_H$). Simulation reaches `99.2%` legal first landings, `94.3%` within `30 cm`, `15.0 ± 8.4 cm` error; cross-play wins `88.9 ± 1.4%` vs Center, `81.9 ± 2.0%` vs Random, `73.1 ± 4.3%` vs Away.
  - **Discrepancy**: Paper reports **3** 11-point human–robot games (`11–4, 11–6, 11–9`) vs **4** on the website (`11:4, 11:5, 11:6, 11:7`) alongside conditional HW metrics (`69.3% <= 45 cm`, `36.7 ± 17.1 cm`); `RP1/README.md` cites it as `*ICRA*` under RP1 papers, whereas `arXiv:2610.14067v1` states no venue, uses Unitree G1 (not RP1), omits numeric PD gains/action scales, and keeps code `"Code Soon"`.
- **GMR (`arXiv:2510.02252v1`) & TWIST (`arXiv:2505.02833v1`) (`hhtools-and-retargeting.md`)**:
  - GMR combines non-uniform local scaling (with uniformly scaled root) and 2-stage **Mink** differential IK, achieving `100%` BeyondMimic G1 `sim2sim` survival on `20/21` LAFAN1 clips (beating PHC `60 cm` penetration and ProtoMotions leg self-intersection) and `74%/63%/25%` $N=20$ user-study preference vs PHC/ProtoMotions/Unitree. TWIST uses `>15,000` AMASS/OMOMO + `150` in-house MoCap clips with `RL+BC` distillation (`0.016 m` keybody error on 50 unseen clips; `120 -> 50 -> 1000 Hz` G1).
  - **Discrepancy**: `arXiv:2510.02252` benchmarks **only** `21` LAFAN1 BVH clips on `29`-DoF Unitree G1 in sim (no hardware, no `GMR_autoik`, no `GVHMR`, no `43`-DoF hands or `23`-DoF RPO), while `Roboparty/GMR` README omits paper-documented failures (`Dance 5` `51%` `sim2sim` from waist jumps; `Walk 2` frame `0` vs `7` `64% -> 100%` start-frame sensitivity) and TWIST's `~0.9 s` teleop lag and `5–10 min` G1 motor overheating.
- **RP1.3 White Paper (`RP1_White_Paper_EN.pdf`, `roboparty-hardware-platforms.md`)**:
  - Documents `24`-DoF (`39.1093 kg`) and `28`-DoF (`40.7264 kg`) URDF masses, `FAR` (`Pitch->Roll->Yaw`) `61 mm` hip offset, analytical closed-form parallel-ankle kinematics (`Eqs. 5–11`), 6/4/2-layer PCBs, `10,000 uF` MCAP, `4` CAN-FD `1/5 Mbit/s` buses, `13S2P 10 Ah` + `30 V` hot-swap (`>120 s`), `250/500 Hz` CAN/USB budgets, ROS 2 `KeepLast(1)`/`best_effort`, `50.0 Hz` `DepthProvider` (scoped to RPO parkour), and `~900 h` module-bench endurance (`120 h` arm swing, `8 h` cont / `>100 h` cum `60 kg` squatting, `2.5 kg` `125.7 min` / `3.5 kg` `120.0 min` / `5.5 kg` `10 min` short-duration arm loads).
  - **Discrepancies (5-point block)**: (1) `24/28/30/42` DoF vs only `24`-DoF wired end-to-end (`28`-DoF `policy.onnx` and `rp1_24dof/ufo` `FBcprAuxModel.onnx` missing; waist ROM `TBD`); (2) `250 Hz` packaged control vs `500 Hz` CAN/USB budget vs `1 kHz` calc, and `4` vs `5` CAN-FD channels; (3) `10 Ah ~500 Wh` vs `6 Ah` overview, `355.038/306.931 mm` sagittal URDF leg lengths vs `250/300 mm` overview, `3 kg` vs `2.5/3.5/5.5 kg` bench loads, `RK3588` vs `A733`/`Orin NX`; (4) `ROMOMO` `8462/8463/10062/5552` spec drift + `RP Hand` linkage vs worm-gear internal contradiction; (5) `Isaac Lab 3.0` / `Python 3.12` vs portal `2.3.2` / `Python 3.11`. Legacy `/docs/roboto-01/white-paper/intro/` redirects to root, and internal refs `[8, 14, 15, 21]` (`reliability_v1`) are unpublished.
- **Kimodo (`arXiv:2603.15546`), MotionBricks (`arXiv:2604.24833`), and EgoHumanoid / V2 (`arXiv:2602.10106`, `arXiv:2609.37181`) (`humanoid-research-tracks.md`)**:
  - **Kimodo** (`282M` 2-stage denoiser on `700 h` Rigplay, `2–5 s` offline DDIM on RTX 3090, `2.33–3.21 cm` error, G1 ProtoMotions Fig. 6) and **MotionBricks** (`350,180` clips + `BONES-SEED` `143,792`, `23.5M/50M/150M` VQ-VAE + Root + Pose, `2 ms` RTX 5090 / `5 ms` Jetson Orin ONNX/TRT, Smart Primitives, G1 SONIC) are external NVIDIA `upstream-fork` releases absent from Party OS (`404` on `lab.roboparty.com`) and without local Ark Nexus module code.
  - **EgoHumanoid V1** (`18-D @ 20 Hz` `GR00T-WBC`, MoGe+SD2.0, `31% -> 82%` unseen real-world $\pi_{0.5}$ co-training) & **V2** (`SONIC` `64-D` token + offline `H -> H+K -> H+K+D_s` alignment on `345,080` BONES-SEED pairs, `51.67%` zero-shot mean score at `76.36%` lower labor) are external OpenDriveLab lines.
  - **Discrepancy**: Party OS `Ego Humanoid` (`无本体数采（Ego Humanoid）`) is an unlinked `roadmap-only` placeholder with zero citations to OpenDriveLab (`/en/projects/egohumanoid` `404`).

---

## 3. Repository & Structural Reconciliations

- **`raw/papers/` & `sources/` Reconciliation**: `19` paper receipts created under `docs/wiki/raw/papers/` (`12` Stage 1 + `7` Phase 2) paired 1-to-1 with `19` strictly single-source `docs/wiki/sources/paper-*.md` episodic cards (`literature-claim`).
- **Datasets & Embodiments Additions**:
  - `docs/wiki/datasets/humanoid-motion-and-manipulation-corpora.md` (`maturity: "third-party-dataset"`, preserving `code-inspected` Lumo tables) gained a strict external benchmark boundary and full `14`-row Agentic / EQA / VLN / 3D Scene table (`ALFRED`, `EgoPlan-Bench`, `RoboVQA`, `ShareRobot/RoboBrain`, `EmbodiedBench`, `EQA`, `OpenEQA`, `R2R`, `RxR`, `VLN-CE`, `HM3D`, `ScanNet`, `ScanQA`, `SQA3D`).
  - `docs/wiki/embodiments/unitree-g1-and-rp1.md` (`maturity: "hardware-target"`, preserving `code-inspected` MJCF/checkpoint tables) gained `literature-claim` RP1 / RP1 Pro / RPO / `DH116S` hardware specs and the 7-row G1 vs RP1 controller convention table.
- **Stray-Folder Migration (`overview/` + `systems/` -> `concepts/`)**:
  - Moved `docs/wiki/overview/party-os-map.md` and `docs/wiki/systems/{party-infra,system-0-physical-control,system-1-reusable-skills,system-2-task-intelligence}.md` into `docs/wiki/concepts/`, removed the empty `overview/` and `systems/` directories, updated cross-links/YAML `relations:`/`sources_read:` across the 5 pages, `overview.md`, `projects/humanoid-research-tracks.md`, and `index.md`, and updated stale notes on `From Hitter to Player`, `GMR/TWIST`, `RP1.3 White Paper`, `Kimodo`, `MotionBricks`, and `EgoHumanoid`.
  - Confirmed `docs/wiki/handoffs/` contains only `mimic-portal-to-rl-deploy.md` and `motion-studio-to-mimic-portal.md`, and preserved user edits in `architecture.canvas`, `dashboard.base`, `humanoid-control-know-how.canvas`, and `raw/README.md`.
