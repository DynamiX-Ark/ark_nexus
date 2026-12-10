# Paper Metadata Receipt: RoboRAS (`arXiv:2612.12589v1`)

Sanitized bibliographic and provenance receipt created on `2026-12-10`. The full Stage 1 paper-body digest (manifold $\mathcal{M}$, Godambe sandwich covariance $V_s$, SAEP $K$, geometric lower bound $S_{\mathrm{LB}}^{\mathrm{geom}}$, and Tables 1–3) is archived in the immutable Stage 1 clipping:

- **Stage 1 Full Paper Digest**: [2026-12-10-party-os-roboras.md](../articles/2026-12-10-party-os-roboras.md)

## Bibliographic Metadata

- **Title**: *RoboRAS: A Unified Calibration and Domain Randomization System for Zero-Shot Sim-to-Real*
- **Authors**: Zengxiang Huang, Zhexiong Wang, Zhengyi Fang, Yuchen Bian, Hanbing Zhang, Qimai Yan, Guangxin Yang, Shengze Xu, Jianjie Chen, Haoyang Luo, Mingzhe Liu, Haifeng Zhang, Qiaozhi Wang
- **Affiliations**: RoboParty Lab, Tongji University (companion paper to `Roboparty/RoboRAS`)
- **Identifier / Date**: `arXiv:2612.12589v1` (`cs.RO`), submitted `2026-12-08`
- **URLs**:
  - Abstract: `https://arxiv.org/abs/2612.12589`
  - Full HTML (read in Stage 1): `https://arxiv.org/html/2612.12589v1`
  - PDF: `https://arxiv.org/pdf/2612.12589`
  - Code Repository: `https://github.com/Roboparty/RoboRAS` (`RoboRAS Non-Commercial Research License`)

## BibTeX

```bibtex
@misc{huang2026roborasunifiedcalibrationdomain,
      title={RoboRAS: A Unified Calibration and Domain Randomization System for Zero-Shot Sim-to-Real},
      author={Zengxiang Huang and Zhexiong Wang and Zhengyi Fang and Yuchen Bian and Hanbing Zhang and Qimai Yan and Guangxin Yang and Shengze Xu and Jianjie Chen and Haoyang Luo and Mingzhe Liu and Haifeng Zhang and Qiaozhi Wang},
      year={2026},
      eprint={2612.12589},
      archivePrefix={arXiv},
      primaryClass={cs.RO},
      url={https://arxiv.org/abs/2612.12589}
}
```

## Abstract & Verified Stage 1 Coverage Summary

- **Abstract Scope**: Introduces RoboRAS (*Robot Reality-Alignment System*), an end-to-end R2S2R calibration and tuning-free DR pipeline using only onboard sensors and planar ChArUco boards. Combines static product-manifold MAP + two-level Godambe covariance (eliminating posterior collapse and restoring 90% coverage from `<2%` to `93.3%`), discrete-delay + servo dynamic identification (`1.03 mrad` on RP1), and Sim-Admissible Equivalent Projection (SAEP, `140 -> 22` dims on RP1), cutting reprojection error up to `84%` and achieving `88%` zero-shot ACT pick-and-place success on AgileX Piper.
- **Stage 1 Digest Cross-Reference**: See [2026-12-10-party-os-roboras.md](../articles/2026-12-10-party-os-roboras.md) Section 3 for the static/dynamic factor graph formulas, SAEP projection, and Tables 1–3 benchmarks across Piper, Luna (RPW1), and humanoid RoboParty RP1.
