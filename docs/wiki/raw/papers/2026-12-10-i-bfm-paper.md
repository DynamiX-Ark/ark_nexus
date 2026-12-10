# Paper Metadata Receipt: I-BFM (`arXiv:2610.06129v1`)

Sanitized bibliographic and provenance receipt created on `2026-12-10`. The full Stage 1 paper-body digest (Sections I–VI, Appendix A, equations, benchmarks, and discrepancies) is archived in the immutable Stage 1 clipping:

- **Stage 1 Full Paper Digest**: [2026-12-10-party-os-i-bfm.md](../articles/2026-12-10-party-os-i-bfm.md)

## Bibliographic Metadata

- **Title**: *I-BFM: Reward-Conditioned Robust Humanoid Interaction via Unsupervised Reinforcement Learning*
- **Authors**: Ziqi Han, Yitang Li, Junhan Sun, Fanrong Dong, Yaojie Shen, Lei Ye, Zetong Jing, Yongqi Zhang, Yiming Zhang, Xue Wang, Hao Zhao
- **Affiliations**: Tongji University, Tsinghua University, Zhejiang University, Harbin Institute of Technology, ShanghaiTech University, RoboParty Lab
- **Identifier / Date**: `arXiv:2610.06129v1` (`cs.RO`), submitted `2026-10-05` (`9` pages including appendix)
- **URLs**:
  - Abstract: `https://arxiv.org/abs/2610.06129`
  - Full HTML (read in Stage 1): `https://arxiv.org/html/2610.06129`
  - PDF: `https://arxiv.org/pdf/2610.06129`
  - Project Page: `https://iamhardworking.github.io/I-BFM/`
  - Code Repository: `https://github.com/Roboparty/I-BFM-Code` (`CC BY-NC 4.0`)

## BibTeX

```bibtex
@misc{han2026ibfmrewardconditionedrobusthumanoid,
      title={I-BFM: Reward-Conditioned Robust Humanoid Interaction via Unsupervised Reinforcement Learning},
      author={Ziqi Han and Yitang Li and Junhan Sun and Fanrong Dong and Yaojie Shen and Lei Ye and Zetong Jing and Yongqi Zhang and Yiming Zhang and Xue Wang and Hao Zhao},
      year={2026},
      eprint={2610.06129},
      archivePrefix={arXiv},
      primaryClass={cs.RO},
      url={https://arxiv.org/abs/2610.06129}
}
```

## Abstract & Verified Stage 1 Coverage Summary

- **Abstract Scope**: Introduces I-BFM, an unsupervised RL behavioral foundation model for humanoid–object interaction over coupled humanoid/object/contact state $s_t = (s_t^{\mathrm{hum}}, s_t^{\mathrm{obj}}, s_t^{\mathrm{con}}, s_t^{\mathrm{id}})$ using Forward–Backward representations and the spherical log-map Local–Goal Objective Geometry Operator (LOGO), enabling zero-shot reward inference across Carry, Push, Kick, goal reaching, motion tracking, and multi-phase task chaining on Unitree G1 (`94.3%` nominal Carry SR, `89.3%` after pelvis perturbation falls).
- **Stage 1 Digest Cross-Reference**: See [2026-12-10-party-os-i-bfm.md](../articles/2026-12-10-party-os-i-bfm.md) Sections 3–5 for the exact LOGO equations ($\beta=0.005$), `256-D` hypersphere ($r=16$), G1 `29`-DoF / RP1 `28`-DoF grounding, Table I/II simulation numbers, and paper-vs-website/prose discrepancies (`0.11 m` vs `0.15 m` $E_{\mathrm{obj}}$; Push/Kick website vs Table I).
