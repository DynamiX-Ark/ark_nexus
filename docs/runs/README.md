# Validation Run Records

Store lightweight provenance and comparison records for cross-repo simulation checks here (see [docs/pipeline.md](../pipeline.md)).

## Rules

- **Never commit datasets, ONNX weights, checkpoints, or raw logs to Git.** Store artifacts in the approved external location and track only their IDs, locations, and checksums here.
- Keep **deployment-only parity checks** and **end-to-end simulation checks** separate — passing either is not evidence of a hardware run.
- Name files `YYYY-MM-DD-<short-slug>.md` using [`TEMPLATE.md`](TEMPLATE.md).
