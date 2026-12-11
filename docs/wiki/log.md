# Ark Nexus Centroid Wiki Operation Log

Chronological, append-only ledger of wiki operations. Use `grep "^## \[" docs/wiki/log.md | tail -5` to inspect recent activity.

## [2026-12-07] bootstrap | Initial DLN Centroid Learning Node Compilation

- **Skill / Mode**: `sync-repo` + org-wide baseline seed across `dynamix_loop_nexus@a607131`, `menagerie_lite@1ff2506`, `motion_studio@83fbe0f`, and `mimic_portal@5dfda1d` (`rl_deploy` checkout unattached locally).
- **Raw receipt**: `docs/wiki/raw/repos/2026-12-07-org-baseline.md`
- **Pages created**: `overview.md`, `index.md`, `SCHEMA.md`, `sources/org-baseline-2026-12-07.md`, 5 `projects/` hubs, 2 `embodiments/` truth tables, 1 `concepts/` page, 1 `comparisons/` benchmark synthesis, 1 `datasets/` synthesis, and 2 `handoffs/` contracts (12 compiled pages total).
- **Key finding flagged**: Cross-repo Lumo actuator mismatch between `menagerie_lite/lumo/lumo.xml` uniform `kp=500` servos and `mimic_portal/src/mimicportal/lumo/lumo_constants.py` BeyondMimic armature-scaled implicit PD + `condim=3` foot contact overrides.

## [2026-12-07] ingest | DLN Original 6-Pillar Humanoid Control Know-How

- **Skill / Mode**: `ingest` + original synthesis combining DLN verified codebases (`menagerie_lite@1ff2506`, `motion_studio@83fbe0f`, `mimic_portal@5dfda1d`) with RoboParty Lab's Party OS Humanoid Motion Control Know-How studied as external pedagogical reference.
- **Raw & source receipts**: `docs/wiki/raw/articles/2026-12-07-roboparty-motion-control-know-how.md`, `docs/wiki/sources/roboparty-motion-control-know-how-2026.md`
- **Pages created/updated**: Added flagship hub `concepts/humanoid-control-know-how.md`, Pillars 1/2/4/5/6 (`embodiment-dynamics-and-actuator-modeling.md`, `model-based-humanoid-control.md`, `rl-locomotion-and-imitation.md`, `world-models-bptt-and-bfm.md`, `sim2real-and-deployment-engineering.md`), Decision Atlas `comparisons/humanoid-control-architectures-and-paradigms.md`, enriched Pillar 3 `concepts/motion-retargeting-methods.md`, and wired Obsidian `humanoid-control-know-how.canvas`, `dashboard.base`, `bookmarks.json`, `GUIDE.md`, `overview.md`, and `index.md` (`21` compiled pages total).

## [2026-12-09] sync-repo | Rename Organization to DynamiX Ark and Home Repo to Ark Nexus

- **Skill / Mode**: `sync-repo` across `ark_nexus` (formerly `dynamix_loop_nexus`), `menagerie_lite`, `mimic_portal`, `motion_studio`.
- **Summary**: Renamed organization branding to **DynamiX Ark** (`DynamiX-Ark`) and home repository to **Ark Nexus** (`ark_nexus`), migrated skill `.agents/skills/ark-wiki`, updated `wiki_lint.py` (`ark_nexus` repo key, `ARK_*` env vars with `DXL_*` fallback), and updated docs, wiki pages, and site assets while preserving historical 2026-12-07 raw/baseline receipts.

## [2026-12-10] lint | Multi-Agent Wiki Audit & Schema Prep (/swarm, /boost)

- **Scope**: Audited `docs/wiki/` (`21` compiled pages, `dashboard.base`, `*.canvas`, `.obsidian/types.json`, `wiki_lint.py`) and prepared multi-agent invariants for `/swarm` and `/boost`.
- **Files updated**: Added `.agents/rules/wiki-schema.md` (`trigger: glob`, `globs: "docs/wiki/**"`); linked it from `AGENTS.md`; added Evidence & Maturity Guardrails (`verified_at`, `sources_read`, `sources_inaccessible`, optional `maturity`), Ground Truth vs. Original Synthesis (`outputs/` boundary), Multi-Agent File Ownership (`@indexer`/Coordinator exclusivity on hubs/canvases/`dashboard.base`), and Party OS 3-System -> 5-Direction Roadmap taxonomy mapping to `docs/wiki/SCHEMA.md`; registered the new flat metadata keys in `docs/wiki/.obsidian/types.json`.
- **Convention note**: No file was added to `docs/wiki/handoffs/` because `handoffs/` is reserved for cross-repo robotics pipeline boundary specs (`type: handoff`) displayed in `dashboard.base`'s `Core Stack Cards` view; existing local changes in `dashboard.base` and `*.canvas` were preserved untouched.
- **Verification**: `wiki_lint.py --check-repos --unprocessed` passed with `0` errors (`21` compiled pages, `0` unprocessed raw files), and all `dashboard.base` queried keys remain intact across all compiled pages.

## [2026-12-10] ingest | Party OS Wiki Section Compilation (/swarm)

- **Skill / Mode**: Multi-agent `/swarm` compilation across `Roboparty/Party_OS@e89f186`, `roboparty.com/documents/party-os`, `lab.roboparty.com`, all `86` public `Roboparty/*` repos (`68` `fork=False`, `18` `fork=True`), external academic upstreams (`zju3dv/*`, `MasterYip/PredActor`, `EGalahad/*`, `Agent-3154/active-adaptation`, `CN-MingZheLiu/vistream`), and `ark_nexus@90bdc3a`.
- **Raw receipts**: `docs/wiki/raw/repos/2026-12-10-party-os-catalog.md` plus `14` `docs/wiki/raw/articles/2026-12-10-party-os-*.md` receipts (`15` raw files total).
- **Pages created**:
  - `15` single-source cards under `docs/wiki/sources/` (`party-os-catalog-2026.md` + `14` `party-os-*.md` cards, all `evidence_tier: literature-claim`).
  - `14` project pages under `docs/wiki/projects/` (`party-mimic.md`, `mimic-lite.md`, `ufo-bfm.md`, `predactor.md`, `i-bfm.md`, `p-bfm.md`, `intact-jepa.md`, `sadl.md`, `hhtools-and-retargeting.md`, `robohome-and-scene2sim.md`, `roboras.md`, `roboparty-hardware-platforms.md`, `roboparty-agent-infra.md`, `vistream.md`).
  - `5` architecture/system synthesis pages: `docs/wiki/overview/party-os-map.md` and `docs/wiki/systems/{system-0-physical-control,system-1-reusable-skills,system-2-task-intelligence,party-infra}.md` mapping `S2 -> S1 -> S0 -> Hardware`, the active `S2 -> S0` bypass, and cross-cutting Party Infra onto DynamiX Ark's 5-direction roadmap.
- **Hubs updated**: `docs/wiki/index.md`, `docs/wiki/overview.md`, and `docs/wiki/projects/humanoid-research-tracks.md` (preserving `dashboard.base`, `architecture.canvas`, and `humanoid-control-know-how.canvas` untouched).
- **Key findings flagged**: System 1 remains a humanoid capability gap (`INTACT-JEPA`/`SADL` cover only 2D/fixed-arm tasks; `RP_VLA / SNAP-RL` is article-only; `GPC`/`SMP`/`VLA/WAM` are unshipped); `6` Ark Nexus names (`PartyDojo`, `MotionBricks`, `GPC`, `SMP`, `MimicAll`, `Kimodo`) do not appear in the 3 official Party OS sources; `Party_OS` lists `47` external datasets vs `48` in Ark Nexus (`+ HiPHI`) vs `12` in `hhtools`.

## [2026-12-10] lint | Party OS Multi-Model Schema Verification

- **Scope**: Cross-model read-only verification (`245+` live-source claims checked; `3` targeted bounce-backs resolved) followed by `@indexer` hub/ledger wiring and `wiki_lint.py --check-repos --unprocessed --report docs/wiki/outputs/lint-2026-12-10.md`.
- **Lint & format checks**: `50` compiled pages, `0` errors, `34` pre-existing sibling commit-drift warnings (`menagerie_lite@e284e52`, `mimic_portal@0bd7148`, `motion_studio@d5ee0eb`, `ark_nexus@90bdc3a`), `0` unprocessed raw files, and `0` Obsidian wikilinks across compiled, system, overview, and hub pages.
- **Report**: `docs/wiki/outputs/lint-2026-12-10.md`.

## [2026-12-10] ingest | Stage 1.5 Full-Paper Verification & Dataset/Embodiment Grounding

- **Scope**: Deep-read `6` previously unverified sub-tracks across `4` project pages (`From Hitter to Player` `arXiv:2610.14067v1`, `GMR` `arXiv:2510.02252v1` + `TWIST` `arXiv:2505.02833v1`, 58-page `RP1.3 White Paper` + `13` `roboto-01` docs, and `Kimodo` `arXiv:2603.15546v1` + `MotionBricks` `arXiv:2604.24833v1` + `EgoHumanoid V1/V2` `arXiv:2602.10106v2`/`2609.37181v1`) and reconciled all `12` Stage 1 read papers into `docs/wiki/raw/papers/` + strictly single-source `docs/wiki/sources/paper-*.md` (`19` paper receipts & `19` cards total).
- **Datasets & embodiments updated**: Added the `14` third-party Agentic/EQA/VLN/3D Scene benchmarks (`third-party-dataset`, `literature-claim`) to `docs/wiki/datasets/humanoid-motion-and-manipulation-corpora.md`, and added `RP1`/`RP1 Pro`/`RPO`/`DH116S` hardware specs plus the `7`-stack G1/RP1 controller convention table to `docs/wiki/embodiments/unitree-g1-and-rp1.md` while preserving all `code-inspected` Lumo/G1 tables.
- **Key discrepancies surfaced**: Documented `From Hitter to Player` `3` vs `4` games and `RP1/README.md` `*ICRA*`/RP1 misattribution; `GMR`/`TWIST` sim-only LAFAN1 G1 scope and `~0.9 s` lag / `5–10 min` overheating omissions; `RP1 White Paper` 5-way spec drift (`24` vs `28/30/42` DoF readiness, `250` vs `500 Hz`, `4` vs `5` CAN-FD, `10 Ah` vs `6 Ah`, `Isaac Lab 3.0` vs `2.3.2`, `RP Hand` linkage vs worm gear); and confirmation that Party OS `Ego Humanoid` does not link to OpenDriveLab while `Kimodo` and `MotionBricks` are external NVIDIA releases absent from Party OS.

## [2026-12-10] crystallize | Stage 1.5 Paper Verification & Stray-Folder Reconciliation

- **Session artifacts**: Created `docs/wiki/raw/sessions/2026-12-10-stage-1-5-paper-verification.md` and single-source episodic card `docs/wiki/sources/session-2026-12-10-stage-1-5-paper-verification.md` (`type: source`, `literature-claim`, `upstream-fork`).
- **Stray-folder migration**: Moved `docs/wiki/overview/party-os-map.md` and `docs/wiki/systems/{party-infra,system-0-physical-control,system-1-reusable-skills,system-2-task-intelligence}.md` into `docs/wiki/concepts/`, removed empty `docs/wiki/overview/` and `docs/wiki/systems/` directories, updated cross-links/YAML `relations:`/`sources_read:` and stale paper notes across the `5` moved pages, `docs/wiki/overview.md`, `docs/wiki/projects/humanoid-research-tracks.md`, and `docs/wiki/index.md`, and archived temporary Stage 1.5 downloads under gitignored `docs/wiki/raw/.local/assets/stage-1-5/`.
- **Preservation checks**: Confirmed `docs/wiki/handoffs/` retains only `mimic-portal-to-rl-deploy.md` and `motion-studio-to-mimic-portal.md`, existing `docs/wiki/raw/{articles,repos}/` files remain unmodified, and user edits in `architecture.canvas`, `dashboard.base`, `humanoid-control-know-how.canvas`, and `raw/README.md` remain intact.

## [2026-12-10] lint | Stage 1.5 Post-Migration Schema, Link & Raw-Dropzone Verification

- **Scope**: Re-verified all `75` compiled pages across all `7` canonical directories (`projects/`, `embodiments/`, `concepts/`, `comparisons/`, `datasets/`, `handoffs/`, `sources/`), `dashboard.base` compatibility, privacy/wikilink hygiene, and `wiki_lint.py --check-repos --unprocessed --report docs/wiki/outputs/lint-2026-12-10.md`.
- **Results**: `75` compiled pages, `0` errors, `34` pre-existing sibling commit-drift warnings (`menagerie_lite@e284e52`, `mimic_portal@0bd7148`, `motion_studio@d5ee0eb`, `ark_nexus@7ea5499`), `0` unprocessed raw files, `0` stray double-bracket wikilinks outside `SCHEMA.md`, and `0` machine-local home path leaks.
- **Report**: `docs/wiki/outputs/lint-2026-12-10.md`.

## [2026-12-10] query | Non-Normative Agentic RSI System Architecture Proposal

- **Skill / Mode**: `query` (wiki-first architectural synthesis; zero factual compiled pages modified).
- **Output**: `docs/wiki/outputs/2026-12-10-agentic-rsi-system-proposal.md` (marked strictly non-normative and excluded from `dashboard.base`).
- **Scope**: Integrates Party OS's 3-system runtime stack (`S0`, `S1` capability gap, `S2`, `Party Infra`) and DynamiX Ark's `Menagerie Lite -> Motion Studio -> MimicPortal -> RL Deploy` pipeline into a 3-timescale Agentic RSI meta-loop with Direction 5 governance engineering (`Values · Authorization · Oversight`), 7-axis adversarial red-team critique, and a Phase 0–3 roadmap targeting Dobot Lumo alongside Unitree G1 and RP1.
