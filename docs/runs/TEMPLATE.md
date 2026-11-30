# Run Record: YYYY-MM-DD <Short Title>

- **Date**: YYYY-MM-DD
- **Validation Scope**: `deployment-only parity` | `end-to-end simulation` _(neither is evidence of a hardware run)_
- **Related Issue / ADR**: `<Nexus issue or ADR link>`

## Repository Revisions

| Repository | Branch | Commit SHA | Working Tree / Patch Ref |
| --- | --- | --- | --- |
| Motion Studio | | | `clean` / `<patch ref>` |
| Mimic Portal | | | `clean` / `<patch ref>` |
| RL Deploy | | | `clean` / `<patch ref>` |
| Menagerie Lite | | | `clean` / `<patch ref>` |

## Menagerie Lite Provenance

- **Commit SHA**: `<sha>`
- **Model File**: `<path inside menagerie_lite>`
- **Variant (hand / actuator config)**: `<variant details>`
- **Simulation Scene / Wrapper**: `<scene or wrapper>`
- **Consumer Compatibility Verified**: `<joint order / actuator checks per consumer>`

## Artifact & Input References

- **Motion Artifact ID / Location**: `<id / external path>`
- **Model / ONNX Policy Artifact ID & SHA-256**: `<id / sha256>`
- **Robot Config Version**: `<version or file ref>`
- **Simulator & Test Case**: `<simulator, version, repeatable test input>`

## Comparison Tolerances & Results

- **Defined Tolerances**: `<e.g., max joint command delta, observation error>`
- **Input Preprocessing**: `<pass/fail + summary>`
- **Policy Outputs**: `<pass/fail + summary>`
- **Joint Commands**: `<pass/fail + summary>`
- **Simulation Result**: `<pass/fail + summary>`

## Known Limitations

- `<list any caveats, unverified edges, or deferred checks>`
