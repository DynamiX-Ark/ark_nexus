# Paper Metadata Receipt: TeCH (`TECH.pdf`)

Sanitized bibliographic and provenance receipt created on `2026-12-10`. The full Stage 1 technical paper digest (`L_TE` loss, `Q_REP/Q_D/Q_R`, IsaacLab Table I, and `D` / LR / `update-z` ablations) is archived in the immutable Stage 1 clipping:

- **Stage 1 Full Paper Digest**: [2026-12-10-party-os-ufo-bfm.md](../articles/2026-12-10-party-os-ufo-bfm.md)

## Bibliographic Metadata

- **Title**: *TeCH: Temporal Distance Modeling via Contrastive Representation Learning for Humanoid Whole-Body Control*
- **Authors**: Anonymous Review Manuscript (`Paper-ID 18`, author names omitted inside `TECH.pdf`; integrated and released within `Roboparty/UFO`)
- **Identifier / Date**: Technical paper `TECH.pdf` (`10` pages, `6.29 MB`), mirrored in Chinese at `https://roboparty.com/articles/tech`
- **URLs**:
  - Technical Paper PDF (read in Stage 1): `https://assets.roboparty.com/web/documents/articles/tech/TECH.pdf`
  - RoboParty Article (mirrored in Chinese): `https://roboparty.com/articles/tech`
  - Integrated Code Repository: `https://github.com/Roboparty/UFO` (`--agent tech`, `CC BY-NC 4.0`)

## BibTeX

```bibtex
@unpublished{tech2026temporaldistance,
      title={TeCH: Temporal Distance Modeling via Contrastive Representation Learning for Humanoid Whole-Body Control},
      author={{Anonymous Authors (RoboParty / UFO Integration)}},
      year={2026},
      note={Anonymous review manuscript (Paper-ID 18), 10 pages, integrated in Roboparty/UFO},
      url={https://assets.roboparty.com/web/documents/articles/tech/TECH.pdf}
}
```

## Abstract & Verified Stage 1 Coverage Summary

- **Paper Scope**: Presents `TeCH`, building on contrastive TemporaL Distance Representation (`TLDR`) to avoid Forward–Backward (`FB`) representations' linear-MDP assumption in contact-rich humanoid control. Constructs pseudo-goals via temporal rolling $g_t = \mathrm{roll}(s_{t+1})$, optimizes shared encoder $\phi_\psi$ with $L_{TE}(\psi, \lambda) = -J_{\mathrm{dist}}(\phi_x, \phi_g) + \lambda C_{\mathrm{step}}(\phi_x, \phi_y)$, and guides three critics (`Q_REP`, `Q_D`, `Q_R`) via dense latent progress rewards $r_{\mathrm{tldr}}(s_t, s_{t+1}, z) = \|z - \bar{z}(s_t)\|_2 - \|z - \bar{z}(s_{t+1})\|_2$, enabling zero-shot tracking (`0.1318` LAFAN1 / `0.1474` 100-Style in IsaacLab) and goal reaching.
- **Stage 1 Digest Cross-Reference**: See [2026-12-10-party-os-ufo-bfm.md](../articles/2026-12-10-party-os-ufo-bfm.md) Sections 2 and 4 for IsaacLab Table I comparisons, $D=256$ / `lr=8e-7` / `update-z-every=10` ablations, and G1 vs RP1/RPO deployment caveats.
