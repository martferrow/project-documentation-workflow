#!/usr/bin/env python3
"""Validate the local project-documentation contract."""

from __future__ import annotations

import argparse
import shutil
import struct
import subprocess
import sys
from pathlib import Path

REQUIRED = (
    "docs/HU",
    "docs/AI",
    "docs/AI/_meta/registry.yaml",
    "docs/Plans/In_progress",
    "docs/Plans/Todo",
    "docs/Plans/Done",
    "docs/Plans/inline.md",
    "docs/AI/BOOTSTRAP.md",
    "docs/AI/README.md",
)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Validate local docs structure, checkpoints, and Git isolation."
    )
    parser.add_argument(
        "--root",
        type=Path,
        default=Path.cwd(),
        help="Project root to validate (default: current directory).",
    )
    return parser.parse_args()


def tracked_docs_from_index(root: Path) -> tuple[list[str], str | None]:
    index = root / ".git" / "index"
    if not index.exists():
        return [], None
    data = index.read_bytes()
    if len(data) < 12:
        return [], "Git index is truncated"
    signature, version, count = struct.unpack(">4sLL", data[:12])
    if signature != b"DIRC":
        return [], "unknown Git index signature"
    if version not in (2, 3):
        return [], f"Git index v{version} requires the git executable"

    offset = 12
    matches: list[str] = []
    for _ in range(count):
        start = offset
        if start + 62 > len(data):
            return [], "Git index entry is truncated"
        flags = struct.unpack(">H", data[start + 60 : start + 62])[0]
        fixed = 64 if version == 3 and flags & 0x4000 else 62
        path_start = start + fixed
        path_end = data.find(b"\0", path_start)
        if path_end < 0:
            return [], "Git index path is unterminated"
        path = data[path_start:path_end].decode("utf-8", "surrogateescape")
        if path == "docs" or path.startswith("docs/"):
            matches.append(path)
        entry_size = fixed + (path_end - path_start) + 1
        offset = start + ((entry_size + 7) & ~7)
    return matches, None


def tracked_docs(root: Path) -> tuple[list[str], str | None]:
    git_metadata = root / ".git"
    if not git_metadata.exists():
        return [], None

    git = shutil.which("git")
    if git:
        result = subprocess.run(
            [git, "-C", str(root), "ls-files", "--", "docs"],
            text=True,
            encoding="utf-8",
            errors="replace",
            capture_output=True,
            check=False,
        )
        if result.returncode != 0:
            return [], result.stderr.strip() or "git ls-files failed"
        return [line for line in result.stdout.splitlines() if line], None
    if git_metadata.is_file():
        return [], "the git executable is required for a linked worktree"
    return tracked_docs_from_index(root)


def validate_current_markers(root: Path) -> list[str]:
    errors: list[str] = []
    plans = [root / "docs" / "Plans" / "inline.md"]
    in_progress = root / "docs" / "Plans" / "In_progress"
    if in_progress.exists():
        plans.extend(sorted(in_progress.glob("*.md")))

    for plan in plans:
        if not plan.exists():
            continue
        text = plan.read_text(encoding="utf-8-sig")
        count = text.count("← CURRENT")
        rel = plan.relative_to(root).as_posix()
        if count > 1:
            errors.append(f"{rel} has {count} CURRENT markers")
        if "Status: in_progress" in text and count != 1:
            errors.append(f"in-progress {rel} must have exactly one CURRENT marker")
    return errors


def main() -> int:
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(errors="backslashreplace")

    root = parse_args().root.expanduser().resolve()
    errors: list[str] = []
    warnings: list[str] = []

    if not root.is_dir():
        print(f"ERROR: project root does not exist: {root}", file=sys.stderr)
        return 2

    for rel in REQUIRED:
        if not (root / rel).exists():
            errors.append(f"missing: {rel}")

    ignore = root / ".gitignore"
    if not ignore.exists() or "/docs/" not in ignore.read_text(
        encoding="utf-8-sig"
    ).splitlines():
        errors.append(".gitignore must contain the exact line /docs/")

    tracked, problem = tracked_docs(root)
    if problem:
        errors.append(f"cannot prove docs are untracked: {problem}")
    if tracked:
        errors.append("Git already tracks docs: " + ", ".join(tracked[:10]))

    errors.extend(validate_current_markers(root))

    docs = root / "docs"
    if docs.exists():
        root_docs = [
            path.name
            for path in docs.iterdir()
            if path.is_file() and path.name != "README.md"
        ]
        if root_docs:
            warnings.append("files directly under docs/: " + ", ".join(root_docs))

    for warning in warnings:
        print(f"WARN: {warning}")
    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        return 1

    git_status = (
        "Git does not track docs"
        if (root / ".git").exists()
        else "Git tracking check skipped (no .git)"
    )
    print(f"OK: docs structure is valid; /docs/ is ignored; {git_status}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
