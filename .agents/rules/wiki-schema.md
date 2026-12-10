---
trigger: glob
globs: "docs/wiki/**"
description: "Schema, frontmatter, evidence, and multi-agent ownership rules for docs/wiki."
---

# Wiki Schema & Multi-Agent Invariants (`docs/wiki/**`)

Authoritative specification: @docs/wiki/SCHEMA.md
Workflow & Obsidian guide: @docs/wiki/GUIDE.md

Follow these hard invariants whenever creating, editing, or reviewing files under `docs/wiki/`:

1. **Naming, Links & Glossary**:
   - Use lowercase `kebab-case.md` filenames inside the seven compiled directories (`projects/`, `embodiments/`, `concepts/`, `comparisons/`, `datasets/`, `handoffs/`, `sources/`).
   - Always use relative Markdown links (`[Lumo](../embodiments/lumo-29dof.md)`), never `[[wikilinks]]`. Use canonical terms from `GLOSSARY.md` and respect `Accepted` ADRs in `docs/adr/`.
2. **Frontmatter & `dashboard.base` Compatibility**:
   - Every compiled page MUST include all 14 required keys defined in `docs/wiki/SCHEMA.md` (`title`, `type`, `status`, `confidence`, `evidence_tier`, `created`, `updated`, `last_verified`, `supersedes`, `superseded_by`, `repo_refs`, `sources`, `related_adrs`, `relations`). Never rename, remove, or change types of keys queried by `docs/wiki/dashboard.base`.
   - New or re-verified pages MUST also include flat YAML provenance keys: `verified_at` (`YYYY-MM-DD`, matching `last_verified`), `sources_read`, and `sources_inaccessible` (`[]` if none), plus optional `maturity`. Keep new fields as flat scalars or flat string lists for `wiki_lint.py` compatibility.
3. **Multi-Agent File Ownership (`/swarm` & `/boost`)**:
   - Parallel workers may ONLY write their assigned atomic pages (`projects/`, `sources/`, `concepts/`, `comparisons/`, `datasets/`, `embodiments/`, new dated files in `raw/`, or explicitly assigned `handoffs/` / `outputs/` files).
   - Shared hub and visual files (`index.md`, `overview.md`, `log.md`, `dashboard.base`, `*.canvas`, `.obsidian/*`) may ONLY be edited by a single designated `@indexer` / Coordinator pass after worker verification.
4. **Evidence, Maturity & Ground-Truth Separation**:
   - Keep `evidence_tier` grounded (`literature-claim`, `code-inspected`, `kinematic-only`, `sim-validated`, `hardware-validated`) and distinguish shipped repos, upstream forks, third-party datasets, hardware targets, and roadmap-only concepts (`maturity`).
   - Keep compiled semantic/episodic pages strictly factual (`sources/` cards strictly single-source); place original proposals, essays, and audit/lint reports only in `docs/wiki/outputs/`.
   - Never edit existing files in `docs/wiki/raw/` after creation. Preserve cross-repo contradictions using `> [!WARNING]` blocks and `contradicts` edges.
5. **Privacy Guard & Verification Gate**:
   - Filter on ingest: never commit secrets, credentials, non-GitHub SSH remotes, machine-local `/home/<user>/` or `/Users/<user>/` paths, binaries, datasets, weights, or PDFs.
   - Before concluding edits, run `python3 .agents/skills/ark-wiki/scripts/wiki_lint.py --check-repos --unprocessed` and verify `0` errors.
