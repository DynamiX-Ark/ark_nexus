# Ark Nexus

Ark Nexus is the home repo for the DynamiX Ark motion-control pipeline:

**Motion Studio → retargeted motion data → Mimic Portal → ONNX policy bundle → RL Deploy → sim-to-sim → separately approved hardware validation.**

Start cross-repo Codex chats here. Keep implementation, CI, and repo-specific instructions in each component’s own Git repo. Use an Ark Nexus issue or chat to coordinate changes that affect more than one repo, then link the individual PRs.

| Module | Default checkout relative to Nexus | Owns |
| --- | --- | --- |
| Motion Studio | `../motion_studio` | Motion preparation, retargeting, dataset export |
| Mimic Portal | `../mimic_portal` | RL training, evaluation, ONNX export |
| RL Deploy | `../dobot-ws/rl_deploy` | Policy loading, simulation validation, diagnostics, robot runtime |

[**Menagerie Lite**](https://github.com/DynamiX-Ark/menagerie_lite) (`../menagerie_lite`) is the shared MuJoCo robot model catalog, including Lumo. It is a reference dependency alongside the three stages, not a fourth stage. Record the exact model and revision when a workflow uses it.

## Start here

1. Open this folder as a Codex project.
2. Run `./scripts/status.sh` to check the four checkout paths, commit IDs, and whether any checkout has local changes. Override paths with `ARK_MOTION_STUDIO`, `ARK_MIMIC_PORTAL`, `ARK_RL_DEPLOY`, and `ARK_MENAGERIE_LITE` (use absolute paths; legacy `DXL_*` env vars remain supported as fallbacks).
3. For a cross-repo CLI chat from this directory, use:
   ```sh
   codex --add-dir ../motion_studio --add-dir ../mimic_portal --add-dir ../dobot-ws/rl_deploy --add-dir ../menagerie_lite
   ```
   For a single-repo change, start a chat in that repo or grant access only to the checkout you need.

Start with the [shared wiki](docs/wiki.md) for cross-repo decisions, the [Centroid Humanoid Knowledge Base](docs/wiki/overview.md) ([index](docs/wiki/index.md), [5 everyday prompts & Obsidian guide](docs/wiki/GUIDE.md)) for organization-wide compiled project/embodiment/method notes, and links to the [pipeline handoffs and validation guide](docs/pipeline.md). This starter does not run training, launch simulation, or deploy to hardware.

### Antigravity

1. Open this folder as an Antigravity project for cross-repo planning and coordination.
2. In Ark Nexus's Antigravity **Project Settings**, attach the sibling checkouts (`../motion_studio`, `../mimic_portal`, `../dobot-ws/rl_deploy`, `../menagerie_lite`) as multi-folder project resources (with default branch `main`), keeping Sandbox Mode on and Non-Workspace File Access on Ask. If you only attach `ark_nexus`, grant access to the parent `dynamix_ark/` directory so `./scripts/status.sh` can inspect sibling checkouts.
3. General engineering workflows use Antigravity's native stack (`/grill-me`, `/plan`, `/goal`, `/boost`, `/teamwork`, `/compact`, `/learn` with Orchestrator). Stable DynamiX Ark–specific cross-repo skills go in [`.agents/skills/`](.agents/skills/README.md).
4. See [`GLOSSARY.md`](GLOSSARY.md), [`docs/agents/`](docs/agents/repos.md), [`docs/adr/`](docs/adr/README.md), and [`docs/runs/`](docs/runs/README.md) for the Home Repo index, issue-tracking conventions, ADRs, and simulation run-record templates.

The organization pattern is adapted from [Matt Pocock’s Home Repo pattern](https://www.youtube.com/watch?v=hWe-j78vNpc).

## Project website

The bilingual site and its demo assets live in [`site/`](site/index.html).
Preview locally from the repo root:

```sh
python3 -m http.server 8000 --bind 127.0.0.1 --directory site
```

Open [English](http://127.0.0.1:8000/) or [简体中文](http://127.0.0.1:8000/zh-CN.html).
The `gh-pages` branch preserves the original site history and has the website
at its root. Use `main:site/` for source edits. Refreshing `gh-pages` and
publishing to GitHub Pages are separate steps. The public site is built
from the root of `gh-pages`: [English](https://dynamix-ark.github.io/ark_nexus/)
· [简体中文](https://dynamix-ark.github.io/ark_nexus/zh-CN.html).

## Roadmap

The prior DynamiX Loop roadmap documentation (updated for DynamiX Ark) is under `roadmap/`: [English](roadmap/README.md)
and [简体中文](roadmap/README.zh-CN.md). Its original main history is preserved.
