---
title: "Comparison: SuperMimic vs. PartyMimic vs. DobotMimic (Dobot Lumo)"
type: comparison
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
sources:
  - "../sources/org-baseline-2026-12-07.md"
related_adrs: []
relations:
  applies_to:
    - "../embodiments/lumo-29dof.md"
  validates:
    - "../projects/mimic-portal.md"
  depends_on:
    - "../datasets/humanoid-motion-and-manipulation-corpora.md"
---

# Comparison: SuperMimic vs. PartyMimic vs. DobotMimic (Dobot Lumo)

Systematic comparison of whole-body tracking recipes in [MimicPortal](../projects/mimic-portal.md) across **137 evaluated models** and **126 paired ablations** on the 29-DoF [Dobot Lumo](../embodiments/lumo-29dof.md).

## Evaluation Protocol & Controlled Conditions

- **Simulation setup**: Fixed-physics evaluation on **110 held-out test clips** (`0.88 h` covering flat-ground locomotion, jumping, and ground-to-stand) at **200 Hz physics** and **50 Hz control** (`CONTROL_DT = 0.02 s`), reset to reference frame 0 with action delay, domain randomization, and assist forces disabled.
- **Pass criteria**: Every control step of all `N - 1` steps must satisfy pelvis height deviation `<= 0.20 m`, projected gravity z-component difference `<= 0.8`, finite states/actions, and per-step 29-joint RMSE `<= 0.30 rad`.
- **Error aggregation**: RMSE metrics are averaged over the **51-clip common-pass set** across all 137 evaluated models.

## Measured Metrics / Tradeoff Matrix

| Method | Training Time (vs SuperMimic) | Pass Rate (110 clips) | Link Pos RMSE (mm) | Root Pos RMSE (mm) | Link Ori RMSE (rad) | Root Ori RMSE (rad) | Joint RMSE (rad) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| **SuperMimic** | `212.3 min` (`—`) | `93 / 110` | `118.1` | `116.8` | `0.0853` | `0.0510` | `0.0626` |
| **PartyMimic** | **`98.3 min` (`-53.7%`)** | **`96 / 110`** | `162.8` | `162.0` | **`0.0493`** | **`0.0221`** | **`0.0316`** |
| **DobotMimic** | `191.8 min` (`-9.7%`) | `95 / 110` | **`64.4`** | **`58.9`** | `0.0751` | `0.0438` | `0.0556` |

- **DobotMimic vs SuperMimic**: Link position RMSE `-45.5%` (`64.4` vs `118.1 mm`), Root position RMSE `-49.5%` (`58.9` vs `116.8 mm`), training time `-9.7%`, `+2` passed clips (`95/110` vs `93/110`).
- **DobotMimic vs PartyMimic**: Link position RMSE `-60.5%` (`64.4` vs `162.8 mm`), Root position RMSE `-63.6%` (`58.9` vs `162.0 mm`); PartyMimic trains faster (`-53.7%` vs SuperMimic) with lower orientation and joint-angle RMSE.

## Key Ablation Takeaways (10 Categories, 126 Paired Ablations)

| Category | Measured Impact on Lumo |
| --- | --- |
| **Execution Speedup** | Batched FK and reward computation cuts runtime by `-63.7%`; full Actor update graph capture cuts `-38.0%` (`+21.4 mm` test link RMSE tradeoff). |
| **Training Budget** | Halving Actor & World Model batch size (`4096 -> 2048`) saves `-47.1%` time but adds `+29.2 mm` test link RMSE—optimize execution before shrinking batch size. |
| **Reference & Observations** | Adding future or history root orientation cuts test link RMSE by `-230.3 mm` / `-225.4 mm`; keeping Critic relative-position features improves tracking. |
| **World Model** | Velocity-delta integration adds `+27.0 mm` link RMSE; restoring error scaling recovers `-20.1 mm`. |
| **Networks & Normalization** | LayerNorm on Actor/Critic cuts test link RMSE by `-43.8 mm`; GELU in World Model and termination head cuts `-10.1 mm` (in the ref-skip config). |
| **Optimizer & LR Schedule** | Keep Actor LR scheduling for both Adam and Muon; switching Critic alone to full Adam adds `+41.6 mm` test link RMSE. |
| **Tracking Rewards** | Raising pelvis position weight (`0.5 -> 1.0`) lowers Root/Link RMSE by `-21.5 mm` / `-19.3 mm`. |
| **Randomization & Latency** | Add domain randomization and action delay matched to deployment targets, and evaluate under matching perturbations. |

## High-Dynamic Flips & Push Robustness

- **Somersault specialists** (30k checkpoints fine-tuned for 3,000 Actor updates on 407 flip clips, evaluated on 77 flat-ground flip clips without the 0.30 rad step cap):
  - SuperMimic: `56/77` complete flips, `72/77` full-length tracking.
  - DobotMimic: `51/77` complete flips, `67/77` full-length tracking.
  - PartyMimic: `50/77` complete flips, `64/77` full-length tracking.
- **Disturbance & self-recovery (`Stable DobotMimic`)**: Recovers from lateral-flip instability and withstands `0.2 s` `+X` torso pushes across `100 / 400 / 700 / 1,000 N` (returning near reference trajectory after `100 N` and recovering from falls at `700 N` and `1,000 N` in simulation).
