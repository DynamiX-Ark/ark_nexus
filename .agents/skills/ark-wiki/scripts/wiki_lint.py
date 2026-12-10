#!/usr/bin/env python3
"""Deterministic validator, privacy guard, and typed-graph impact tool for docs/wiki/."""

from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
from collections import defaultdict
from dataclasses import dataclass, field
from datetime import date
from pathlib import Path
from urllib.parse import unquote

COMPILED_DIR_TYPES = {
    "projects": "project",
    "embodiments": "embodiment",
    "concepts": "concept",
    "comparisons": "comparison",
    "datasets": "dataset",
    "handoffs": "handoff",
    "sources": "source",
}

VALID_STATUSES = {"draft", "active", "stale", "superseded"}
VALID_CONFIDENCE = {"high", "medium", "low"}
VALID_EVIDENCE_TIERS = {
    "literature-claim",
    "code-inspected",
    "kinematic-only",
    "sim-validated",
    "hardware-validated",
}
VALID_REPO_KEYS = {
    "menagerie_lite",
    "motion_studio",
    "mimic_portal",
    "rl_deploy",
    "ark_nexus",
}
VALID_RELATION_KEYS = {
    "applies_to",
    "depends_on",
    "uses",
    "validates",
    "contradicts",
}
VALID_LOG_OPS = {
    "bootstrap",
    "ingest",
    "sync-repo",
    "crystallize",
    "query",
    "lint",
    "promote",
}

REQUIRED_FRONTMATTER_KEYS = {
    "title",
    "type",
    "status",
    "confidence",
    "evidence_tier",
    "created",
    "updated",
    "last_verified",
    "supersedes",
    "superseded_by",
    "repo_refs",
    "sources",
    "related_adrs",
    "relations",
}

FORBIDDEN_EXTENSIONS = {
    ".pdf",
    ".onnx",
    ".pt",
    ".pth",
    ".ckpt",
    ".safetensors",
    ".npz",
    ".npy",
    ".h5",
    ".pkl",
    ".bag",
    ".mcap",
    ".bvh",
    ".fbx",
    ".tar.gz",
}

PRIVACY_PATTERNS = [
    ("machine-local home path", re.compile(r"/home/[A-Za-z0-9._-]+/")),
    ("machine-local macOS user path", re.compile(r"/Users/[A-Za-z0-9._-]+/")),
    ("non-GitHub SSH git remote", re.compile(r"ssh://git@(?!github\.com\b)[A-Za-z0-9._-]+")),
    ("private key block", re.compile(r"-----BEGIN [A-Z0-9 ]*PRIVATE KEY-----")),
    ("GitHub personal access token", re.compile(r"\bgh[pousr]_[A-Za-z0-9_]{20,}\b")),
    ("AWS access key ID", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
]

SIBLING_REPO_DEFAULTS = {
    "menagerie_lite": ("ARK_MENAGERIE_LITE", "DXL_MENAGERIE_LITE", "../menagerie_lite"),
    "motion_studio": ("ARK_MOTION_STUDIO", "DXL_MOTION_STUDIO", "../motion_studio"),
    "mimic_portal": ("ARK_MIMIC_PORTAL", "DXL_MIMIC_PORTAL", "../mimic_portal"),
    "rl_deploy": ("ARK_RL_DEPLOY", "DXL_RL_DEPLOY", "../dobot-ws/rl_deploy"),
}

DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
SHA_RE = re.compile(r"^[0-9a-f]{7,40}$")
LINK_RE = re.compile(r"(?<!!)\[[^\]]+\]\(([^)]+)\)")
HEADING_RE = re.compile(r"^(#{1,6})\s+(.+?)\s*#*\s*$")
LOG_ENTRY_RE = re.compile(r"^##\s+\[(\d{4}-\d{2}-\d{2})\]\s+([a-z-]+)\s+\|\s+(.+)$")


@dataclass
class LintResult:
    errors: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)
    infos: list[str] = field(default_factory=list)


def strip_quotes(val: str) -> str:
    val = val.strip()
    if len(val) >= 2 and ((val[0] == '"' and val[-1] == '"') or (val[0] == "'" and val[-1] == "'")):
        return val[1:-1]
    return val


def split_inline_list(raw: str) -> list[str]:
    inner = raw.strip()[1:-1].strip()
    if not inner:
        return []
    items: list[str] = []
    cur: list[str] = []
    quote: str | None = None
    for ch in inner:
        if quote:
            cur.append(ch)
            if ch == quote:
                quote = None
        else:
            if ch in ('"', "'"):
                quote = ch
                cur.append(ch)
            elif ch == ",":
                item = "".join(cur).strip()
                if item:
                    items.append(strip_quotes(item))
                cur = []
            else:
                cur.append(ch)
    tail = "".join(cur).strip()
    if tail:
        items.append(strip_quotes(tail))
    return items


def strip_inline_comment(line: str) -> str:
    quote: str | None = None
    for idx, ch in enumerate(line):
        if quote:
            if ch == quote:
                quote = None
        else:
            if ch in ('"', "'"):
                quote = ch
            elif ch == "#" and (idx == 0 or line[idx - 1].isspace()):
                return line[:idx].rstrip()
    return line.rstrip()


def parse_scalar_or_inline(val: str):
    val = val.strip()
    if val in ("null", "~", ""):
        return None
    if val == "{}":
        return {}
    if val.startswith("[") and val.endswith("]"):
        return split_inline_list(val)
    return strip_quotes(val)


def parse_frontmatter(text: str, rel_path: str) -> tuple[dict | None, str, str | None]:
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return None, text, f"{rel_path}: missing YAML frontmatter opening '---'"
    end_idx = None
    for idx in range(1, len(lines)):
        if lines[idx].strip() == "---":
            end_idx = idx
            break
    if end_idx is None:
        return None, text, f"{rel_path}: missing YAML frontmatter closing '---'"

    fm_lines = lines[1:end_idx]
    body = "\n".join(lines[end_idx + 1 :])
    data: dict = {}
    i = 0
    while i < len(fm_lines):
        raw_line = strip_inline_comment(fm_lines[i])
        if not raw_line.strip():
            i += 1
            continue
        if raw_line.startswith(" "):
            return None, body, f"{rel_path}: unexpected indentation at frontmatter line {i + 2}"
        if ":" not in raw_line:
            return None, body, f"{rel_path}: invalid frontmatter line {i + 2}: {raw_line!r}"
        key, rest = raw_line.split(":", 1)
        key = key.strip()
        rest = rest.strip()
        if rest:
            data[key] = parse_scalar_or_inline(rest)
            i += 1
            continue

        # Block value (list of `- item` or nested 2-space dict)
        j = i + 1
        block_lines: list[str] = []
        while j < len(fm_lines):
            nxt = strip_inline_comment(fm_lines[j])
            if not nxt.strip():
                j += 1
                continue
            if not nxt.startswith(" "):
                break
            block_lines.append(nxt)
            j += 1

        if not block_lines:
            data[key] = {}
        elif block_lines[0].lstrip().startswith("- "):
            items = []
            for bl in block_lines:
                stripped = bl.lstrip()
                if not stripped.startswith("- "):
                    return None, body, f"{rel_path}: invalid list item under '{key}': {bl!r}"
                items.append(strip_quotes(stripped[2:].strip()))
            data[key] = items
        else:
            nested: dict = {}
            k = 0
            while k < len(block_lines):
                nline = block_lines[k]
                if ":" not in nline:
                    return None, body, f"{rel_path}: invalid nested entry under '{key}': {nline!r}"
                subk, subrest = nline.strip().split(":", 1)
                subk = subk.strip()
                subrest = subrest.strip()
                if subrest:
                    nested[subk] = parse_scalar_or_inline(subrest)
                    k += 1
                else:
                    subitems = []
                    m = k + 1
                    base_indent = len(nline) - len(nline.lstrip())
                    while m < len(block_lines):
                        subline = block_lines[m]
                        sub_indent = len(subline) - len(subline.lstrip())
                        if sub_indent <= base_indent and not subline.lstrip().startswith("- "):
                            break
                        if subline.lstrip().startswith("- "):
                            subitems.append(strip_quotes(subline.lstrip()[2:].strip()))
                            m += 1
                        else:
                            break
                    nested[subk] = subitems
                    k = m
            data[key] = nested
        i = j

    return data, body, None


def iter_non_fenced_lines(text: str):
    in_fence = False
    fence_marker = ""
    for lineno, line in enumerate(text.splitlines(), start=1):
        stripped = line.lstrip()
        if stripped.startswith("```") or stripped.startswith("~~~"):
            marker = stripped[:3]
            if not in_fence:
                in_fence = True
                fence_marker = marker
            elif marker == fence_marker:
                in_fence = False
                fence_marker = ""
            continue
        if not in_fence:
            yield lineno, line


def github_slug(heading: str) -> str:
    text = heading.strip().lower()
    # Remove markdown link formatting `[text](url)` -> `text`
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    text = re.sub(r"[`*_~]", "", text)
    out = []
    for ch in text:
        if ch.isalnum() or ch in (" ", "-", "_"):
            out.append("-" if ch == " " else ch)
    return "".join(out)


def extract_headings(text: str) -> set[str]:
    counts: dict[str, int] = defaultdict(int)
    anchors: set[str] = set()
    for _, line in iter_non_fenced_lines(text):
        m = HEADING_RE.match(line)
        if not m:
            continue
        base = github_slug(m.group(2))
        if not base:
            continue
        idx = counts[base]
        counts[base] += 1
        anchors.add(base if idx == 0 else f"{base}-{idx}")
    return anchors


def strip_inline_code(line: str) -> str:
    return re.sub(r"`[^`]*`", "", line)


def extract_markdown_links(text: str) -> list[tuple[int, str]]:
    found: list[tuple[int, str]] = []
    for lineno, line in iter_non_fenced_lines(text):
        cleaned = strip_inline_code(line)
        for m in LINK_RE.finditer(cleaned):
            target = m.group(1).strip()
            if target:
                found.append((lineno, target))
    return found


def is_valid_date(val: object) -> bool:
    if not isinstance(val, str) or not DATE_RE.match(val):
        return False
    try:
        date.fromisoformat(val)
        return True
    except ValueError:
        return False


def resolve_sibling_repo(repo_key: str, repo_root: Path) -> Path | None:
    if repo_key == "ark_nexus":
        return repo_root
    if repo_key not in SIBLING_REPO_DEFAULTS:
        return None
    env_name, legacy_env, rel_default = SIBLING_REPO_DEFAULTS[repo_key]
    override = os.environ.get(env_name) or os.environ.get(legacy_env)
    candidate = Path(override) if override else (repo_root / rel_default).resolve()
    return candidate if candidate.exists() else None


def git_head_short_sha(path: Path) -> str | None:
    try:
        res = subprocess.run(
            ["git", "-C", str(path), "rev-parse", "--short=7", "HEAD"],
            capture_output=True,
            text=True,
            check=True,
            timeout=5,
        )
        return res.stdout.strip()
    except Exception:
        return None


def git_is_ancestor(path: Path, old_sha: str, new_sha: str) -> bool | None:
    try:
        res = subprocess.run(
            ["git", "-C", str(path), "merge-base", "--is-ancestor", old_sha, new_sha],
            capture_output=True,
            text=True,
            timeout=5,
        )
        return res.returncode == 0
    except Exception:
        return None


def is_under(path: Path, parent: Path) -> bool:
    try:
        path.resolve().relative_to(parent.resolve())
        return True
    except ValueError:
        return False


def validate_wiki(wiki_root: Path, check_repos: bool = False) -> tuple[LintResult, dict[Path, dict], dict[Path, set[Path]], dict[Path, list[tuple[str, Path]]]]:
    result = LintResult()
    repo_root = wiki_root.parent.parent if wiki_root.name == "wiki" and wiki_root.parent.name == "docs" else wiki_root.parent
    resolved_wiki_root = wiki_root.resolve()

    def obsidian_default_fallback(target: Path) -> bool:
        """Allow root .base/.canvas links to resolve to tracked .obsidian/defaults/ on fresh clones."""
        return (
            target.parent == resolved_wiki_root
            and target.suffix in {".base", ".canvas"}
            and (wiki_root / ".obsidian" / "defaults" / target.name).is_file()
        )

    # 1. Required control files
    required_controls = [
        wiki_root / "SCHEMA.md",
        wiki_root / "overview.md",
        wiki_root / "index.md",
        wiki_root / "log.md",
        wiki_root / "raw" / "README.md",
    ]
    for ctrl in required_controls:
        if not ctrl.is_file():
            result.errors.append(f"Missing required wiki control file: {ctrl.relative_to(wiki_root)}")

    # 2. Binary & privacy scan across docs/wiki/ (excluding raw/.local/)
    local_dropzone = (wiki_root / "raw" / ".local").resolve()
    all_wiki_files: list[Path] = []
    for p in sorted(wiki_root.rglob("*")):
        if p.is_dir() or is_under(p, local_dropzone):
            continue
        all_wiki_files.append(p)
        lower_name = p.name.lower()
        for ext in FORBIDDEN_EXTENSIONS:
            if lower_name.endswith(ext):
                result.errors.append(f"Forbidden binary/archive artifact in tracked wiki: {p.relative_to(wiki_root)}")
        if p.suffix == ".md":
            try:
                content = p.read_text(encoding="utf-8")
            except Exception as exc:
                result.errors.append(f"Unreadable markdown file {p.relative_to(wiki_root)}: {exc}")
                continue
            for label, pat in PRIVACY_PATTERNS:
                m = pat.search(content)
                if m:
                    result.errors.append(f"Privacy violation ({label}) in {p.relative_to(wiki_root)}")

    # 3. Parse compiled pages and validate frontmatter
    compiled_pages: dict[Path, dict] = {}
    page_texts: dict[Path, str] = {}
    heading_cache: dict[Path, set[str]] = {}

    def get_headings(target: Path) -> set[str]:
        if target not in heading_cache:
            heading_cache[target] = extract_headings(target.read_text(encoding="utf-8"))
        return heading_cache[target]

    for folder_name, expected_type in COMPILED_DIR_TYPES.items():
        folder = wiki_root / folder_name
        if not folder.is_dir():
            result.errors.append(f"Missing compiled category directory: {folder_name}/")
            continue
        for md_file in sorted(folder.glob("*.md")):
            rel = md_file.relative_to(wiki_root).as_posix()
            text = md_file.read_text(encoding="utf-8")
            page_texts[md_file.resolve()] = text
            fm, _, err = parse_frontmatter(text, rel)
            if err:
                result.errors.append(err)
                continue
            assert fm is not None
            compiled_pages[md_file.resolve()] = fm

            missing_keys = REQUIRED_FRONTMATTER_KEYS - set(fm.keys())
            if missing_keys:
                result.errors.append(f"{rel}: missing frontmatter keys: {sorted(missing_keys)}")
                continue

            if not isinstance(fm["title"], str) or not fm["title"].strip():
                result.errors.append(f"{rel}: 'title' must be a non-empty string")
            if fm["type"] != expected_type:
                result.errors.append(f"{rel}: 'type' is {fm['type']!r}, expected {expected_type!r} for {folder_name}/")
            if fm["status"] not in VALID_STATUSES:
                result.errors.append(f"{rel}: invalid status {fm['status']!r}")
            if fm["confidence"] not in VALID_CONFIDENCE:
                result.errors.append(f"{rel}: invalid confidence {fm['confidence']!r}")
            if fm["evidence_tier"] not in VALID_EVIDENCE_TIERS:
                result.errors.append(f"{rel}: invalid evidence_tier {fm['evidence_tier']!r}")

            for dkey in ("created", "updated", "last_verified"):
                if not is_valid_date(fm[dkey]):
                    result.errors.append(f"{rel}: '{dkey}' must be YYYY-MM-DD, got {fm[dkey]!r}")

            if not isinstance(fm["sources"], list) or len(fm["sources"]) == 0:
                result.errors.append(f"{rel}: 'sources' must be a non-empty list")
            else:
                for src in fm["sources"]:
                    src_target = (md_file.parent / src).resolve()
                    if not src_target.exists():
                        result.errors.append(f"{rel}: frontmatter source path does not exist: {src}")

            if not isinstance(fm["supersedes"], list):
                result.errors.append(f"{rel}: 'supersedes' must be a list")
            if fm["status"] == "superseded" and not fm["superseded_by"]:
                result.errors.append(f"{rel}: status is 'superseded' but 'superseded_by' is null/empty")

            if not isinstance(fm["repo_refs"], dict):
                result.errors.append(f"{rel}: 'repo_refs' must be a mapping")
            else:
                for rk, sha in fm["repo_refs"].items():
                    if rk not in VALID_REPO_KEYS:
                        result.errors.append(f"{rel}: unknown repo_refs key {rk!r}")
                    elif not isinstance(sha, str) or not SHA_RE.match(sha):
                        result.errors.append(f"{rel}: invalid short git SHA for repo_refs.{rk}: {sha!r}")

            if not isinstance(fm["related_adrs"], list):
                result.errors.append(f"{rel}: 'related_adrs' must be a list")
            else:
                for adr in fm["related_adrs"]:
                    adr_target = (md_file.parent / adr).resolve()
                    if not adr_target.exists():
                        result.errors.append(f"{rel}: related_adrs target does not exist: {adr}")

            if not isinstance(fm["relations"], dict):
                result.errors.append(f"{rel}: 'relations' must be a mapping")
            else:
                for rel_kind, targets in fm["relations"].items():
                    if rel_kind not in VALID_RELATION_KEYS:
                        result.errors.append(f"{rel}: unknown relations key {rel_kind!r}")
                    elif not isinstance(targets, list):
                        result.errors.append(f"{rel}: relations.{rel_kind} must be a list")

    # 4. Validate supersession symmetry & typed relation targets
    forward_relations: dict[Path, list[tuple[str, Path]]] = defaultdict(list)
    inbound_edges: dict[Path, set[Path]] = defaultdict(set)

    for page_path, fm in compiled_pages.items():
        rel = page_path.relative_to(wiki_root.resolve()).as_posix()
        for old_rel in fm.get("supersedes", []) if isinstance(fm.get("supersedes"), list) else []:
            old_path = (page_path.parent / old_rel).resolve()
            if not old_path.exists():
                result.errors.append(f"{rel}: supersedes target does not exist: {old_rel}")
            elif old_path in compiled_pages:
                sup_by = compiled_pages[old_path].get("superseded_by")
                expected = (old_path.parent / sup_by).resolve() if sup_by else None
                if expected != page_path:
                    result.errors.append(f"{rel}: supersedes {old_rel}, but target's superseded_by does not point back")

        sup_by = fm.get("superseded_by")
        if isinstance(sup_by, str) and sup_by:
            new_path = (page_path.parent / sup_by).resolve()
            if not new_path.exists():
                result.errors.append(f"{rel}: superseded_by target does not exist: {sup_by}")

        rels = fm.get("relations")
        if isinstance(rels, dict):
            for rel_kind, targets in rels.items():
                if not isinstance(targets, list):
                    continue
                for t in targets:
                    t_path = (page_path.parent / t).resolve()
                    if not t_path.exists():
                        result.errors.append(f"{rel}: relations.{rel_kind} target does not exist: {t}")
                    else:
                        forward_relations[page_path].append((rel_kind, t_path))
                        inbound_edges[t_path].add(page_path)

    # 5. Validate markdown links & anchors across docs/wiki.md and all non-.local .md files
    md_files_to_check = [p for p in all_wiki_files if p.suffix == ".md"]
    gateway_wiki_md = wiki_root.parent / "wiki.md"
    if gateway_wiki_md.is_file():
        md_files_to_check.append(gateway_wiki_md)

    index_path = (wiki_root / "index.md").resolve()
    log_path = (wiki_root / "log.md").resolve()
    indexed_targets: set[Path] = set()

    for md_file in md_files_to_check:
        resolved_src = md_file.resolve()
        text = page_texts.get(resolved_src) or md_file.read_text(encoding="utf-8")
        try:
            display_src = md_file.relative_to(wiki_root).as_posix()
        except ValueError:
            display_src = md_file.name

        for lineno, raw_target in extract_markdown_links(text):
            if raw_target.startswith(("http://", "https://", "mailto:", "zotero://")):
                continue
            if raw_target.startswith("#"):
                anchor = unquote(raw_target[1:])
                if anchor and anchor not in get_headings(resolved_src):
                    result.errors.append(f"{display_src}:{lineno}: broken self-anchor #{anchor}")
                continue

            path_part, _, anchor = raw_target.partition("#")
            path_part = unquote(path_part)
            target_path = (md_file.parent / path_part).resolve()
            if not target_path.exists() and not obsidian_default_fallback(target_path):
                result.errors.append(f"{display_src}:{lineno}: broken relative link -> {raw_target}")
                continue
            if anchor and target_path.suffix == ".md":
                if anchor not in get_headings(target_path):
                    result.errors.append(f"{display_src}:{lineno}: broken anchor #{anchor} in {path_part}")

            if resolved_src == index_path and target_path in compiled_pages:
                indexed_targets.add(target_path)
            elif resolved_src not in (index_path, log_path) and target_path in compiled_pages and target_path != resolved_src:
                inbound_edges[target_path].add(resolved_src)

    # 6. Index parity & orphan check
    if index_path.is_file():
        for page_path in sorted(compiled_pages):
            rel = page_path.relative_to(wiki_root.resolve()).as_posix()
            if page_path not in indexed_targets:
                result.errors.append(f"Unindexed compiled page missing from index.md: {rel}")
            if not inbound_edges.get(page_path):
                result.errors.append(f"Orphan compiled page (zero inbound links/relations outside index.md & log.md): {rel}")

    # 7. log.md format check
    if log_path.is_file():
        log_text = log_path.read_text(encoding="utf-8")
        log_entries = 0
        for lineno, line in enumerate(log_text.splitlines(), start=1):
            if line.startswith("## ["):
                m = LOG_ENTRY_RE.match(line)
                if not m:
                    result.errors.append(f"log.md:{lineno}: malformed log heading: {line!r}")
                else:
                    if not is_valid_date(m.group(1)):
                        result.errors.append(f"log.md:{lineno}: invalid date {m.group(1)!r}")
                    if m.group(2) not in VALID_LOG_OPS:
                        result.errors.append(f"log.md:{lineno}: unknown log operation {m.group(2)!r}")
                    log_entries += 1
        if log_entries == 0:
            result.errors.append("log.md: must contain at least one '## [YYYY-MM-DD] <op> | <Title>' entry")

    # 8. Validate Obsidian config JSONs & JSON Canvas boards
    tracked_obsidian_jsons = (
        "app.json",
        "appearance.json",
        "bookmarks.json",
        "core-plugins.json",
        "graph.json",
        "types.json",
    )
    obsidian_dir = wiki_root / ".obsidian"
    if obsidian_dir.is_dir():
        defaults_dir = obsidian_dir / "defaults"
        for fname in tracked_obsidian_jsons:
            for base_dir, label_prefix in ((obsidian_dir, ".obsidian"), (defaults_dir, ".obsidian/defaults")):
                jf = base_dir / fname
                if not jf.is_file():
                    continue
                try:
                    parsed = json.loads(jf.read_text(encoding="utf-8"))
                except Exception as exc:
                    result.errors.append(f"{label_prefix}/{fname}: invalid JSON: {exc}")
                    continue
                if base_dir == obsidian_dir and fname == "bookmarks.json" and isinstance(parsed, dict):
                    for item in parsed.get("items") or []:
                        if isinstance(item, dict) and item.get("type") == "file":
                            bpath = item.get("path")
                            if not isinstance(bpath, str):
                                result.errors.append(f".obsidian/bookmarks.json: missing target {bpath!r}")
                                continue
                            b_target = (wiki_root / bpath).resolve()
                            if not b_target.exists() and not obsidian_default_fallback(b_target):
                                result.errors.append(f".obsidian/bookmarks.json: missing target {bpath!r}")

    for canvas_file in sorted(wiki_root.rglob("*.canvas")):
        if is_under(canvas_file, local_dropzone):
            continue
        rel_c = canvas_file.relative_to(wiki_root).as_posix()
        try:
            cdata = json.loads(canvas_file.read_text(encoding="utf-8"))
        except Exception as exc:
            result.errors.append(f"{rel_c}: invalid JSON Canvas: {exc}")
            continue
        if isinstance(cdata, dict):
            for node in cdata.get("nodes") or []:
                if isinstance(node, dict) and node.get("type") == "file":
                    nfile = node.get("file")
                    if not isinstance(nfile, str) or not (wiki_root / nfile).exists():
                        result.errors.append(f"{rel_c}: broken file node -> {nfile!r}")

    # 9. Optional cross-repo commit-drift check
    if check_repos:
        live_heads: dict[str, str | None] = {}
        repo_paths: dict[str, Path | None] = {}
        for rk in sorted(VALID_REPO_KEYS):
            rp = resolve_sibling_repo(rk, repo_root)
            repo_paths[rk] = rp
            if rp is None:
                live_heads[rk] = None
                result.infos.append(f"Sibling checkout unavailable for commit-drift check: {rk}")
            else:
                live_heads[rk] = git_head_short_sha(rp)
                result.infos.append(f"Checked {rk} HEAD: {live_heads[rk]}")

        for page_path, fm in sorted(compiled_pages.items()):
            rel = page_path.relative_to(wiki_root.resolve()).as_posix()
            refs = fm.get("repo_refs") or {}
            for rk, recorded_sha in refs.items():
                head = live_heads.get(rk)
                rp = repo_paths.get(rk)
                if not head or not rp:
                    continue
                if not (head.startswith(recorded_sha) or recorded_sha.startswith(head)):
                    if git_is_ancestor(rp, recorded_sha, head):
                        result.warnings.append(
                            f"Commit drift on {rel}: {rk} moved from {recorded_sha} -> {head} (consider sync-repo)"
                        )
                    else:
                        result.warnings.append(
                            f"Commit mismatch on {rel}: {rk} recorded {recorded_sha} vs live HEAD {head}"
                        )

    return result, compiled_pages, inbound_edges, forward_relations


def render_impact(target_path: Path, wiki_root: Path, compiled_pages: dict[Path, dict], inbound_edges: dict[Path, set[Path]], forward_relations: dict[Path, list[tuple[str, Path]]]) -> str:
    resolved = target_path.resolve()
    wiki_res = wiki_root.resolve()
    if resolved not in compiled_pages:
        raise ValueError(f"Target is not a compiled wiki page: {target_path}")
    lines = [f"# Impact Analysis: {resolved.relative_to(wiki_res).as_posix()}", ""]
    fm = compiled_pages[resolved]
    lines.append(f"- **Title**: {fm.get('title')}")
    lines.append(f"- **Type / Status / Evidence**: `{fm.get('type')}` | `{fm.get('status')}` | `{fm.get('evidence_tier')}`")
    lines.append("")
    lines.append("## Outbound Typed Relations")
    rels = forward_relations.get(resolved, [])
    if not rels:
        lines.append("- _(none)_")
    else:
        for kind, dst in rels:
            lines.append(f"- `{kind}` -> `{dst.relative_to(wiki_res).as_posix()}`")
    lines.append("")
    lines.append("## Inbound Dependents & References (Blast Radius)")
    inbound = sorted(inbound_edges.get(resolved, set()))
    if not inbound:
        lines.append("- _(none)_")
    else:
        for src in inbound:
            rel_src = src.relative_to(wiki_res).as_posix()
            src_rels = [k for k, dst in forward_relations.get(src, []) if dst == resolved]
            edge_note = f" via `{', '.join(src_rels)}`" if src_rels else " via markdown link"
            lines.append(f"- `{rel_src}`{edge_note}")
    return "\n".join(lines)


def find_unprocessed_raw(wiki_root: Path, compiled_pages: dict[Path, dict]) -> list[str]:
    raw_dir = (wiki_root / "raw").resolve()
    if not raw_dir.is_dir():
        return []
    ingested: set[Path] = set()
    for page_path, fm in compiled_pages.items():
        if fm.get("type") != "source":
            continue
        for src in fm.get("sources") or []:
            if isinstance(src, str):
                ingested.add((page_path.parent / src).resolve())

    local_assets = (raw_dir / ".local" / "assets").resolve()
    unprocessed: list[str] = []
    for p in sorted(raw_dir.rglob("*")):
        if p.is_dir() or p.name == ".gitkeep" or p.resolve() == (raw_dir / "README.md").resolve():
            continue
        if is_under(p, local_assets):
            continue
        is_local = is_under(p, raw_dir / ".local")
        if not is_local and p.suffix.lower() not in (".md", ".txt"):
            continue
        if p.resolve() not in ingested:
            unprocessed.append(p.relative_to(wiki_root).as_posix())
    return unprocessed


def render_report(wiki_root: Path, res: LintResult, compiled_pages: dict[Path, dict]) -> str:
    today = date.today().isoformat()
    lines = [
        f"# Ark Nexus Centroid Wiki Lint Report ({today})",
        "",
        f"- **Wiki root**: `docs/wiki/`",
        f"- **Compiled pages checked**: {len(compiled_pages)}",
        f"- **Errors**: {len(res.errors)}",
        f"- **Warnings**: {len(res.warnings)}",
        "",
        "## Errors",
    ]
    lines.extend([f"- {e}" for e in res.errors] or ["- _(none)_"])
    lines.append("")
    lines.append("## Warnings")
    lines.extend([f"- {w}" for w in res.warnings] or ["- _(none)_"])
    lines.append("")
    lines.append("## Repo & Environment Notes")
    lines.extend([f"- {i}" for i in res.infos] or ["- _(none)_"])
    lines.append("")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="Lint and inspect the Ark Nexus Centroid Humanoid LLM Wiki.")
    parser.add_argument("--wiki-root", type=Path, default=None, help="Path to docs/wiki (auto-detected by default).")
    parser.add_argument("--check-repos", action="store_true", help="Check repo_refs SHAs against sibling checkouts.")
    parser.add_argument("--unprocessed", action="store_true", help="List raw/ and raw/.local/ inputs not yet cited by any sources/ card.")
    parser.add_argument("--impact", type=Path, default=None, help="Print typed-graph dependencies and blast radius for a page.")
    parser.add_argument("--report", type=Path, default=None, help="Write a Markdown lint report to this path.")
    args = parser.parse_args()

    if args.wiki_root is not None:
        wiki_root = args.wiki_root.resolve()
    else:
        wiki_root = (Path(__file__).resolve().parents[4] / "docs" / "wiki").resolve()

    if not wiki_root.is_dir():
        print(f"ERROR: wiki root not found: {wiki_root}", file=sys.stderr)
        return 2

    res, compiled_pages, inbound_edges, forward_relations = validate_wiki(wiki_root, check_repos=args.check_repos)

    if args.impact is not None:
        target = args.impact if args.impact.is_absolute() else (Path.cwd() / args.impact)
        if not target.exists():
            target = wiki_root / args.impact
        try:
            print(render_impact(target, wiki_root, compiled_pages, inbound_edges, forward_relations))
        except ValueError as exc:
            print(f"ERROR: {exc}", file=sys.stderr)
            return 2

    if args.unprocessed:
        pending = find_unprocessed_raw(wiki_root, compiled_pages)
        print(f"Unprocessed raw files ({len(pending)}):")
        if not pending:
            print("- (none)")
        else:
            for item in pending:
                print(f"- {item}")

    if args.report is not None:
        report_path = args.report if args.report.is_absolute() else (Path.cwd() / args.report)
        report_path.parent.mkdir(parents=True, exist_ok=True)
        report_path.write_text(render_report(wiki_root, res, compiled_pages), encoding="utf-8")

    print(
        f"wiki_lint: {len(compiled_pages)} compiled pages | "
        f"{len(res.errors)} errors | {len(res.warnings)} warnings"
    )
    for err in res.errors:
        print(f"ERROR: {err}", file=sys.stderr)
    for warn in res.warnings:
        print(f"WARN:  {warn}")
    for info in res.infos:
        print(f"INFO:  {info}")

    return 1 if res.errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
