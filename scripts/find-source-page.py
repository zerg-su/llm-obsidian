#!/usr/bin/env python3
"""Print wiki pages whose source identity equals a canonical source URL.

Walks `wiki/` with the same filters as the vault writer (no symlinks, regular
files only, unreadable or non-UTF-8 files skipped) and uses the writer's own
`source_page_identity`, so URL ingest finds the page the writer would treat as
the owner of that URL. A source page with an invalid `source_url` stops the
lookup with exit 3, as it stops the writer's transaction.

usage: scripts/find-source-page.py '<URL>'
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from vault_write_contract import PayloadError  # noqa: E402
from vault_write_pages import PageMutationValidator, canonical_source_url  # noqa: E402


def main(argv: list[str]) -> int:
    if len(argv) != 2:
        print("usage: scripts/find-source-page.py '<URL>'", file=sys.stderr)
        return 2
    repo_root = Path.cwd()
    key = canonical_source_url(argv[1], context="argument")
    validator = PageMutationValidator(repo_root)
    for path in sorted((repo_root / "wiki").rglob("*.md")):
        if path.is_symlink() or not path.is_file():
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except (OSError, UnicodeError):
            continue
        try:
            identity = validator.source_page_identity(
                text, context=str(path.relative_to(repo_root))
            )
        except PayloadError as exc:
            # The writer rejects the whole transaction on this page, so stop too.
            print(f"find-source-page: {exc}", file=sys.stderr)
            return 3
        if identity == key:
            print(path.relative_to(repo_root))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
