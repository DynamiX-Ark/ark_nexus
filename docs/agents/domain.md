# Domain Docs

How agents should consume this repo's domain documentation when exploring the codebase.

## Before exploring, read these

- **`GLOSSARY.md`** at the repo root, or
- **`GLOSSARY-MAP.md`** at the repo root if it exists: it points at one `GLOSSARY.md` per context. Read each one relevant to the topic.
- **`docs/wiki/index.md`** (and [`docs/wiki/overview.md`](../wiki/overview.md) for org-wide context): compiled Centroid Humanoid Knowledge Base covering projects, embodiments, retargeting/tracking methods, datasets, and cross-repo handoffs.
- **`docs/adr/`**: read ADRs that touch the area you're about to work in. In multi-context repos, also check `src/<context>/docs/adr/` for context-scoped decisions.
- **Ark Nexus cross-repo context**: read [wiki.md](../wiki.md), [pipeline.md](../pipeline.md), and [repos.md](repos.md) for pipeline boundaries, open decisions, and sibling checkout locations.

If any of these files don't exist, **proceed silently**. Don't flag their absence; don't suggest creating them upfront. Add or update them lazily when terms or cross-repo decisions actually get resolved.

## File structure

Single-context repo (used by Ark Nexus):

```
/
├── GLOSSARY.md
├── docs/
│   ├── adr/
│   │   ├── 0000-template.md
│   │   └── 0001-example-decision.md
│   └── runs/
│       └── TEMPLATE.md
```

Multi-context repo (presence of `GLOSSARY-MAP.md` at the root):

```
/
├── GLOSSARY-MAP.md
├── docs/adr/                          ← system-wide decisions
└── src/
    ├── ordering/
    │   ├── GLOSSARY.md
    │   └── docs/adr/                  ← context-specific decisions
    └── billing/
        ├── GLOSSARY.md
        └── docs/adr/
```

## Use the glossary's vocabulary

When your output names a domain concept (in an issue title, a refactor proposal, a hypothesis, a test name), use the term as defined in `GLOSSARY.md`. Don't drift to synonyms the glossary explicitly avoids.

If the concept you need isn't in the glossary yet, that's a signal: either you're inventing language the project doesn't use (reconsider) or there's a real gap (propose adding it to `GLOSSARY.md`).

## Flag ADR conflicts

If your output contradicts an existing ADR, surface it explicitly rather than silently overriding:

> _Contradicts ADR-0007 (event-sourced orders), but worth reopening because…_

## Crystallize cross-repo findings

When an investigation, ablation study, or cross-repo debugging session produces durable insights (new embodiment invariants, verified handoff constraints, or resolved contradictions), crystallize them back into `docs/wiki/` using [`.agents/skills/ark-wiki/SKILL.md`](../../.agents/skills/ark-wiki/SKILL.md) rather than leaving findings buried in session history.
