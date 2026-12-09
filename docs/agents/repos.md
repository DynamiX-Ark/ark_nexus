# DynamiX Ark Repository Map

Ark Nexus is the Home Repo for the DynamiX Ark motion-control pipeline. Use this index to locate sibling checkouts, remotes, and ownership boundaries.

| Repository | Default checkout relative to Ark Nexus | Override env var | Remote | Owns |
| --- | --- | --- | --- | --- |
| **Ark Nexus** | `.` | — | [DynamiX-Ark/ark_nexus](https://github.com/DynamiX-Ark/ark_nexus) | Home repo: cross-repo wiki, contracts, ADRs, run records, shared tooling & skills |
| **Motion Studio** | `../motion_studio` | `ARK_MOTION_STUDIO` | [DynamiX-Ark/motion-studio](https://github.com/DynamiX-Ark/motion-studio) | Motion preparation, retargeting, dataset export |
| **Mimic Portal** | `../mimic_portal` | `ARK_MIMIC_PORTAL` | [DynamiX-Ark/mimic_portal](https://github.com/DynamiX-Ark/mimic_portal) | RL training, evaluation, ONNX policy export |
| **RL Deploy** | `../dobot-ws/rl_deploy` | `ARK_RL_DEPLOY` | Local workspace checkout (add remote URL if hosted) | Policy loading, simulation validation, diagnostics, robot runtime |
| **Menagerie Lite** | `../menagerie_lite` | `ARK_MENAGERIE_LITE` | [DynamiX-Ark/menagerie_lite](https://github.com/DynamiX-Ark/menagerie_lite) | Shared MuJoCo robot model catalog (including Lumo); reference dependency, not a pipeline stage |

## Cross-repo operating checklist

1. Run [`./scripts/status.sh`](../../scripts/status.sh) from Ark Nexus to check checkout paths, branches, commit IDs, and local changes. (Set `ARK_*` env vars—or legacy `DXL_*` fallbacks—to absolute paths if any checkout lives elsewhere.)
2. Before editing a module, locate and read its own `AGENTS.md` / repo instructions.
3. Verify the target directory's Git root (`git rev-parse --show-toplevel`) and working tree status (`git status --short`), and preserve existing user changes.
4. Keep implementation, CI, and per-module tests inside each owning repository — do not move module code into Ark Nexus.
5. Do not add datasets, model weights, credentials, or raw logs to Git, and do not push, publish, or initiate hardware runs without separate authorization.
