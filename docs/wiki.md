# Ark Nexus shared wiki

This is the starting point for decisions that affect more than one motion-control repo. The three modules are still under development. This wiki records the direction and open questions; it does not freeze an interface or describe a working orchestration system.

- [Repo map and local setup](../README.md): where each repo lives and what it owns.
- [Project website](../site/index.html): bilingual pages and demo assets. See the repo README for local preview.
- [Roadmap](../roadmap/README.md): the original bilingual roadmap documentation (updated for DynamiX Ark).
- [Agent guide](../AGENTS.md): how to work across checkouts without moving implementation into Ark Nexus.
- [Pipeline handoffs and sim-to-sim validation](pipeline.md): what to record at each boundary and how to compare the current and proposed deployment stacks.
- [Glossary](../GLOSSARY.md): canonical DynamiX Ark terms and pipeline boundaries.
- [Repo index](agents/repos.md): sibling checkouts, override env vars, remotes, and cross-repo checklist.
- [Agent domain rules](agents/domain.md): how agents consume `GLOSSARY.md`, `docs/adr/`, and cross-repo context.
- [Issue tracker](agents/issue-tracker.md) & [triage labels](agents/triage-labels.md): GitHub Issues workflow and label mapping for cross-repo coordination.
- [Architecture Decision Records](adr/README.md): settled cross-repo decisions (`docs/adr/`).
- [Validation run records](runs/README.md): simulation parity and end-to-end provenance logs (`docs/runs/`).
- [Ark Nexus shared skills](../.agents/skills/README.md): where stable DynamiX Ark–specific skills live and how module projects share them.

Menagerie Lite is the shared model reference. Which model variants each pipeline stage uses, and how they map to other robot descriptions, are still open decisions.

## Open decisions

| Boundary | What remains to decide |
| --- | --- |
| Motion Studio → Mimic Portal | Which export and metadata the trainer will treat as canonical. Compare the producer's actual output with what the trainer reads before standardizing it. |
| Mimic Portal → RL Deploy | Which inputs and settings travel with the ONNX file, and which stay in deploy-side configuration. Check both sides against a known-good Lumo policy. |
| Deployment refactor | Which simulation case and tolerances are sufficient to demonstrate parity before any hardware validation. |

When a cross-repo decision is made, record what changed, why, which repo owns the change, and the test or PR that verifies it. Keep repo-specific details beside the code. Add a shared skill only once a workflow has been repeated enough to know which steps are stable.

## Centroid knowledge base (LLM Wiki)

Ark Nexus also serves as the **Centroid Learning Node** for the entire DynamiX Ark humanoid organization under [`docs/wiki/`](wiki/index.md):

- [Everyday Prompts & Obsidian Guide](wiki/GUIDE.md): copy-paste daily prompts (`query`, `ingest`, `sync-repo`, `crystallize`, `lint`/`promote`) and turn-key Obsidian vault setup.
- [Centroid Overview](wiki/overview.md): architectural synthesis across Menagerie Lite, Motion Studio, MimicPortal, RL Deploy, and broader DynamiX Ark research tracks (`Kimodo`, `MotionBricks`, `UFO`, `P-BFM`, `I-BFM`, `INTACT-JEPA`, `SADL`).
- [Wiki Index](wiki/index.md): content-oriented catalog read first on cross-repo queries.
- [Wiki Schema](wiki/SCHEMA.md): 5-tier consolidation lifecycle, YAML frontmatter contract, humanoid grounding rules, and privacy filter.
- [Operation Log](wiki/log.md): append-only ledger of `bootstrap`, `ingest`, `sync-repo`, `crystallize`, `query`, `lint`, and `promote` operations.
- [`ark-wiki` Skill](../.agents/skills/ark-wiki/SKILL.md): repeatable agent workflows and deterministic linter (`wiki_lint.py`).
