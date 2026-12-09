#!/usr/bin/env bash
set -euo pipefail

# Initialize local Obsidian vault configuration from tracked defaults without overwriting
# existing machine-local UI state unless --force is passed.
FORCE=0
for arg in "$@"; do
  case "$arg" in
    --force|-f)
      FORCE=1
      ;;
    --help|-h)
      echo "Usage: $0 [--force]"
      echo "  Install docs/wiki/.obsidian/defaults/*.json into docs/wiki/.obsidian/ if missing."
      echo "  Pass --force to overwrite existing local Obsidian UI config files."
      exit 0
      ;;
    *)
      echo "Unknown argument: $arg" >&2
      exit 2
      ;;
  esac
done

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
OBSIDIAN_DIR="$ROOT_DIR/docs/wiki/.obsidian"
DEFAULTS_DIR="$OBSIDIAN_DIR/defaults"

if [[ ! -d "$DEFAULTS_DIR" ]]; then
  echo "Missing defaults directory: $DEFAULTS_DIR" >&2
  exit 1
fi

mkdir -p "$OBSIDIAN_DIR"

installed=0
skipped=0
for src in "$DEFAULTS_DIR"/*.json; do
  [[ -e "$src" ]] || continue
  name="$(basename "$src")"
  dst="$OBSIDIAN_DIR/$name"
  if [[ -f "$dst" && "$FORCE" -eq 0 ]]; then
    echo "skip: $name (already exists; pass --force to reset)"
    skipped=$((skipped + 1))
  else
    cp "$src" "$dst"
    echo "install: $name"
    installed=$((installed + 1))
  fi
done

echo "Done: $installed installed, $skipped skipped ($OBSIDIAN_DIR)"
