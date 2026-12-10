# Paper Metadata Receipt: P-BFM (`arXiv:2610.15833v1`)

Sanitized bibliographic and provenance receipt created on `2026-12-10`. The full Stage 1 paper-body digest (Sections 1–6, Appendix A.1–A.12, equations, architecture sizes, and Tables 1, 2, 11) is archived in the immutable Stage 1 clipping:

- **Stage 1 Full Paper Digest**: [2026-12-10-party-os-p-bfm.md](../articles/2026-12-10-party-os-p-bfm.md)

## Bibliographic Metadata

- **Title**: *P-BFM: Perceptive Behavioral Foundation Models for Humanoid Control via Unsupervised Reinforcement Learning*
- **Authors**: Xue Wang, Yitang Li, Yiming Zhang, Siqin Wang, Junhan Sun, Zhihao Liu, Yaojie Shen, Jingbo Yuan, Hao Zhao, Qingdu Li
- **Affiliations**: University of Shanghai for Science and Technology, RoboParty Lab, Tsinghua University, Zhejiang University, Harbin Institute of Technology
- **Identifier / Date**: `arXiv:2610.15833v1` (`cs.RO`), submitted `2026-10-11` (ICLR 2027 submission noted in `Roboparty/Party_OS`)
- **URLs**:
  - Abstract: `https://arxiv.org/abs/2610.15833`
  - Full HTML (read in Stage 1): `https://arxiv.org/html/2610.15833`
  - PDF: `https://arxiv.org/pdf/2610.15833`
  - Project Page: `https://roboparty.github.io/P-BFM/`
  - Code Repository: `https://github.com/Roboparty/P-BFM` (`CC BY-NC 4.0`)

## BibTeX

```bibtex
@misc{wang2026pbfmperceptivebehavioralfoundation,
      title={P-BFM: Perceptive Behavioral Foundation Models for Humanoid Control via Unsupervised Reinforcement Learning},
      author={Xue Wang and Yitang Li and Yiming Zhang and Siqin Wang and Junhan Sun and Zhihao Liu and Yaojie Shen and Jingbo Yuan and Hao Zhao and Qingdu Li},
      year={2026},
      eprint={2610.15833},
      archivePrefix={arXiv},
      primaryClass={cs.RO},
      url={https://arxiv.org/abs/2610.15833}
}
```

## Abstract & Verified Stage 1 Coverage Summary

- **Abstract Scope**: Factorizes perceptive whole-body humanoid control into a terrain-agnostic Forward–Backward intent space $B_\phi$ (trained with only `40` flat-ground LaFAN motions as behavioral prompts) and a terrain-aware perceptive policy conditioned on onboard depth (`8x18x32` on G1, RealSense D435i) plus Explicit Root Instructions (ERI) separating global heading/planar velocity from whole-body behavior.
- **Stage 1 Digest Cross-Reference**: See [2026-12-10-party-os-p-bfm.md](../articles/2026-12-10-party-os-p-bfm.md) Sections 3–5 for network dimensions (`B`, `F`, `Q_D`, `Q_A`, `Q_H`, `Q_V`, CNN-GRU depth encoder, `721 -> 512 -> 256 -> 3` velocity estimator), `1,209-D` privileged observations, G1/RP1 grounding, and Tables 1, 2, and 11 benchmarks.
