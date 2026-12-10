# Paper Metadata Receipt: MimicLite (`mimic-lite.pdf`)

Sanitized bibliographic and provenance receipt created on `2026-12-10`. The full Stage 1 technical report digest (Sections 1–6, Tables 1–2, Figures 1, 2, 5, 6–15, and ecosystem cross-checks) is archived in the immutable Stage 1 clipping:

- **Stage 1 Full Paper Digest**: [2026-12-10-party-os-mimic-lite.md](../articles/2026-12-10-party-os-mimic-lite.md)

## Bibliographic Metadata

- **Title**: *MimicLite: Efficient and Effective General Humanoid Motion Tracking*
- **Author Attribution**: RoboParty Lab (`Roboparty/MimicLite` / `EGalahad/mimic-lite`)
- **Identifier / Date**: Technical report `mimic-lite.pdf` (`19` pages, `23.99 MB`), last updated `2026-07-16`
- **URLs**:
  - Technical Report PDF (read in Stage 1): `https://github.com/Roboparty/MimicLite/raw/main/mimic-lite.pdf`
  - Meta-Repository: `https://github.com/Roboparty/MimicLite` (`GPL-3.0-or-later`)
  - Training Repo: `https://github.com/EGalahad/mimic-lite`
  - RoboParty Lab Page: `https://lab.roboparty.com/en/projects/mimiclite`

## BibTeX

```bibtex
@techreport{roboparty2026mimiclite,
      title={MimicLite: Efficient and Effective General Humanoid Motion Tracking},
      author={{RoboParty Lab}},
      institution={RoboParty Lab},
      year={2026},
      month={jul},
      note={Technical report, 19 pages},
      url={https://github.com/Roboparty/MimicLite/raw/main/mimic-lite.pdf}
}
```

## Abstract & Verified Stage 1 Coverage Summary

- **Report Scope**: Addresses the compute bottleneck of general humanoid motion tracking (`~21,000 GPU-h` for `SONIC`) through `mjlab` GPU-native simulation (`82.3 kFPS/GPU` on RTX 4090, `91.8 kFPS/GPU` on H200), `torch.compile` transform/error kernel fusion, rank-sharded FP16 motion loading over `any4hdmi` `qpos` files, `0.4 m` root-drift truncation with value bootstrapping, and `PPO` / `PPO-ROA` (`Train -> Adapt -> Finetune`) training (`11.88 / 23.60 / 111.85 GPU-h` for Small/Base/Huge), enabling `50 Hz` (`0.08 s` lookahead) Unitree G1 PICO teleoperation and dynamic motion tracking.
- **Stage 1 Digest Cross-Reference**: See [2026-12-10-party-os-mimic-lite.md](../articles/2026-12-10-party-os-mimic-lite.md) Sections 3–4 for Tables 1–2, width/depth/env scaling ablations, Section 6 qualitative hardware limits, and `sim2real` `MotionDecode` leaderboard metrics.
