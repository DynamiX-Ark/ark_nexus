# Paper Metadata Receipt: VIStream (`VIStream-paper.pdf`)

Sanitized bibliographic and provenance receipt created on `2026-12-10`. The full Stage 1 paper-body digest (calibration/admissibility/integration equations, 17-sequence EuRoC + TUM-VI cohort CI bounds, Oxford Spires, and Table III/IV KITTI comparisons) is archived in the immutable Stage 1 clipping:

- **Stage 1 Full Paper Digest**: [2026-12-10-party-os-vistream.md](../articles/2026-12-10-party-os-vistream.md)

## Bibliographic Metadata

- **Title**: *VIStream: Bringing Inertial Sensing to Streaming Geometric Foundation Models*
- **Author Attribution**: Listed as *Anonymous Authors* on page 1 of `VIStream-paper.pdf`; repository and website published by `CN-MingZheLiu` (`Roboparty/RP1/README.md` cites *Mingzhe Liu. ICRA*)
- **Identifier / Venue**: Preprint / submission manuscript `VIStream-paper.pdf` (cited as *ICRA* in `Roboparty/RP1/README.md`; `core-code-20261014` release)
- **URLs**:
  - Paper PDF (read in Stage 1): `https://cn-mingzheliu.github.io/vistream/assets/VIStream-paper.pdf`
  - Project Website: `https://cn-mingzheliu.github.io/vistream/`
  - Code Repository: `https://github.com/CN-MingZheLiu/vistream` (`core-code-20261014`, source-only release)

## BibTeX

```bibtex
@unpublished{liu2026vistreambinginginertialsensing,
      title={VIStream: Bringing Inertial Sensing to Streaming Geometric Foundation Models},
      author={Mingzhe Liu and {Anonymous Authors in PDF}},
      year={2026},
      note={Manuscript VIStream-paper.pdf (cited as ICRA in Roboparty/RP1 README)},
      url={https://cn-mingzheliu.github.io/vistream/assets/VIStream-paper.pdf}
}
```

## Abstract & Verified Stage 1 Coverage Summary

- **Paper Scope**: Augments a frozen streaming visual geometric foundation model (`LingBot-Map`) with a frozen monocular visual–inertial expert (`ORB-SLAM3`) without retraining either model. Aligns frames via $T_{WC,t}^e = T_{WB,t}^e T_{BC}$, fixes persistent metric scale $g_0 = 1/s_0$ from median depth-log ratios ($>=32$ pixels, confidence $>=1.5$, MAD $<=\log 1.5$), admits expert rotation/translation increments under kinematic/depth thresholds, and falls back component-wise to visual increments during resets. Across `17` EuRoC + TUM-VI sequences (`51` runs, `126,045` frames), cuts mean Sim(3) ATE by `64.97%` (`2.0764 -> 0.7274 m`), cuts persistent-vs-epoch-local scale Sim(3) ATE by `41.32%`, and cuts SE(3) ATE by `69.33%`.
- **Stage 1 Digest Cross-Reference**: See [2026-12-10-party-os-vistream.md](../articles/2026-12-10-party-os-vistream.md) Section 2 for full scale/admission equations, `H20-3e` throughput (`1.527–1.557` outputs/s vs `20 Hz` Oxford input), `paper-cohort.json` CIs, and `kitti-results.json` vs Table III notes.
