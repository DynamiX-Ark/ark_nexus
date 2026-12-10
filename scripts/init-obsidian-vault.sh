#!/usr/bin/env bash
set -euo pipefail

# Initialize local Obsidian vault configuration and root view files (.base / .canvas)
# from tracked defaults without overwriting existing machine-local UI state unless --force is passed.
FORCE=0
for arg in "$@"; do
  case "$arg" in
    --force|-f)
      FORCE=1
      ;;
    --help|-h)
      echo "Usage: $0 [--force]"
      echo "  Install docs/wiki/.obsidian/defaults/*.json into docs/wiki/.obsidian/ and"
      echo "  docs/wiki/.obsidian/defaults/*.{base,canvas} into docs/wiki/ if missing."
      echo "  Pass --force to overwrite existing local Obsidian UI config or view files."
      exit 0
      ;;
    *)
      echo "Unknown argument: $arg" >&2
      exit 2
      ;;
  esac
done

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
WIKI_DIR="$ROOT_DIR/docs/wiki"
OBSIDIAN_DIR="$WIKI_DIR/.obsidian"
DEFAULTS_DIR="$OBSIDIAN_DIR/defaults"

if [[ ! -d "$DEFAULTS_DIR" ]]; then
  echo "Missing defaults directory: $DEFAULTS_DIR" >&2
  exit 1
fi

mkdir -p "$OBSIDIAN_DIR"

installed=0
skipped=0

install_default() {
  local src="$1"
  local dst="$2"
  local label="$3"
  if [[ -f "$dst" && "$FORCE" -eq 0 ]]; then
    echo "skip: $label (already exists; pass --force to reset)"
    skipped=$((skipped + 1))
  else
    cp "$src" "$dst"
    echo "install: $label"
    installed=$((installed + 1))
  fi
}

for src in "$DEFAULTS_DIR"/*.json; do
  [[ -e "$src" ]] || continue
  name="$(basename "$src")"
  install_default "$src" "$OBSIDIAN_DIR/$name" ".obsidian/$name"
done

for src in "$DEFAULTS_DIR"/*.base "$DEFAULTS_DIR"/*.canvas; do
  [[ -e "$src" ]] || continue
  name="$(basename "$src")"
  install_default "$src" "$WIKI_DIR/$name" "$name"
done

echo "Done: $installed installed, $skipped skipped ($WIKI_DIR)"
