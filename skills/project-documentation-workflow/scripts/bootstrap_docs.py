#!/usr/bin/env python3
"""Create the local documentation skeleton without overwriting project data."""

from __future__ import annotations

import argparse
import shutil
import sys
from pathlib import Path

DIRECTORIES = (
    "docs/HU",
    "docs/AI/_meta",
    "docs/Plans/In_progress",
    "docs/Plans/Todo",
    "docs/Plans/Done",
)

TEMPLATES = {
    "project-bootstrap.md": "docs/AI/BOOTSTRAP.md",
    "ai-readme.md": "docs/AI/README.md",
    "hu-readme.md": "docs/HU/README.md",
    "inline.md": "docs/Plans/inline.md",
    "registry.yaml": "docs/AI/_meta/registry.yaml",
}


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Create a local docs/HU, docs/AI, and docs/Plans skeleton."
    )
    parser.add_argument(
        "--root",
        type=Path,
        default=Path.cwd(),
        help="Project root to initialize (default: current directory).",
    )
    return parser.parse_args()


def ensure_docs_ignore(root: Path) -> bool:
    path = root / ".gitignore"
    if path.exists():
        text = path.read_text(encoding="utf-8-sig")
        if "/docs/" in text.splitlines():
            return False
        separator = "" if not text or text.endswith(("\n", "\r")) else "\n"
        path.write_text(text + separator + "/docs/\n", encoding="utf-8")
        return True
    path.write_text("/docs/\n", encoding="utf-8")
    return True


def main() -> int:
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(errors="backslashreplace")

    root = parse_args().root.expanduser().resolve()
    if not root.is_dir():
        print(f"ERROR: project root does not exist: {root}", file=sys.stderr)
        return 2

    assets = Path(__file__).resolve().parent.parent / "assets"
    created: list[str] = []
    preserved: list[str] = []

    for rel in DIRECTORIES:
        destination = root / rel
        if not destination.exists():
            destination.mkdir(parents=True)
            created.append(rel + "/")

    for source_name, destination_name in TEMPLATES.items():
        source = assets / source_name
        if not source.is_file():
            print(f"ERROR: bundled template is missing: {source}", file=sys.stderr)
            return 2
        destination = root / destination_name
        if destination.exists():
            preserved.append(destination_name)
            continue
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source, destination)
        created.append(destination_name)

    if ensure_docs_ignore(root):
        created.append(".gitignore entry /docs/")
    else:
        preserved.append(".gitignore entry /docs/")

    if created:
        print("CREATED:")
        for item in created:
            print(f"  {item}")
    if preserved:
        print("PRESERVED:")
        for item in preserved:
            print(f"  {item}")
    print("OK: documentation skeleton is ready; existing files were not overwritten")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
