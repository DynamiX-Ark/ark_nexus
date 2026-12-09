# Raw Sources (`docs/wiki/raw/`)

Layer 1 of the Ark Nexus Centroid Learning Node. Files in `raw/` are **immutable verification baselines**: the LLM reads from them to compile and update `docs/wiki/`, and never edits existing `raw/` files after creation.

## Subdirectories

| Folder | Contents | Git Tracked? |
| --- | --- | --- |
| `articles/` | Sanitized Markdown web clippings (e.g., Obsidian Web Clipper exports, technical blog notes) | Yes |
| `papers/` | Lightweight paper metadata, arXiv citations, BibTeX/Zotero receipts, and plain-text notes (no PDF blobs) | Yes |
| `repos/` | Commit-pinned repository audit snapshots from sibling checkouts and upstream reference repos | Yes |
| `sessions/` | Crystallized cross-repo debugging, experiment, or ablation session digests | Yes |
| `.local/` | Temporary dropzone for local PDFs, HTML captures, or images during an active ingest session | **No (gitignored)** |

## Naming & Privacy Rules

1. **Filename convention**: `YYYY-MM-DD-<short-kebab-slug>.md` (for example, `2026-12-07-org-baseline.md`).
2. **No binaries or copyrighted PDFs**: Never commit `.pdf`, `.onnx`, `.pt`, `.ckpt`, `.npz`, `.npy`, `.h5`, `.pkl`, `.bag`, `.mcap`, `.bvh`, or `.fbx` files. Place temporary local PDFs inside `docs/wiki/raw/.local/` while running `ingest`, then synthesize clean Markdown summaries into `docs/wiki/sources/`.
3. **Filter-on-ingest sanitization**: Before saving any tracked file under `raw/`, strip credentials, tokens, private SSH remotes, internal hostnames, and machine-local `/home/<user>/` paths (use relative repo paths such as `../menagerie_lite` instead).
4. **BibTeX / Zotero provenance**: When referencing papers already tracked in sibling `references/` libraries (such as `../motion_studio/references/retargeting.bib`), cite the BibTeX key or arXiv ID rather than duplicating PDF attachments.
