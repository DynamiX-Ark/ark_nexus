# Ark Nexus agent guide

Start with [the shared wiki](docs/wiki.md), then use [the checkout map](README.md) and [the pipeline guide](docs/pipeline.md) for cross-repo work. Before editing a module, locate and read its own applicable agent instructions, verify its Git root, and check its working tree. Preserve existing user changes. Keep implementation and per-module tests in their own repositories.

For cross-repo tasks, identify the affected handoff, agree on compatibility, and report the branches or commit IDs and evidence from each affected module. Do not change another module merely to make the interfaces look alike. Ark Nexus may hold contracts, run records, and shared tooling, not module implementations.

When using Menagerie Lite, record the model path, variant, and commit. Check each consumer’s joint ordering and actuator conventions before treating models as interchangeable. Keep the models in their own repo.

Do not add datasets, model weights, credentials, or raw logs to Git. Do not initiate hardware runs, push, or publish unless separately authorized. Prefer simulation for integration checks and label what was actually validated.

## Agent conventions

### Repo index

Cross-repo checkout paths, remotes, and ownership boundaries. See `docs/agents/repos.md`.

### Issue tracker

GitHub Issues on `DynamiX-Ark/ark_nexus` (via `gh` CLI) for cross-repo coordination. See `docs/agents/issue-tracker.md`.

### Triage labels

Canonical five-role triage label vocabulary (`needs-triage`, `needs-info`, `ready-for-agent`, `ready-for-human`, `wontfix`). See `docs/agents/triage-labels.md`.

### Domain docs

Single-context layout (`GLOSSARY.md` + `docs/adr/`), plus `docs/runs/` for simulation validation records. See `docs/agents/domain.md`.

### Wiki schema rule

Glob-scoped schema, frontmatter, evidence, and multi-agent ownership invariants for `docs/wiki/**`. See `.agents/rules/wiki-schema.md` and `docs/wiki/SCHEMA.md`.
