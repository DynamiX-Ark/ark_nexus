# DynamiX Loop Repository Map

DLN is the Home Repo for the DynamiX Loop motion-control pipeline. Use this index to locate sibling checkouts, remotes, and ownership boundaries.

| Repository | Default checkout relative to DLN | Override env var | Remote | Owns |
| --- | --- | --- | --- | --- |
| **DynamiX Loop Nexus (DLN)** | `.` | — | [Dynamicx-Loop/dynamix_loop_nexus](https://github.com/Dynamicx-Loop/dynamix_loop_nexus) | Home repo: cross-repo wiki, contracts, ADRs, run records, shared tooling & skills |
| **Motion Studio** | `../motion_studio` | `DXL_MOTION_STUDIO` | [Dynamicx-Loop/motion_studio](https://github.com/Dynamicx-Loop/motion_studio) | Motion preparation, retargeting, dataset export |
| **Mimic Portal** | `../mimic_portal` | `DXL_MIMIC_PORTAL` | [Dynamicx-Loop/mimic_portal](https://github.com/Dynamicx-Loop/mimic_portal) | RL training, evaluation, ONNX policy export |
| **RL Deploy** | `../dobot-ws/rl_deploy` | `DXL_RL_DEPLOY` | Local workspace checkout (add remote URL if hosted) | Policy loading, simulation validation, diagnostics, robot runtime |
| **Menagerie Lite** | `../menagerie_lite` | `DXL_MENAGERIE_LITE` | [Dynamicx-Loop/menagerie_lite](https://github.com/Dynamicx-Loop/menagerie_lite) | Shared MuJoCo robot model catalog (including Lumo); reference dependency, not a pipeline stage |

## Cross-repo operating checklist

1. Run [`./scripts/status.sh`](../../scripts/status.sh) from DLN to check checkout paths, branches, commit IDs, and local changes. (Set `DXL_*` env vars to absolute paths if any checkout lives elsewhere.)
2. Before editing a module, locate and read its own `AGENTS.md` / repo instructions.
3. Verify the target directory's Git root (`git rev-parse --show-toplevel`) and working tree status (`git status --short`), and preserve existing user changes.
4. Keep implementation, CI, and per-module tests inside each owning repository — do not move module code into DLN.
5. Do not add datasets, model weights, credentials, or raw logs to Git, and do not push, publish, or initiate hardware runs without separate authorization.
