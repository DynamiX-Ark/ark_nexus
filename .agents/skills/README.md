# DLN Shared Skills

This directory holds **DynamiX Loop–specific** cross-repo skills (each as `<skill-name>/SKILL.md`).

Per [the shared wiki](../../docs/wiki.md), add a shared skill here only once a workflow has been repeated enough to know which steps are stable.

## Available DLN skills

- [`dln-wiki`](dln-wiki/SKILL.md): Query, ingest papers/articles, sync sibling repos (`menagerie_lite`, `motion_studio`, `mimic_portal`, `rl_deploy`), crystallize completed session findings, run deterministic lint/impact checks (`wiki_lint.py`), and promote settled handoffs into ADRs inside the Centroid Humanoid Wiki (`docs/wiki/`).

## General engineering workflows (Antigravity native stack)

General engineering and planning workflows use Antigravity's native built-in commands (`/grill-me`, `/plan`, `/goal`, `/boost`, `/teamwork`, `/compact`, `/learn`) and Orchestrator models rather than third-party global skill packs. Add custom skills here (or package them as a local plugin under `~/.gemini/config/plugins/`) only once a DynamiX-specific workflow has been repeated enough to know its stable steps.

## Sharing DLN-local skills with separate module Antigravity projects

Antigravity discovers workspace skills by walking up from a project's working directory to its own `.git` root, so separate projects opened inside sibling module repos do not automatically scan `dynamix_loop_nexus/.agents/skills/`. Once you add DynamiX-specific skills here, expose them to module projects in either of two ways:

1. **Machine-global (`~/.gemini/config/skills.json`)** — zero changes to module repos, applies on your machine:
   ```json
   {
     "entries": [
       { "path": "~/workspace/dynamix_loop/dynamix_loop_nexus/.agents/skills" }
     ]
   }
   ```
2. **Per-module `.agents/skills.json`** — versioned in each module repo, scoped only to DynamiX repos (requires standard sibling checkout layout):
   - In `motion_studio`, `mimic_portal`, or `menagerie_lite`:
     ```json
     {
       "entries": [
         { "path": "../dynamix_loop_nexus/.agents/skills" }
       ]
     }
     ```
   - In `dobot-ws/rl_deploy`:
     ```json
     {
       "entries": [
         { "path": "../../dynamix_loop_nexus/.agents/skills" }
       ]
     }
     ```
