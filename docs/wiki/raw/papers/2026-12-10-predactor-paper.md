# Paper Metadata Receipt: PredActor (`arXiv:2609.24840v3`)

Sanitized bibliographic and provenance receipt created on `2026-12-10`. The full Stage 1 paper-body digest (Sections 3–4, Appendices A–D, equations, observation/state contracts, and Tables 2–4) is archived in the immutable Stage 1 clipping:

- **Stage 1 Full Paper Digest**: [2026-12-10-party-os-predactor.md](../articles/2026-12-10-party-os-predactor.md)

## Bibliographic Metadata

- **Title**: *PredActor: Predictive Action Diffusion for Steerable Onboard Humanoid Control*
- **Authors**: Lei Ye, Haibo Gao, Yitang Li, Peng Xu, Zetong Jing, Junhan Sun, Fanrong Dong, Ziqi Han, Xue Wang, Jianhua Sun, Cewu Lu, Hao Zhao, Liang Ding
- **Affiliations**: Harbin Institute of Technology, Shanghai Innovation Institute, RoboParty Lab, Tsinghua University, Shanghai Jiao Tong University, HexLab, SFTR
- **Identifier / Date**: `arXiv:2609.24840v3` (`cs.RO`), `v1` submitted `2026-09-21`, `v3` revised `2026-10-05`
- **URLs**:
  - Abstract: `https://arxiv.org/abs/2609.24840`
  - Full HTML (read in Stage 1): `https://arxiv.org/html/2609.24840`
  - PDF: `https://arxiv.org/pdf/2609.24840`
  - Project Page: `https://masteryip.github.io/predactor.github.io/`
  - Code Repositories: `https://github.com/MasterYip/PredActor`, `https://github.com/Roboparty/PredActor` (`MIT`)

## BibTeX

```bibtex
@misc{ye2026predactorpredictiveactiondiffusion,
      title={PredActor: Predictive Action Diffusion for Steerable Onboard Humanoid Control},
      author={Lei Ye and Haibo Gao and Yitang Li and Peng Xu and Zetong Jing and Junhan Sun and Fanrong Dong and Ziqi Han and Xue Wang and Jianhua Sun and Cewu Lu and Hao Zhao and Liang Ding},
      year={2026},
      eprint={2609.24840},
      archivePrefix={arXiv},
      primaryClass={cs.RO},
      url={https://arxiv.org/abs/2609.24840}
}
```

## Abstract & Verified Stage 1 Coverage Summary

- **Abstract Scope**: Presents Predictive Action Diffusion, jointly denoising `h=20` future internal states (`192-D` projected to `384-D` via emphasis matrix $E$) and `29-D` joint actions using proprioceptive history alone (`96-D x 4`), uniting Classifier-Free Guidance (MotionCLIP text conditioning) and Classifier Guidance (Whole-Body Guidance) without a separate reference tracker or external full-body state estimation, achieving `16.790 ms` median / `19.383 ms` p95 callback latency on Jetson Orin NX.
- **Stage 1 Digest Cross-Reference**: See [2026-12-10-party-os-predactor.md](../articles/2026-12-10-party-os-predactor.md) Sections 3–5 for Diffuse-CLoC attention, NS-DDIM rolling denoising with delay coordinate $u$, Isaac Lab collection details, and MuJoCo/Orin NX/Unitree G1 Tables 2–4 results.
