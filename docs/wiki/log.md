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
