# Ark Nexus Centroid Humanoid Wiki Schema

This file is **Layer 3** of the Ark Nexus Centroid Learning Node: the compiler specification that governs how LLM agents read, compile, cross-link, verify, and maintain the organization-wide humanoid robotics knowledge base under `docs/wiki/`.

It combines **Andrej Karpathy's LLM Wiki pattern** (`raw/` -> compiled `docs/wiki/` -> schema), **Matt Pocock's Home Repo hub-and-spoke layout** (`GLOSSARY.md`, `docs/adr/`, `docs/runs/`, sibling checkouts), and **LLM Wiki v2 lifecycle and typed-graph extensions** (`confidence`, `evidence_tier`, `supersedes`, typed `relations`, session crystallization, and filter-on-ingest privacy guards).

## Architecture & Consolidation Tiers

| Tier | Location | Mutability / Role | Git Hygiene |
| --- | --- | --- | --- |
| **Tier 0: Working & Local** | `.scratch/wiki-private/`, `docs/wiki/raw/.local/` | Unfiltered local PDFs, HTML dumps, and private scratch notes | Gitignored |
| **Tier 1: Immutable Raw** | `docs/wiki/raw/{articles,papers,repos,sessions}/` | Sanitized Markdown clippings, bibliographic/Zotero receipts, commit-pinned repo audits, and session transcripts. Never edited after ingest. | Tracked (text/MD only) |
| **Tier 2: Episodic Cards** | `docs/wiki/sources/`, `docs/runs/` | One structured summary card per ingested source (`sources/`) or cross-repo simulation check (`docs/runs/`) | Tracked |
| **Tier 3: Semantic & Graph Wiki** | `docs/wiki/{projects,embodiments,concepts,comparisons,datasets,handoffs}/` | Interlinked living pages maintained by the agent compiler, carrying provenance, confidence, and typed `relations` | Tracked |
| **Tier 4: Normative Governance** | `GLOSSARY.md`, `docs/adr/`, `.agents/skills/` | Canonical terms, settled cross-repo ADRs, and repeatable shared skills | Tracked |

Two control files anchor Tier 3 navigation:
- `docs/wiki/overview.md`: High-level evolving synthesis of the DynamiX Ark humanoid control stack across all organization tracks.
- `docs/wiki/index.md`: Content-oriented catalog of every compiled page, read **first** on every query and updated on every ingest/sync.
- `docs/wiki/log.md`: Append-only chronological ledger using parseable `## [YYYY-MM-DD] <op> | <Title>` headers.
- `docs/wiki/outputs/`: Dated lint reports (`lint-YYYY-MM-DD.md`) and generated briefs.

## Directory & Page Types

Every compiled wiki page lives in one of seven directories matching its YAML `type`:

| Directory | `type` | Purpose |
| --- | --- | --- |
| `projects/` | `project` | Hub pages for sibling repos (`menagerie_lite`, `motion_studio`, `mimic_portal`, `rl_deploy`) and broader org research tracks |
| `embodiments/` | `embodiment` | Robot/sensor MJCF, URDF, DoF, `nq/nv/nu`, joint order, PD servo, and contact specifications |
| `concepts/` | `concept` | Methods, formulations, and architectural patterns (retargeting, BPTT world models, BFM, JEPA, SADL) |
| `comparisons/` | `comparison` | Side-by-side benchmarks, ablation syntheses, and solver/model tradeoff matrices |
| `datasets/` | `dataset` | Motion, manipulation, and agent corpora, skeleton rigs, cleaning filters, and licensing bounds |
| `handoffs/` | `handoff` | Living cross-repo interface notes (`Motion Studio -> Mimic Portal`, `Mimic Portal -> RL Deploy`) |
| `sources/` | `source` | Episodic summary card for each ingested raw source, repo audit, or crystallized session |

Use lowercase `kebab-case.md` filenames.

## Required YAML Frontmatter

Every compiled page under `{projects,embodiments,concepts,comparisons,datasets,handoffs,sources}/` MUST begin with YAML frontmatter containing these keys:

```yaml
---
title: "Dobot Lumo (29-DoF Fixed-Head & Dex3-1 Variants)"
type: embodiment              # project | embodiment | concept | comparison | dataset | handoff | source
status: active                # draft | active | stale | superseded
confidence: high              # high | medium | low
evidence_tier: code-inspected # literature-claim | code-inspected | kinematic-only | sim-validated | hardware-validated
created: 2026-12-07
updated: 2026-12-07
last_verified: 2026-12-07
supersedes: []                # relative .md paths replaced by this page
superseded_by: null           # null or relative .md path that supersedes this page
repo_refs:                    # optional map of repo -> short git SHA
  menagerie_lite: "1ff2506"
  mimic_portal: "5dfda1d"
sources:                      # non-empty list of ../raw/... or ../sources/... paths
  - "../sources/org-baseline-2026-12-07.md"
related_adrs: []              # optional list of ../../adr/NNNN-*.md paths
relations:                    # typed knowledge-graph edges to other docs/wiki/ pages
  applies_to: []
  depends_on: []
  uses: []
  validates: []
  contradicts: []
---
```

### Valid Enums & Rules
- `type` must match the containing folder (`projects/` -> `project`, `embodiments/` -> `embodiment`, `concepts/` -> `concept`, `comparisons/` -> `comparison`, `datasets/` -> `dataset`, `handoffs/` -> `handoff`, `sources/` -> `source`).
- `status`: `draft` (provisional), `active` (current synthesis), `stale` (flagged due to repo commit drift or unverified age), `superseded` (requires non-null `superseded_by` pointing to the replacement page).
- `evidence_tier`:
  - `literature-claim`: Extracted from a paper, roadmap, or external repo README without local verification.
  - `code-inspected`: Directly verified against local source code, XML/URDF, or config files at the pinned `repo_refs` commit.
  - `kinematic-only`: Verified kinematically (FK/IK, retargeting correspondence) without dynamic physics rollout.
  - `sim-validated`: Verified via physics simulation rollouts, parity checks, or recorded simulation benchmarks.
  - `hardware-validated`: Verified on physical robot hardware under separately authorized runs.
- `repo_refs` keys must be drawn from `menagerie_lite`, `motion_studio`, `mimic_portal`, `rl_deploy`, `ark_nexus`.
- `relations` keys may be any subset of `applies_to`, `depends_on`, `uses`, `validates`, `contradicts`, each listing relative `.md` paths inside `docs/wiki/`.

### Evidence & Maturity Guardrails

All **newly created and re-verified** compiled pages MUST also include flat verification provenance keys (optional on untouched legacy pages so existing pages remain valid until their next verification, and always formatted as flat scalars or flat string lists for `wiki_lint.py` parser compatibility):

- `verified_at`: `YYYY-MM-DD`, kept synchronized with `last_verified` so [dashboard.base](dashboard.base) (`Verified`) stays accurate.
- `sources_read`: flat YAML list of concrete files, commits, or URLs actually inspected during verification (kept distinct from `sources`, which `wiki_lint.py` resolves strictly as existing local relative `../raw/...` or `../sources/...` paths).
- `sources_inaccessible`: flat YAML list of referenced artifacts that could not be inspected (e.g., unattached checkouts or unavailable URLs), or `[]` when none.
- `maturity` *(optional)*: `shipped-repo | upstream-fork | third-party-dataset | hardware-target | roadmap-only`.

Always distinguish artifact maturity explicitly and never present unverified plans or external references as integrated capability:

| Maturity Class | Primary Location | Grounding Rule |
| --- | --- | --- |
| `shipped-repo` | `projects/` | Local checkout verified at a pinned `repo_refs` SHA (`code-inspected` / `sim-validated`). |
| `upstream-fork` | `projects/`, `sources/` | Upstream or reference fork without local integration/parity proof; keep at `literature-claim` until reproduced locally. |
| `third-party-dataset` | `datasets/` | External corpora; record version, license bounds, retargeting mode, and train/test splits separately from internal data. |
| `hardware-target` | `embodiments/` | Physical robot/sensor specs and MJCF/URDF truth tables; simulation success is never `hardware-validated`. |
| `roadmap-only` | `concepts/`, `projects/humanoid-research-tracks.md` | Reserved or planned directions (`roadmap/README.md`) with no active repo/benchmark; label explicitly as planned/reserved. |

## Ground Truth vs. Original Synthesis

Keep factual compiled knowledge strictly separate from original proposals or exploratory essays:

- **Factual compiled pages** (`projects/`, `sources/`, `concepts/`, `datasets/`, `embodiments/`, plus evidence-grounded `comparisons/` and `handoffs/`): Record only verified repository facts, measured simulation/hardware numbers, and attributed literature claims. Every `sources/` card MUST remain strictly single-source (`sources:` -> `../raw/...`).
- **Original proposals, essays, and reports** (`outputs/`): Confine original design proposals, synthesis essays, roadmaps, and `lint-YYYY-MM-DD.md` reports to `docs/wiki/outputs/` (excluded from [dashboard.base](dashboard.base)). Mark proposals explicitly as non-normative until validated via [docs/runs/](../runs/README.md) or promoted to [docs/adr/](../adr/README.md).

## Multi-Agent Workflows & File Ownership

When running parallel or multi-agent workflows (`/swarm`, `/boost`), enforce disjoint write ownership to prevent merge conflicts and stale indexes:

- **Worker-writable (assigned atomic pages only)**: Parallel workers may write ONLY their assigned pages under `projects/`, `sources/`, `concepts/`, `comparisons/`, `datasets/`, `embodiments/`, new dated snapshots under `raw/{articles,papers,repos,sessions}/` (existing `raw/` files are immutable), or explicitly assigned `handoffs/` / `outputs/` files.
- **Coordinator / `@indexer`-only (never edited by parallel workers)**: Shared navigation, ledger, and Obsidian view files—`index.md`, `overview.md`, `log.md`, `dashboard.base`, `*.canvas`, and `.obsidian/*`—may ONLY be edited by a single designated `@indexer` or Coordinator pass after worker outputs are verified.
- **Handoff & verification flow**: Workers return created/updated paths, frontmatter summaries, `sources_read` / `sources_inaccessible`, and proposed `relations` to the `@indexer`/Coordinator, which updates shared hubs and runs `wiki_lint.py` as the final gate.

## Architecture Taxonomy Mapping

Map RoboParty's 3-system division plus shared infrastructure ([control loop diagram](../../roadmap/assets/dynamix-ark-control-loop-en.svg)) onto DynamiX Ark's 5-direction roadmap ([roadmap/README.md](../../roadmap/README.md)) using existing `overview.md`, `concepts/`, and `projects/` conventions:

| Control Division | Roadmap Direction(s) | Scope & Named Modules | Wiki Placement |
| --- | --- | --- | --- |
| **Hardware Foundation** | Hardware baseline | Joint modules, Robot (`Lumo`, `G1`, `RP1`), SDK, `Menagerie Lite` | `embodiments/` + [projects/menagerie-lite.md](projects/menagerie-lite.md) |
| **System 0** *(Physical Control)* | **Motion Control Infra** + **Interaction & Perception Infra** | Motion tracking & BFM (`MimicPortal`, `UFO`, `PredActor`), contact/force/terrain (`P-BFM`, Parkour/HSI, `I-BFM`, HOI), dexterous/adaptation extensions | `concepts/` 6-pillar handbook + `projects/` (`mimic-portal.md`, `humanoid-research-tracks.md`) |
| **System 1** *(Reusable Skills — capability gap)* | **Whole-Body Manipulation Infra** | Representation & alignment (`INTACT-JEPA`, `SADL`), primitives & composition (`GPC`, `SMP`), `VLA/WAM` | [projects/humanoid-research-tracks.md](projects/humanoid-research-tracks.md) + `concepts/` *(tagged `roadmap-only` / `upstream-fork` until local code exists)* |
| **System 2** *(Task Intelligence)* | **Agentic Humanoid** | Embodied memory, replanning (`PartyDojo`, EQA), spatial understanding (`VIStream`, VLN); uses `S2 -> S0` direct bypass while System 1 remains a gap | [projects/humanoid-research-tracks.md](projects/humanoid-research-tracks.md) + [datasets/humanoid-motion-and-manipulation-corpora.md](datasets/humanoid-motion-and-manipulation-corpora.md) |
| **Party Infra / Shared Infrastructure** *(cross-cutting)* | **All layers** + **Agent RSI System** | Data & deployment (`generate`/Kimodo, `Motion Studio`, `Ego Humanoid`, `RL Deploy`, Know-How), `Real2Sim2Real`, and Agent Work (`Agent RSI System`: Plan -> Execute -> Verify) | Cross-layer synthesis in [overview.md](overview.md); pipeline repos in `projects/` & `handoffs/` |

**Placement rule**: Record cross-layer architectural flow in [overview.md](overview.md), reusable theory and engineering methods in `concepts/`, and dedicated `projects/<slug>.md` pages only once a track has an active codebase or local benchmark.

## Humanoid Physical Grounding Rules

1. **Always pin embodiment & model variants**: Explicitly name the XML/URDF path and variant (`lumo/lumo.xml` vs `lumo/lumo_mjlab.xml` vs `lumo/lumo_with_hands.xml` vs `lumo/urdf/lumo.urdf`), DoF count, and `nq`/`nv`/`nu`/`nbody`/`ngeom` where known.
2. **Make conventions explicit**: State joint ordering (MJCF vs policy vs URDF), coordinate frame axes, quaternion ordering (`wxyz` vs `xyzw`), motion/control/physics frequencies (Hz), and actuator semantics (`kp`, damping, `effort_limit`, `DEFAULT_JOINT_POS`, `action_scale`).
3. **Never confuse tiers**: Label paper claims, kinematic retargeting plausibility, simulation metrics, and hardware readiness separately. Simulation success is never evidence of hardware validation.
4. **Preserve contradictions**: If two repositories, model variants, or papers disagree (for example, gallery `kp=500` servos vs BeyondMimic armature-scaled implicit PD), never smooth the difference away. Record it in a `> [!WARNING] Cross-Repo Mismatch / Open Gap` block, add a `contradicts` edge if between wiki pages, and link to [docs/wiki.md](../wiki.md#open-decisions).
5. **Respect `GLOSSARY.md` and `docs/adr/`**: Use canonical terms from [GLOSSARY.md](../../GLOSSARY.md). Never silently override an `Accepted` ADR in [docs/adr/](../adr/README.md); surface conflicts explicitly per [docs/agents/domain.md](../agents/domain.md).

## Links, Obsidian & Scale-Up

- **Standard relative Markdown links**: Always use relative Markdown links (`[Lumo 29-DoF](../embodiments/lumo-29dof.md)`) rather than `[[wikilinks]]`. This renders natively on GitHub, Antigravity IDE, VS Code, and Obsidian Graph View/Backlinks (open `docs/wiki/` as an Obsidian vault with *"Use [[Wikilinks]]"* turned **off**, and use Dataview over YAML frontmatter).
- **Scale-up path (`qmd`)**: For <=150 compiled pages, agents read `docs/wiki/index.md` + `docs/wiki/overview.md` first and walk typed `relations` via `.agents/skills/ark-wiki/scripts/wiki_lint.py --impact`. Above ~150 pages, layer a local hybrid BM25/vector index such as `qmd` (`https://github.com/tobi/qmd`) without changing the Markdown layout.

## Operations & Privacy Guard

All six operations (`query`, `ingest`, `sync-repo`, `crystallize`, `lint`, `promote`) are packaged in [`.agents/skills/ark-wiki/SKILL.md`](../../.agents/skills/ark-wiki/SKILL.md).

Because `ark_nexus` has a public GitHub origin, **filter-on-ingest** is mandatory:
- Never commit API keys, tokens, credentials, private keys, internal non-GitHub SSH hostnames, machine-local `/home/<user>/` paths, datasets, model weights, raw logs, or `.pdf` files into tracked `docs/wiki/`.
- Keep local PDFs in gitignored `docs/wiki/raw/.local/` and private working notes in gitignored `.scratch/wiki-private/`.
