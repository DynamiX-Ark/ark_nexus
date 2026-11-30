# Architecture Decision Records (ADRs)

Cross-repo decisions that affect more than one DynamiX Loop repository are recorded here, matching the guidance in [the shared wiki](../wiki.md): record what changed, why, which repository owns the change, and the test or PR that verifies it.

## Naming and conventions

- Use zero-padded sequential numbering: `NNNN-short-kebab-title.md` (starting at `0001-...`).
- Copy [`0000-template.md`](0000-template.md) when creating a new ADR.
- Keep module-internal implementation decisions in each module's own repository, not here.
- When a decision supersedes an earlier ADR, update the earlier ADR's `Status` to `Superseded by NNNN-...` rather than deleting history.
