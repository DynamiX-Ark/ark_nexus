---
title: "Source: Retargeting Matters — General Motion Retargeting (GMR, arXiv:2510.02252)"
type: source
status: active
confidence: high
evidence_tier: literature-claim
created: 2026-12-10
updated: 2026-12-10
last_verified: 2026-12-10
verified_at: 2026-12-10
sources_read:
  - "https://arxiv.org/abs/2510.02252"
  - "https://arxiv.org/html/2510.02252v1"
  - "https://arxiv.org/html/2510.02252v1/sections/images/user_study_results.png"
sources_inaccessible: []
maturity: "upstream-fork"
supersedes: []
superseded_by: null
repo_refs: {}
sources:
  - "../raw/papers/2026-12-10-gmr-paper.md"
related_adrs: []
relations:
  applies_to:
    - "../embodiments/unitree-g1-and-rp1.md"
  depends_on: []
  uses: []
  validates: []
  contradicts: []
---

# Source: Retargeting Matters — General Motion Retargeting (GMR, arXiv:2510.02252)

Strictly factual episodic card summarizing *Retargeting Matters: General Motion Retargeting for Humanoid Motion Tracking* (`arXiv:2510.02252v1`, Stanford University, `2025-10-02`) from [2026-12-10-gmr-paper.md](../raw/papers/2026-12-10-gmr-paper.md). No repository implementation code was inspected (`evidence_tier: literature-claim`, `maturity: "upstream-fork"`).

## Provenance

- **Raw Paper Digest**: [2026-12-10-gmr-paper.md](../raw/papers/2026-12-10-gmr-paper.md)
- **Authors**: João Pedro Araújo†, Yanjie Ze†, Pei Xu†, Jiajun Wu\*, C. Karen Liu\* (Stanford University)
- **Paper URLs**: `https://arxiv.org/abs/2510.02252`, `https://arxiv.org/html/2510.02252v1`
- **Project / Upstream Code**: `https://jaraujo98.github.io/retargeting_matters`, `https://github.com/YanjieZe/GMR`

## Key Takeaways Extracted

1. **Five-Step GMR Pipeline & Non-Uniform Local Scaling**: GMR maps key bodies ($\mathcal{M}$), aligns rest-pose orientations (plus optional local position offsets), scales human targets via $\mathbf{p}_{b}^{\text{target}}=\frac{h}{h_{\text{ref}}}s_{b}(\mathbf{p}_{j}^{\text{source}}-\mathbf{p}_{\text{root}}^{\text{source}})+\frac{h}{h_{\text{ref}}}s_{\text{root}}\mathbf{p}_{\text{root}}^{\text{source}}$ (keeping root translation uniformly scaled to avoid foot sliding), and solves two-stage **Mink** MuJoCo differential IK ($\min_{\dot{\mathbf{q}}}\|e(\mathbf{q})+J(\mathbf{q})\dot{\mathbf{q}}\|_W^2$ s.t. tightened joint limits, `< 0.001` change or `10` iters): Stage 1 tracks all body orientations + end-effector positions ($\mathcal{M}_{\text{ee}}$); Stage 2 fine-tunes positions + orientations across all mapped bodies. Sequential warm-starting and post-hoc global minimum-height subtraction remove floating and penetration.
2. **Downstream RL Tracking Ablations (BeyondMimic on Unitree G1, 21 LAFAN1 Clips)**: Across `sim` (100 rollouts), `sim-dr` (4096 rollouts), and `sim2sim` (MuJoCo/ROS, 100 rollouts), GMR matches closed-source Unitree (`100%` on 19/21 `sim2sim` clips) except `Dance 5` (`51%` `sim2sim`, traced to waist roll/pitch jumps on a `10 s` segment `<2%` of dataset), while outperforming **PHC** (fails `0%`/`0.02%` on `Dance 1`/`Dance 2` due to up to `60 cm` ground penetration) and **ProtoMotions** (`20%`/`40.26%`/`26%` on `Run (stop & go)` due to leg self-intersection). Mean `sim` tracking errors ($E_{\text{g-mpbpe}}$ / $E_{\text{mpbpe}}$ / $E_{\text{mpjpe}}$): Unitree `77.2 mm / 23.2 mm / 483.0e-3 rad`, GMR `104.1 mm / 28.1 mm / 561.7e-3 rad`, ProtoMotions `139.7 mm / 33.2 mm / 641.8e-3 rad`, PHC `247.8 mm / 40.2 mm / 778.5e-3 rad`.
3. **Start-Frame Sensitivity, User Study & Limitations**: Start-frame selection heavily alters `sim2sim` survival (`Walk 2` frame `0` vs `7`: GMR `64%` -> `100%`; `Turn 1` frame `0` vs `49`: PHC `14%` -> `100%`, PM `86%` -> `99%`, Unitree `47%` -> `100%`, GMR `100%` -> `100%`). In the $N=20$ user study (45 comparisons across 15 motions), users preferred GMR over PHC (`74%` vs `18%`, `8%` tie) and ProtoMotions (`63%` vs `23%`, `13%` tie), and rated GMR close to Unitree (`25%` GMR / `37%` no preference / `38%` Unitree). Limitations: evaluated solely on Unitree G1, LAFAN1 BVH (no AMASS, GVHMR video, or object/scene interaction except cartwheel), and no real-robot hardware runs in this paper.

## Wiki Pages Updated

- [Party OS: hhtools, GMR & GVHMR](../projects/hhtools-and-retargeting.md)
