---
name: ark-wiki
description: >-
  Compile, query, maintain, and verify the Ark Nexus Centroid Humanoid LLM Wiki
  under docs/wiki/. Use when answering cross-repo humanoid questions from the wiki, ingesting
  papers/notes/articles into docs/wiki/raw/, syncing sibling codebases (menagerie_lite,
  motion_studio, mimic_portal, rl_deploy) into the wiki, crystallizing completed session findings,
  running wiki_lint.py (--check-repos / --impact), or promoting settled handoffs to ADRs.
---

# Ark Nexus Centroid Humanoid Wiki (`ark-wiki`)

Operate [docs/wiki/SCHEMA.md](../../../docs/wiki/SCHEMA.md) as the knowledge compiler for the entire DynamiX Ark humanoid organization. Before editing any page, read [docs/wiki/SCHEMA.md](../../../docs/wiki/SCHEMA.md), [GLOSSARY.md](../../../GLOSSARY.md), and [docs/wiki/index.md](../../../docs/wiki/index.md).

## Shared Guardrails

- **Immutable `raw/`**: Never edit existing files in `docs/wiki/raw/` after creation.
- **Privacy & Git hygiene**: Never commit datasets, ONNX/PyTorch weights, raw telemetry logs, PDF blobs, credentials, internal non-GitHub SSH remotes, or machine-local user home paths. Keep temporary local PDFs in gitignored `docs/wiki/raw/.local/`.
- **Humanoid provenance**: Always pin model variant/path, DoF / `nq` / `nv` / `nu`, joint order, frame/quaternion convention, control/physics Hz, `evidence_tier`, and `repo_refs` commit SHAs. Review [humanoid-checklist.md](./references/humanoid-checklist.md).
- **Relative Markdown links**: Use relative links (`[Lumo](../embodiments/lumo-29dof.md)`), never `[[wikilinks]]`.
- **Page templates**: Copy structures from [templates.md](./references/templates.md).

## Workflows

### 1. `query` — Wiki-First Synthesis & File-Back

1. Read [docs/wiki/index.md](../../../docs/wiki/index.md) (and [docs/wiki/overview.md](../../../docs/wiki/overview.md) for cross-track questions) first.
2. Optionally inspect typed graph edges around a topic:
   ```bash
   python3 .agents/skills/ark-wiki/scripts/wiki_lint.py --impact docs/wiki/<category>/<page>.md
   ```
3. Read only the relevant compiled pages. Only inspect sibling codebases if `wiki_lint.py --check-repos` flags commit drift or deeper line-level code verification is needed.
4. Answer using canonical `GLOSSARY.md` terms, clickable `file://` links, and explicit `evidence_tier` labels.
5. **File-back**: If the query produced a reusable comparison, integration diagnosis, or brief, file it under `docs/wiki/comparisons/` or `docs/wiki/outputs/`, update `docs/wiki/index.md`, append `## [YYYY-MM-DD] query | <Title>` to `docs/wiki/log.md`, and run `wiki_lint.py`.

### 2. `ingest` — External Paper, Article, or Zotero Note -> Wiki

1. Place or read the raw input in `docs/wiki/raw/{articles,papers}/YYYY-MM-DD-<slug>.md` (or read a temporary local PDF from `docs/wiki/raw/.local/`). If the user asks to ingest unprocessed inbox files, run:
   ```bash
   python3 .agents/skills/ark-wiki/scripts/wiki_lint.py --unprocessed
   ```
   Sanitize any secrets, non-GitHub SSH URLs, or machine-local user paths before writing to tracked `raw/`.
2. Create an episodic card in `docs/wiki/sources/<slug>.md` (`type: source`). Keep `sources/` cards **strictly factual** (what the paper, article, or commit actually states or measures); put cross-source interpretation and synthesis into `concepts/`, `comparisons/`, or `handoffs/` to prevent summary-of-summary drift. For interactive single-source ingests with ambiguous scope, share 3–5 takeaways with the user first.
3. Cascade updates across affected semantic pages (`projects/`, `embodiments/`, `concepts/`, `comparisons/`, `datasets/`, `handoffs/`). Update `confidence`, `updated`, `last_verified`, and `relations`.
4. If new data replaces an old claim, set `supersedes` / `superseded_by`; if it conflicts with an active repo or paper, add a `relations.contradicts` edge and a `> [!WARNING]` block.
5. Update `docs/wiki/index.md` (and `docs/wiki/overview.md` if architectural), append `## [YYYY-MM-DD] ingest | <Title>` to `docs/wiki/log.md`, and run Gate-1 (`wiki_lint.py`).
6. **Gate-2 Verification (high-stakes paper or code ingests)**: After Gate-1 passes, optionally invoke a fresh-context `research` subagent to spot-check every numeric/kinematic claim (`DoF`, `kp`/`kd`, Hz, RMSE, commit SHA) directly against the raw source or sibling file before finalizing.

### 3. `sync-repo` — Sibling Codebase Inspection -> Wiki

1. Check sibling checkout revisions without modifying sibling repos:
   ```bash
   ./scripts/status.sh || true
   ```
2. Read the target repository's `AGENTS.md` and verified files (`catalog.py`, `manifest.json`, `robot.py`, `export_deploy_onnx.py`, etc.).
3. Write or add a dated immutable snapshot in `docs/wiki/raw/repos/YYYY-MM-DD-<repo-slug>.md` and an episodic card in `docs/wiki/sources/`.
4. Update affected semantic pages with `evidence_tier: code-inspected` (or `sim-validated` if verified by simulation records), current `repo_refs` short SHAs, and `last_verified`.
5. Refresh `docs/wiki/index.md`, append `## [YYYY-MM-DD] sync-repo | <Repo & SHA>` to `docs/wiki/log.md`, and run `wiki_lint.py --check-repos`.

### 4. `crystallize` — Completed Session / Experiment -> Wiki

1. At the end of a cross-repo debugging thread, ablation study, or architecture investigation in Ark Nexus or any spoke repo, distill *(Question -> Findings -> Repo/Commit Evidence -> Reusable Lessons)* into `docs/wiki/raw/sessions/YYYY-MM-DD-<slug>.md`.
2. Create `docs/wiki/sources/session-YYYY-MM-DD-<slug>.md` and merge durable lessons into the relevant semantic pages (reinforcing `confidence` or updating `handoffs/`).
3. Update `docs/wiki/index.md`, append `## [YYYY-MM-DD] crystallize | <Title>` to `docs/wiki/log.md`, and run `wiki_lint.py`.

### 5. `lint` — Deterministic & Semantic Health Check

1. Run the structural, link, orphan, privacy, and commit-drift linter:
   ```bash
   python3 .agents/skills/ark-wiki/scripts/wiki_lint.py --check-repos --report docs/wiki/outputs/lint-$(date +%F).md
   ```
2. Fix any broken links, unindexed pages, missing reciprocal `supersedes` links, or privacy flags.
3. Perform a semantic pass: check `GLOSSARY.md` term alignment, conflicts with `docs/adr/`, pages flagged stale by `--check-repos`, and open gaps worth filing as Ark Nexus GitHub issues.
4. Append `## [YYYY-MM-DD] lint | <Summary>` to `docs/wiki/log.md`.

### 6. `promote` — Semantic Wiki -> Normative ADR / Glossary

1. When a cross-repo open question in `docs/wiki/handoffs/` is verified in code and simulation (`docs/runs/`), draft an ADR in `docs/adr/NNNN-<short-kebab-title>.md` from `docs/adr/0000-template.md`, or propose terms in `GLOSSARY.md` / open decisions in `docs/wiki.md`.
2. Link the new ADR in the wiki page's `related_adrs` list, append `## [YYYY-MM-DD] promote | <ADR Title>` to `docs/wiki/log.md`, and run `wiki_lint.py`.
