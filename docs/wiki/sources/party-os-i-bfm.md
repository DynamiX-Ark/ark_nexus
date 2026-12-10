---
title: "Source: Party OS — I-BFM (2026-12-10)"
type: source
status: active
confidence: high
evidence_tier: literature-claim
created: 2026-12-10
updated: 2026-12-10
last_verified: 2026-12-10
verified_at: 2026-12-10
maturity: "upstream-fork"
sources_read:
  - "https://github.com/Roboparty/I-BFM-Code (main@4f19b33, README.md, ibfm/docs/RP1_TRAINING.md, deploy/g1_carry_box_166m/README.md, LICENSE)"
  - "https://github.com/LeCAR-Lab/BFM-Zero (README.md)"
  - "https://iamhardworking.github.io/I-BFM/"
  - "https://roboparty.com/documents/party-os?doc=i-bfm&lang=en"
  - "https://lab.roboparty.com/en/projects/i-bfm"
  - "https://arxiv.org/abs/2610.06129"
  - "https://arxiv.org/html/2610.06129"
sources_inaccessible:
  - "https://huggingface.co/datasets/HanSj77/I-BFM-166560M-replay-buffer (210 GiB replay shards not downloaded locally)"
  - "Roboparty/I-BFM-Code Git LFS weights (checkpoints/ibfm-166m, ~3.4 GB) and unbundled RP1 caches (1,171,419,979 bytes)"
  - "Vendor LuMo B002 Python protobuf module (LusterFrameStruct_pb2.py) and absent sample CSV (g1_robot_state_sample.csv)"
supersedes: []
superseded_by: null
repo_refs: {}
sources:
  - "../raw/articles/2026-12-10-party-os-i-bfm.md"
related_adrs: []
relations:
  applies_to: []
  depends_on: []
  uses: []
  validates: []
  contradicts: []
---

# Source: Party OS — I-BFM (2026-12-10)

Strictly factual source card compiled from documentation and literature in [2026-12-10-party-os-i-bfm.md](../raw/articles/2026-12-10-party-os-i-bfm.md) without inspecting implementation source code.

## Provenance

- **Raw Receipt**: [2026-12-10-party-os-i-bfm.md](../raw/articles/2026-12-10-party-os-i-bfm.md)
- **Repository & Lineage**: `Roboparty/I-BFM-Code` (`fork=False`, `89` stars, `main@4f19b33`, `2026-11-19`, **CC BY-NC 4.0**), built on `LeCAR-Lab/BFM-Zero` (`arXiv:2511.04131`, `humanoidverse`) and `MJLab 1.4.0` / `MuJoCo 3.8`; Carry deployment package (`deploy/g1_carry_box_166m/`) attributes `Roboparty/UFO` as base.
- **Paper & Pages**: `arXiv:2610.06129v1` (`2026-10-05`, Ziqi Han et al.), `iamhardworking.github.io/I-BFM/`, `roboparty.com/documents/party-os?doc=i-bfm&lang=en`, and `lab.roboparty.com/en/projects/i-bfm`.

## Key Takeaways Extracted

1. **Object- & Contact-Aware FB + LOGO**: I-BFM extends `BFM-Zero` to coupled interaction states `(s^hum, s^obj, s^con, s^id)` in a `256-D` sphere latent space (`r=16`), trained with `30%` LaFAN, `40%` Carry Box, and `30%` Kick Box priors. **LOGO** avoids blurring an 8-step mean by passing spherical log-map tangent vectors to both `s_{t+1}` (`local`) and `s_{t+8}` (`goal`) with a `4:3` residual actor objective (`beta=0.005`), lifting Carry Box SR from `51.0%` (`0.33 m`) to `94.3%` (`0.15 m`).
2. **Simulation & Hardware Numbers (Literature Claims)**: In MuJoCo G1 evaluation (`3 x 100` episodes), Paper Table I reports Carry Box `94.3 ± 3.1%` SR (`91.0%` SR-O, `89.3%` SR-R vs `1.3%` for `OmniContact`), Push Box `75.0 ± 6.6%` SR (`46.0%` SR-O, `74.3%` SR-R), and Kick Box `70.0 ± 3.6%` SR (`57.3%` SR-O, `60.0%` SR-R). The project website and `roboparty.com` instead list `90.00% / 85.33% / 84.67%` (Push) and `81.67% / 79.67% / 86.67%` (Kick). Real-world Unitree G1 demos run at `50 Hz` (`1,252`-dim actor input -> `29` actions) using external LuMo MoCap for robot root and `0.35 m / 0.7 kg` box poses.
3. **Deployment & RP1 Release Scope**: `roboparty.com` states the repo excludes real-robot deployment software, whereas `I-BFM-Code@4f19b33` later added `deploy/g1_carry_box_166m/` (G1 Carry Box ONNX/DDS deploy requiring LuMo MoCap) and `ibfm/docs/RP1_TRAINING.md` (RP1 28-DoF official-PD config + sim video, without bundled RP1 checkpoint or caches). Push Box, Kick Box, and RP1 real-robot deployment code remain unshipped.

## Wiki Pages Updated

- [Project: I-BFM (Interactive Behavioral Foundation Model)](../projects/i-bfm.md)
