# Paper Metadata Receipt: GVHMR (`arXiv:2409.06662v1`)

Sanitized bibliographic and provenance receipt created on `2026-12-10`. The full Stage 1 paper-body digest (Gravity-View axes, 12-layer RoPE Transformer, `46.0 s` preprocessing + `0.28 s` core timing, and Tables 1–2) is archived in the immutable Stage 1 clipping:

- **Stage 1 Full Paper Digest**: [2026-12-10-party-os-hhtools-and-retargeting.md](../articles/2026-12-10-party-os-hhtools-and-retargeting.md)

## Bibliographic Metadata

- **Title**: *World-Grounded Human Motion Recovery via Gravity-View Coordinates*
- **Authors**: Zehong Shen, Huaijin Pi, Yan Xia, Zhi Cen, Sida Peng, Zechen Hu, Hujun Bao, Ruizhen Hu, Xiaowei Zhou
- **Affiliations**: Zhejiang University (CAD&CG), Shenzhen University
- **Identifier / Date / Venue**: `arXiv:2409.06662v1` (`cs.CV`), submitted `2024-09-10`; accepted at **SIGGRAPH Asia 2024** (Conference Track), DOI `10.1145/3680528.3687565`
- **URLs**:
  - Abstract: `https://arxiv.org/abs/2409.06662`
  - Full HTML (read in Stage 1): `https://arxiv.org/html/2409.06662v1`
  - PDF: `https://arxiv.org/pdf/2409.06662`
  - Project Page: `https://zju3dv.github.io/gvhmr`
  - Code Repository: `https://github.com/zju3dv/GVHMR` (ZJU CAD&CG non-commercial research license)

## BibTeX

```bibtex
@inproceedings{shen2024worldgroundedhumanmotion,
      title={World-Grounded Human Motion Recovery via Gravity-View Coordinates},
      author={Zehong Shen and Huaijin Pi and Yan Xia and Zhi Cen and Sida Peng and Zechen Hu and Hujun Bao and Ruizhen Hu and Xiaowei Zhou},
      booktitle={SIGGRAPH Asia 2024 Conference Papers},
      year={2024},
      doi={10.1145/3680528.3687565},
      eprint={2409.06662},
      archivePrefix={arXiv},
      primaryClass={cs.CV},
      url={https://arxiv.org/abs/2409.06662}
}
```

## Abstract & Verified Stage 1 Coverage Summary

- **Abstract Scope**: Recovers world-grounded SMPL-X human motion from monocular video without autoregressive drift by predicting per-frame poses in a unique **Gravity-View (GV)** coordinate system defined by world gravity and camera view direction, transforming back to world coordinates via estimated camera rotations (DPVO / SimpleVO / GT gyro). Trains a 12-layer RoPE Relative Transformer (`512` dim, `8` heads, `L=120`) on AMASS, BEDLAM, H36M, and 3DPW, achieving `78.8 / 126.3 mm` (`WA/W-MPJPE_100`) on RICH and `111.0 / 276.5 mm` on EMDB-2 (`0.28 s` core network + `46.0 s` preprocessing for 1430 frames on RTX 4090).
- **Stage 1 Digest Cross-Reference**: See [2026-12-10-party-os-hhtools-and-retargeting.md](../articles/2026-12-10-party-os-hhtools-and-retargeting.md) Section 5 for full GV axis equations, component runtime breakdown, Tables 1–2 benchmarks, and Section 3 for its Video-to-Motion integration inside `Roboparty/human-humanoid-tools`.
