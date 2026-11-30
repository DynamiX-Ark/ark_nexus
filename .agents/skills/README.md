# DLN Shared Skills

This directory holds **DynamiX Loop–specific** cross-repo skills (each as `<skill-name>/SKILL.md`).

Per [the shared wiki](../../docs/wiki.md), add a shared skill here only once a workflow has been repeated enough to know which steps are stable.

## General engineering skills (`mattpocock/skills`)

General engineering and productivity skills (`grill-me`, `to-spec`, `to-tickets`, `tdd`, `code-review`, `handoff`, etc.) are installed **globally** as an Antigravity plugin (`~/.gemini/config/plugins/mattpocock-skills/`), so DLN and any separate Antigravity projects for `motion_studio`, `mimic_portal`, `rl_deploy`, or `menagerie_lite` inherit them automatically without duplication.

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
