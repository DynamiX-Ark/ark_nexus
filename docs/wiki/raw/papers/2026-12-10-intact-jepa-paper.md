# Paper Metadata Receipt: INTACT (`arXiv:2607.26056v2`)

Sanitized bibliographic and provenance receipt created on `2026-12-10`. The full Stage 1 paper-body digest (Sections I–IV, `18.03M+2.91M` backbone/operator counts, Piper `ClickBell` Section IV-F, E1/E5 tables, and CKA `r=0.988`) is archived in the immutable Stage 1 clipping:

- **Stage 1 Full Paper Digest**: [2026-12-10-party-os-intact-jepa.md](../articles/2026-12-10-party-os-intact-jepa.md)

## Bibliographic Metadata

- **Title**: *INTACT: Isomorphic Intent-to-Action Learning for Search-Free World Models*
- **Authors**: Junhan Sun, Qizhao Geng, Jiawei Du, Haoyan Xu, Yuchen Wang, Mingzhe Liu, Qiaozhi Wang, Guangxin Yang, Zengxiang Huang, Haoyang Luo, Jianjie Chen, Haifeng Zhang, Zhengdong Hong, Jingjing Wang, Yuke Zhu, Yigui Feng, Zhexiong Wang, Fanrong Dong, Hao Zhao, Guofeng Zhang
- **Affiliations**: Zhejiang University (CAD&CG), RoboParty Lab, Tsinghua University (AIR), InSpatio
- **Identifier / Date**: `arXiv:2607.26056v2` (`cs.RO`), `v1` submitted `2026-07-28`, `v2` revised `2026-12-03` (`15` pages, `8` figures)
- **URLs**:
  - Abstract: `https://arxiv.org/abs/2607.26056`
  - Full HTML (read in Stage 1): `https://arxiv.org/html/2607.26056`
  - PDF: `https://arxiv.org/pdf/2607.26056`
  - Project Page: `https://zju3dv.github.io/INTACT-JEPA/`
  - Code Repositories: `https://github.com/zju3dv/INTACT-JEPA` (active upstream, `MIT`), `https://github.com/Roboparty/INTACT-JEPA` (frozen `v1` preview fork)

## BibTeX

```bibtex
@misc{sun2026intactisomorphicintenttoactionlearning,
      title={INTACT: Isomorphic Intent-to-Action Learning for Search-Free World Models},
      author={Junhan Sun and Qizhao Geng and Jiawei Du and Haoyan Xu and Yuchen Wang and Mingzhe Liu and Qiaozhi Wang and Guangxin Yang and Zengxiang Huang and Haoyang Luo and Jianjie Chen and Haifeng Zhang and Zhengdong Hong and Jingjing Wang and Yuke Zhu and Yigui Feng and Zhexiong Wang and Fanrong Dong and Hao Zhao and Guofeng Zhang},
      year={2026},
      eprint={2607.26056},
      archivePrefix={arXiv},
      primaryClass={cs.RO},
      url={https://arxiv.org/abs/2607.26056}
}
```

## Abstract & Verified Stage 1 Coverage Summary

- **Abstract Scope**: Trains a parameter-shared conditional action-law operator $G_\eta$ over a four-slot input grammar $[z_s; m; z_s \odot m; A_\omega(a_s^-)]$ jointly with a JEPA forward world model under both local transition intents ($m_s^{\mathrm{local}} = z_{s+1} - z_s$) and terminal goal intents ($m_s^{\mathrm{goal}} = \operatorname{sg}(z_g) - z_s$) without endpoint-matching losses. Achieves `95.61 ± 0.59%` Direct macro SR (`3.9–4.8 ms` planner latency, `~300x` faster than CEM) and `96.58 ± 0.44%` Guarded A across 4 LeWM visual-control tasks, plus `24/40` (`60%`) zero-shot success on unseen real AgileX Piper `ClickBell` scenes.
- **Stage 1 Digest Cross-Reference**: See [2026-12-10-party-os-intact-jepa.md](../articles/2026-12-10-party-os-intact-jepa.md) Sections 1–3 for `v1` vs `v2` divergence (`Roboparty/INTACT-JEPA` vs `zju3dv/INTACT-JEPA`), full E1/E5 and `CLEAR-LeWM` benchmarks, and non-humanoid grounding boundaries.
