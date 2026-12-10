# Paper Metadata Receipt: SADL (`arXiv:2611.21596v1`)

Sanitized bibliographic and provenance receipt created on `2026-12-10`. The full Stage 1 paper-body digest (Section 3 `F_exc`/`F_tr`/`F_reg`, Table 7 hyperparameters, Tables 1 and 5, Section 4.6 image/SSL results, and `TRAINING.md` drift) is archived in the immutable Stage 1 clipping:

- **Stage 1 Full Paper Digest**: [2026-12-10-party-os-sadl.md](../articles/2026-12-10-party-os-sadl.md)

## Bibliographic Metadata

- **Title**: *SADL: On the Demand-Supply Geometry of Representation Collapse*
- **Authors**: Junhan Sun, Yigui Feng, Mingzhe Liu, Haoyan Xu, Lei Ye, Ziqi Han, Hanru Bai, Yanzhao Zhang, Hao Zhao, Guofeng Zhang
- **Affiliations**: Zhejiang University (CAD&CG), RoboParty Lab, Alibaba Group, Tsinghua University (AIR), InSpatio
- **Identifier / Date**: `arXiv:2611.21596v1` (`cs.LG`), submitted `2026-11-16` (`49` pages including references and appendices)
- **URLs**:
  - Abstract: `https://arxiv.org/abs/2611.21596`
  - Full HTML (read in Stage 1): `https://arxiv.org/html/2611.21596`
  - PDF: `https://arxiv.org/pdf/2611.21596`
  - Project Page: `https://zju3dv.github.io/SADL/`
  - Code Repositories: `https://github.com/zju3dv/SADL` (active upstream, `MIT`), `https://github.com/Roboparty/SADL` (`behind=1` mirror)

## BibTeX

```bibtex
@misc{sun2026sadldemandsupplygeometryrepresentation,
      title={SADL: On the Demand-Supply Geometry of Representation Collapse},
      author={Junhan Sun and Yigui Feng and Mingzhe Liu and Haoyan Xu and Lei Ye and Ziqi Han and Hanru Bai and Yanzhao Zhang and Hao Zhao and Guofeng Zhang},
      year={2026},
      eprint={2611.21596},
      archivePrefix={arXiv},
      primaryClass={cs.LG},
      url={https://arxiv.org/abs/2611.21596}
}
```

## Abstract & Verified Stage 1 Coverage Summary

- **Abstract Scope**: Diagnoses representation collapse in BatchNorm-projected JEPAs where shared initialization components fall into the projector Jacobian null space, starving the encoder $H$ of post-projector regularizer gradients. Proposes Supply And Demand Loss (SADL), matching encoder supply capacity $k = \min\{k_{\mathrm{exc}}, k_{\mathrm{tr}}\}$ to detached projector demand capacity $q = \sqrt{q_{\mathrm{reg}} q_{\mathrm{exc}}}$ via a one-sided penalty with zero extra parameters or inference changes—cutting 10-seed collapse in `LeWM` and `INTACT` from `50%` to `0%`, boosting `erank(H)` `3.4–6.4x`, and improving `Imagenette`, `ImageNet-LT`, `VICReg`, and `BYOL`.
- **Stage 1 Digest Cross-Reference**: See [2026-12-10-party-os-sadl.md](../articles/2026-12-10-party-os-sadl.md) Sections 1–3 for exact `F_exc`/`F_tr`/`F_reg` formulas, Table 7 vs `TRAINING.md` `SIGReg` weight mismatch (`0.03` vs `0.015`), checkpoint rescue results, and `CLEAR-LeWM v1.0.0` reruns.
