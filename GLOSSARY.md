# DynamiX Loop Glossary

Canonical terms and boundaries used across DynamiX Loop Nexus (DLN). Cross-repo interfaces are still under active development — always verify contracts against the actual code in each module before standardizing (see [docs/wiki.md](docs/wiki.md) and [docs/pipeline.md](docs/pipeline.md)).

## Repositories and pipeline stages

- **DynamiX Loop Nexus (DLN)**: Home repo for the DynamiX Loop motion-control pipeline (`Motion Studio → retargeted motion data → Mimic Portal → ONNX policy bundle → RL Deploy → sim-to-sim → separately approved hardware validation`). Holds cross-repo wiki, contracts, ADRs, run records, and shared tooling/skills — never module implementations, datasets, model weights, or raw logs.
- **Motion Studio**: Stage 1 ([`../motion_studio`](docs/agents/repos.md)) — owns motion preparation, retargeting, and dataset export.
- **Mimic Portal**: Stage 2 ([`../mimic_portal`](docs/agents/repos.md)) — owns RL training, evaluation, and ONNX policy bundle export.
- **RL Deploy**: Stage 3 ([`../dobot-ws/rl_deploy`](docs/agents/repos.md)) — owns policy loading, simulation validation, diagnostics, and robot runtime.
- **Menagerie Lite**: Shared MuJoCo robot model catalog ([`../menagerie_lite`](docs/agents/repos.md)), including Lumo. It is a reference dependency alongside the three stages, not a fourth stage. Always record the exact model path, variant (including hand and actuator configuration), and Git commit, and verify joint ordering and actuator conventions in each consumer before treating models as interchangeable.

## Platforms and validation concepts

- **Lumo**: Humanoid robot platform targeted by the DynamiX Loop motion-control pipeline.
- **Deployment-only parity check (sim-to-sim)**: Validation check comparing the current and refactored deployment paths in simulation using the same known-good ONNX policy bundle, robot configuration, test inputs, and predefined comparison tolerances (input preprocessing, policy outputs, joint commands, and simulation result).
- **End-to-end simulation check**: Validation check running a motion from Motion Studio export through Mimic Portal training/export into RL Deploy simulation. Tracked separately from the deployment-only parity check; passing either simulation check is **not** evidence of a hardware run.
- **Run record**: Versioned markdown provenance record under [`docs/runs/`](docs/runs/README.md) capturing the module Git commit IDs, cleanliness/patch references, motion artifact ID, model artifact ID and checksum, robot config version, Menagerie Lite provenance, validation evidence, and known limitations. Binary artifacts and raw logs stay outside Git.
