# Ark Nexus Wiki Page Templates

Every compiled page under `docs/wiki/{projects,embodiments,concepts,comparisons,datasets,handoffs,sources}/` uses one of the templates below. Replace placeholders (`<...>`) and ensure every path in `sources`, `related_adrs`, `supersedes`, and `relations` is a valid relative `.md` path.

## 1. Project Page (`docs/wiki/projects/<slug>.md`)

```markdown
---
title: "<Project or Research Track Name>"
type: project
status: active
confidence: high
evidence_tier: code-inspected
created: YYYY-MM-DD
updated: YYYY-MM-DD
last_verified: YYYY-MM-DD
supersedes: []
superseded_by: null
repo_refs:
  <repo_key>: "<short-sha>"
sources:
  - "../sources/<source-card>.md"
related_adrs: []
relations:
  applies_to: []
  depends_on: []
  uses: []
  validates: []
  contradicts: []
---

# <Project or Research Track Name>

## Role in DynamiX Ark

## Owned Components & Entrypoints

## Dependencies & Pinned Revisions

## Open Questions & Verification Gate
```

## 2. Embodiment Page (`docs/wiki/embodiments/<slug>.md`)

```markdown
---
title: "<Robot or Sensor Embodiment>"
type: embodiment
status: active
confidence: high
evidence_tier: code-inspected
created: YYYY-MM-DD
updated: YYYY-MM-DD
last_verified: YYYY-MM-DD
supersedes: []
superseded_by: null
repo_refs:
  menagerie_lite: "<short-sha>"
sources:
  - "../sources/<source-card>.md"
related_adrs: []
relations:
  applies_to: []
  depends_on: []
  uses: []
  validates: []
  contradicts: []
---

# <Robot or Sensor Embodiment>

## Model Variants & Provenance

| Variant | File Path | DoF | `nq / nv / nu` | Actuators / Notes |
| --- | --- | --- | --- | --- |

## Joint Ordering, Frames & Rates

## Consumer Overrides & Cross-Repo Mismatches
```

## 3. Concept Page (`docs/wiki/concepts/<slug>.md`)

```markdown
---
title: "<Method or Core Concept>"
type: concept
status: active
confidence: medium
evidence_tier: literature-claim
created: YYYY-MM-DD
updated: YYYY-MM-DD
last_verified: YYYY-MM-DD
supersedes: []
superseded_by: null
repo_refs: {}
sources:
  - "../sources/<source-card>.md"
related_adrs: []
relations:
  applies_to: []
  depends_on: []
  uses: []
  validates: []
  contradicts: []
---

# <Method or Core Concept>

## Core Formulation & Intuition

## Where Used in DynamiX Ark

## Assumptions, Limitations & Open Questions
```

## 4. Comparison Page (`docs/wiki/comparisons/<slug>.md`)

```markdown
---
title: "<A vs B Comparison>"
type: comparison
status: active
confidence: high
evidence_tier: sim-validated
created: YYYY-MM-DD
updated: YYYY-MM-DD
last_verified: YYYY-MM-DD
supersedes: []
superseded_by: null
repo_refs: {}
sources:
  - "../sources/<source-card>.md"
related_adrs: []
relations:
  applies_to: []
  depends_on: []
  uses: []
  validates: []
  contradicts: []
---

# <A vs B Comparison>

## Evaluation Protocol & Controlled Conditions

## Measured Metrics / Tradeoff Matrix

## Key Takeaways & Recommendations
```

## 5. Dataset Page (`docs/wiki/datasets/<slug>.md`)

```markdown
---
title: "<Dataset or Corpus Family>"
type: dataset
status: active
confidence: high
evidence_tier: code-inspected
created: YYYY-MM-DD
updated: YYYY-MM-DD
last_verified: YYYY-MM-DD
supersedes: []
superseded_by: null
repo_refs: {}
sources:
  - "../sources/<source-card>.md"
related_adrs: []
relations:
  applies_to: []
  depends_on: []
  uses: []
  validates: []
  contradicts: []
---

# <Dataset or Corpus Family>

## Corpus Summary & Sources

## Skeleton, Frame Rate & Cleaning Pipeline

## Splits, Licensing & Provenance Rules
```

## 6. Handoff Page (`docs/wiki/handoffs/<slug>.md`)

```markdown
---
title: "<Producer -> Consumer Handoff>"
type: handoff
status: active
confidence: high
evidence_tier: code-inspected
created: YYYY-MM-DD
updated: YYYY-MM-DD
last_verified: YYYY-MM-DD
supersedes: []
superseded_by: null
repo_refs: {}
sources:
  - "../sources/<source-card>.md"
related_adrs: []
relations:
  applies_to: []
  depends_on: []
  uses: []
  validates: []
  contradicts: []
---

# <Producer -> Consumer Handoff>

## Producer Output vs Consumer Input (Code-Verified)

## Coordinate Frames, Joint Order & Scaling

## Open Standardization Decisions
```

## 7. Source Card (`docs/wiki/sources/<slug>.md`)

```markdown
---
title: "Source: <Title>"
type: source
status: active
confidence: high
evidence_tier: code-inspected
created: YYYY-MM-DD
updated: YYYY-MM-DD
last_verified: YYYY-MM-DD
supersedes: []
superseded_by: null
repo_refs: {}
sources:
  - "../raw/<subdir>/YYYY-MM-DD-<slug>.md"
related_adrs: []
relations:
  applies_to: []
  depends_on: []
  uses: []
  validates: []
  contradicts: []
---

# Source: <Title>

## Provenance

## Key Takeaways Extracted

## Wiki Pages Updated
```
