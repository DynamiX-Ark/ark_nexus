# Paper Metadata Receipt: RoboHome (`arXiv:2611.37700v1`)

Sanitized bibliographic and provenance receipt created on `2026-12-10`. The full Stage 1 paper-body digest (`5 cm` / `0.4 m` layout stages, $r_b=0.175\text{ m}$ traversal caveat, Q-Align, and Table 6 `ACT` / `pi_0.5` / `GR00T N1.7` results) is archived in the immutable Stage 1 clipping:

- **Stage 1 Full Paper Digest**: [2026-12-10-party-os-robohome-and-scene2sim.md](../articles/2026-12-10-party-os-robohome-and-scene2sim.md)

## Bibliographic Metadata

- **Title**: *RoboHome: Whole-Home Simulation Scene and Data Generation for Embodied Long-Horizon Loco-Manipulation*
- **Authors**: Haifeng Zhang, Yuchen Wang, Yuchen Bian, Ningze Qi, Shengze Xu, Qizhao Geng, Haoyang Luo, Hanbing Zhang, Qimai Yan, Zhexiong Wang, Zengxiang Huang, Rui Song, Jianjie Chen, Guangxin Yang, Junhan Sun, Qiaozhi Wang
- **Affiliations**: RoboParty Lab (companion paper to `Roboparty/RoboHome`)
- **Identifier / Date**: `arXiv:2611.37700v1` (`cs.RO`), submitted `2026-11-27`
- **URLs**:
  - Abstract: `https://arxiv.org/abs/2611.37700`
  - Full HTML (read in Stage 1): `https://arxiv.org/html/2611.37700v1`
  - PDF: `https://arxiv.org/pdf/2611.37700`
  - Project Page: `https://roboparty.github.io/RoboHome/`
  - Code Repository: `https://github.com/Roboparty/RoboHome` (`RoboHome Noncommercial License 1.0`)

## BibTeX

```bibtex
@misc{zhang2026robohomewholehomesimulationscene,
      title={RoboHome: Whole-Home Simulation Scene and Data Generation for Embodied Long-Horizon Loco-Manipulation},
      author={Haifeng Zhang and Yuchen Wang and Yuchen Bian and Ningze Qi and Shengze Xu and Qizhao Geng and Haoyang Luo and Hanbing Zhang and Qimai Yan and Zhexiong Wang and Zengxiang Huang and Rui Song and Jianjie Chen and Guangxin Yang and Junhan Sun and Qiaozhi Wang},
      year={2026},
      eprint={2611.37700},
      archivePrefix={arXiv},
      primaryClass={cs.RO},
      url={https://arxiv.org/abs/2611.37700}
}
```

## Abstract & Verified Stage 1 Coverage Summary

- **Abstract Scope**: Presents RoboHome, generating affordance-constrained whole-home USD scenes on real RPLAN floorplans without asset rescaling (`91.7%` saved rate vs `63.3%` Holodeck and `48.3%` EmbodiedGen V2; `0.2%` collision object rate) and long-horizon loco-manipulation trajectories via coding-agent task programs (`Claude Opus 5.5`), synthesized video priors (`Seedance 2.0` -> `GenHOI` + `GMR`), and frozen `50 Hz` `PartyMimic` MuJoCo rollback/replay (`87.3%` G1 pass rate at `~$70`/h API cost across 6 tasks).
- **Stage 1 Digest Cross-Reference**: See [2026-12-10-party-os-robohome-and-scene2sim.md](../articles/2026-12-10-party-os-robohome-and-scene2sim.md) Section 3 for the 2-stage layout equations, `20K+` scenes / `60K+` trajectories funnel (`Unitree G1`, `RoboParty RP1`, `Gento Luna`), scene quality/ablation metrics, and Table 6 G1 policy benchmarks.
