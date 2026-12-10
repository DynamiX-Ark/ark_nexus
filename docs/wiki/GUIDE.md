# Ark Nexus Centroid Humanoid Wiki — Everyday Prompts & Obsidian Guide

A practical field guide to using [the Ark Nexus Centroid Humanoid Wiki](index.md) with [`ark-wiki`](../../.agents/skills/ark-wiki/SKILL.md).

## Core Mental Model

In Andrej Karpathy's LLM Wiki workflow, **you rarely write or organize wiki pages by hand**:

- **Your job**: Curate what sources matter, ask sharp engineering and research questions, and review Git diffs.
- **The agent's job (`ark-wiki`)**: Summarize raw sources into factual [source cards](index.md#source-cards-sources), update interconnected pages across [projects](index.md#projects-projects), [embodiments](index.md#embodiments-embodiments), [concepts](index.md#concepts-concepts), [comparisons](index.md#comparisons-comparisons), [datasets](index.md#datasets-datasets), and [handoffs](index.md#pipeline-handoffs-handoffs), refresh [index.md](index.md) and [log.md](log.md), flag cross-repo contradictions, and pass [wiki_lint.py](../../.agents/skills/ark-wiki/scripts/wiki_lint.py).
- **Your IDE / Viewer**: Antigravity or Obsidian over `docs/wiki/`.

---

## Step 1 Readability: Turn-Key Obsidian Vault Setup

`docs/wiki/` ships with shared Obsidian 1.12 defaults ([app.json](.obsidian/defaults/app.json), [core-plugins.json](.obsidian/defaults/core-plugins.json), [appearance.json](.obsidian/defaults/appearance.json), [graph.json](.obsidian/defaults/graph.json), [dashboard.base](.obsidian/defaults/dashboard.base), [architecture.canvas](.obsidian/defaults/architecture.canvas), and [humanoid-control-know-how.canvas](.obsidian/defaults/humanoid-control-know-how.canvas)) plus tracked [types.json](.obsidian/types.json), [bookmarks.json](.obsidian/bookmarks.json), and [ark-wiki.css](.obsidian/snippets/ark-wiki.css). Because Obsidian frequently rewrites `.obsidian/*.json`, `dashboard.base`, and `*.canvas` while browsing, those live working copies are gitignored so `git status` stays clean.

1. Initialize your local vault config and root view files once per machine (pass `--force` anytime to reset to team defaults):
   ```bash
   ./scripts/init-obsidian-vault.sh
   ```
2. Open **Obsidian** -> **Open folder as vault** -> select `ark_nexus/docs/wiki`.
3. **Preconfigured automatically (zero plugins required)**:
   - **Bookmarks sidebar**: Pinned shortcuts to `overview.md`, `index.md`, `GUIDE.md`, [Humanoid Control Know-How](concepts/humanoid-control-know-how.md), `dashboard.base`, `architecture.canvas`, [Humanoid Control Map](humanoid-control-know-how.canvas), and `log.md`.
   - **Native Bases Dashboard ([dashboard.base](dashboard.base))**: Live sortable tables and card galleries over YAML frontmatter (`All Wiki Pages`, `Know-How Guide`, `By Evidence Tier`, `Core Stack Cards`, `Triage & Stale Watch`).
   - **Interactive Stack & Learning Maps ([architecture.canvas](architecture.canvas), [humanoid-control-know-how.canvas](humanoid-control-know-how.canvas))**: Visual JSON Canvases wiring `Motion Studio -> MimicPortal -> RL Deploy`, `Menagerie Lite -> Lumo / G1`, and the 6-pillar Humanoid Control Know-How progression.
   - **Standard relative Markdown links (`useMarkdownLinks: true`)**: Links created or edited in Obsidian stay compatible with GitHub, Antigravity, VS Code, and `wiki_lint.py`.
   - **Typed YAML Properties (`types.json`)**: Frontmatter metadata (`type`, `status`, `confidence`, `evidence_tier`, `created`/`updated`/`last_verified` dates, `sources`) renders as typed property pills.
   - **7-color Graph View**: Open Graph View (`Ctrl+G` / `Cmd+G`) to see `projects/`, `embodiments/`, `concepts/`, `comparisons/`, `datasets/`, `handoffs/`, and `sources/` color-coded with directional arrows.
   - **Local attachment folder (`raw/.local/assets`)**: Downloaded images stay gitignored inside `docs/wiki/raw/.local/assets`.
4. **Recommended optional community plugin**:
   - **Obsidian Web Clipper** (browser extension): Save web articles as clean Markdown directly into `docs/wiki/raw/articles/`.

---

## The 5 Everyday Prompts (Copy-Paste Cheat Sheet)

From an agent session opened in `ark_nexus` (or a sibling repo linked to `ark-wiki`), use natural prompts like these:

### 1. Ask Questions & "File Back" Good Answers (`query`)

Instead of re-grepping four repositories from scratch, query the compiled wiki first—and save valuable answers back so knowledge compounds:

> *"Using the wiki, what are all the differences between `menagerie_lite`'s `lumo.xml` and how `mimic_portal` actually simulates Lumo?"*

> *"Compare `DeployBlink` (`joint`) vs `DeploySparse5` ONNX inputs for Lumo deployment, and file a comparison page back into the wiki."*

### 2. Add Papers, Articles, or Unprocessed Inbox Files (`ingest`)

- **PDFs / spec sheets**: Drop into gitignored `docs/wiki/raw/.local/` (never commit binary PDFs).
- **Markdown clippings / notes**: Drop into `docs/wiki/raw/articles/` or `docs/wiki/raw/papers/` (see [raw/README.md](raw/README.md)), or share an arXiv URL / Zotero note in chat.

Then prompt:

> *"Ingest `docs/wiki/raw/.local/spark-2026.pdf` into `ark-wiki`. Connect it to our retargeting concepts and note what applies to 29-DoF fixed-head Lumo."*

Or batch-process anything newly dropped in your inbox:

> *"Ingest all unprocessed files in `docs/wiki/raw/` into `ark-wiki`."*

### 3. Sync Sibling Codebase Updates (`sync-repo`)

Whenever `menagerie_lite`, `motion_studio`, or `mimic_portal` advances—or once `../dobot-ws/rl_deploy` is attached locally:

> *"Sync `mimic_portal` and `rl_deploy` into `ark-wiki` and flag any handoff mismatches."*

### 4. Save Debugging & Experiment Lessons Before Closing a Chat (`crystallize`)

At the end of a long debugging thread, ablation analysis, or cross-repo investigation, save the hard-won conclusions before closing the session:

> *"Crystallize what we discovered in this session into `ark-wiki`."*

The agent distills *(question -> root cause / measured result -> commit/file evidence -> reusable rule)* into `docs/wiki/raw/sessions/` and updates the relevant semantic pages.

### 5. Health Check, Blast Radius & Promoting to ADRs (`lint` & `promote`)

- **Weekly or before committing Ark Nexus changes**:
  > *"Lint `ark-wiki` and check if any sibling repos moved ahead of our wiki pages."*
- **Before modifying a shared robot model or contract**:
  > *"Check the wiki impact if we modify `lumo-29dof`."*
- **When an open cross-repo decision in [docs/wiki.md](../wiki.md#open-decisions) is verified**:
  > *"Promote [motion-studio-to-mimic-portal.md](handoffs/motion-studio-to-mimic-portal.md) into an ADR."*

---

## Handy CLI One-Liners

```bash
# Full schema, link, anchor, orphan, privacy, commit-drift, and unprocessed inbox check
python3 .agents/skills/ark-wiki/scripts/wiki_lint.py --check-repos --unprocessed

# Inspect downstream blast radius before changing an embodiment or method
python3 .agents/skills/ark-wiki/scripts/wiki_lint.py --impact docs/wiki/embodiments/lumo-29dof.md

# Check recent wiki activity
grep "^## \[" docs/wiki/log.md | tail -5
```

## Using `ark-wiki` from Separate Module Windows

If you open `motion_studio`, `mimic_portal`, `menagerie_lite`, or `rl_deploy` in its own standalone Antigravity window, register Ark Nexus's `.agents/skills` directory via `~/.gemini/config/skills.json` as documented in [the Ark Nexus shared skills README](../../.agents/skills/README.md#sharing-ark-nexus-local-skills-with-separate-module-antigravity-projects) so every module window can query and crystallize back into Ark Nexus.
