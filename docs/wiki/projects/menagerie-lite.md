---
title: "Project: Menagerie Lite"
type: project
status: active
confidence: high
evidence_tier: code-inspected
created: 2026-12-07
updated: 2026-12-07
last_verified: 2026-12-07
supersedes: []
superseded_by: null
repo_refs:
  menagerie_lite: "1ff2506"
sources:
  - "../sources/org-baseline-2026-12-07.md"
related_adrs: []
relations:
  applies_to:
    - "../embodiments/lumo-29dof.md"
    - "../embodiments/unitree-g1-and-rp1.md"
  validates:
    - "../handoffs/motion-studio-to-mimic-portal.md"
    - "../handoffs/mimic-portal-to-rl-deploy.md"
---

# Project: Menagerie Lite

## Role in DynamiX Loop

**Menagerie Lite** (`../menagerie_lite`) is DynamiX Loop's shared MuJoCo robot and sensor model catalog—a reference dependency alongside the three pipeline stages rather than a pipeline stage itself (see [GLOSSARY.md](../../../GLOSSARY.md)). It pins **MuJoCo `3.11.0`** and **Python `>=3.12`** via `uv` (`uv sync --locked --extra dev`).

## Owned Components & Entrypoints

- **`catalog.py`**: Canonical registry (`MODEL_MAP`, `PREVIEW_OVERRIDES`, `model_entries()`) declaring five maintained model/scene pairs across three families:
  1. `lumo/lumo.xml` + `lumo/scene.xml` (`HUMANOID`)
  2. `lumo/lumo_with_hands.xml` + `lumo/scene_with_hands.xml` (`HUMANOID`)
  3. `unitree_g1/g1.xml` + `unitree_g1/scene.xml` (`HUMANOID`)
  4. `unitree_g1/unitree_g1_29dof_box_feet.xml` + `unitree_g1/scene_29dof_box_feet.xml` (`HUMANOID`)
  5. `realsense_d435i/d435i.xml` + `realsense_d435i/scene.xml` (`MISC`)
- **Self-contained family rule**: Each family directory must load standalone with its local `assets/` (or `meshes/`) and relative XML paths only (no `..` traversal or absolute paths).
- **Lumo derivation pipeline**:
  - `lumo/lumo.xml` (plus `foot_collisions.xml` and `neck_handle_collisions.xml`) is the source of truth.
  - `scripts/build-lumo-mjlab.py` regenerates `lumo/lumo_mjlab.xml` (inlining `<attach>` collision sub-models and stripping `<option>`, `<default>`, `<actuator>`, and `<asset><model>`).
  - `scripts/build-lumo-urdf.py` regenerates `lumo/urdf/lumo.urdf` (30-link, 29-revolute-joint URDF reducing 39 capsule colliders to barrel-length cylinders).
  - Never hand-edit `lumo_mjlab.xml` or `urdf/lumo.urdf`.

## Dependencies & Pinned Revisions

- Pinned against **MuJoCo `3.11.0`** (MJX compatibility remains deferred).
- `unitree_g1/g1.xml` mirrors upstream MuJoCo Menagerie revision `370c43965323c0944b433b202aac5058b5f907a9` (`2026-11-10`), while `unitree_g1_29dof_box_feet.xml` originates from ProtoMotions.
- Downstream consumers (such as [MimicPortal](mimic-portal.md)) bundle synced derived artifacts (e.g., `lumo_mjlab.xml`), so consumers must record exact `menagerie_lite` commit SHAs and verify joint ordering and actuator conventions separately.

## Open Questions & Verification Gate

- Native CI/local verification gate in `../menagerie_lite`:
  - `uv run --locked --extra dev python scripts/build-lumo-mjlab.py --check`
  - `uv run --locked --extra dev python scripts/build-lumo-urdf.py --check`
  - `make all` (layout/XML formatting checks in `test/model_dir_test.py` + loading, `0.1 s` Halton stepping, standalone copyability, `mj_fullM` / body / geom parity, arm symmetry, and upstream hash verification in `test/model_test.py`).
- **Open decision**: Which Menagerie Lite variants each pipeline stage standardizes on and how actuator overrides map across consumers (see [Lumo 29-DoF](../embodiments/lumo-29dof.md)).
