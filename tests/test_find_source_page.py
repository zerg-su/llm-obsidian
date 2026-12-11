#!/usr/bin/env python3
"""find-source-page.py matches the writer's canonical source identity exactly."""

from __future__ import annotations

import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "find-source-page.py"


def page(path: Path, frontmatter: str, body: str = "body\n") -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(f"---\n{frontmatter}---\n\n{body}", encoding="utf-8")


def run(cwd: Path, url: str) -> list[str]:
    result = subprocess.run(
        [sys.executable, str(SCRIPT), url],
        cwd=cwd, capture_output=True, text=True, check=True,
    )
    return result.stdout.split()


with tempfile.TemporaryDirectory(prefix="find-source-page.") as raw:
    vault = Path(raw)
    page(vault / "wiki/sources/Quoted.md",
         'type: source\nsource_url: "HTTPS://Example.com:443/a?b=1#frag"\n')
    page(vault / "wiki/sources/Prefix.md",
         "type: source\nsource_url: https://example.com/a?b=12\n")
    page(vault / "wiki/concepts/Body Mention.md", "type: concept\n",
         "source_url: https://example.com/a?b=1\n")
    (vault / "wiki/sources/Link.md").symlink_to(vault / "wiki/sources/Quoted.md")
    (vault / "wiki/sources/Binary.md").write_bytes(b"---\ntype: source\n\xff\xfe---\n")

    found = run(vault, "https://example.com/a?b=1")
    assert found == ["wiki/sources/Quoted.md"], found
    print("OK   quoted canonical URL matches; prefix, body text, symlink and non-UTF-8 files do not")
    assert run(vault, "https://example.com/other") == []
    print("OK   unknown URL returns no page")

    # The writer rejects a transaction when any source page has an invalid
    # source_url; the lookup must stop the same way instead of skipping it.
    page(vault / "wiki/sources/Broken.md", "type: source\nsource_url: not-a-url\n")
    broken = subprocess.run(
        [sys.executable, str(SCRIPT), "https://example.com/a?b=1"],
        cwd=vault, capture_output=True, text=True,
    )
    assert broken.returncode == 3 and "Broken.md" in broken.stderr, broken
    print("OK   invalid source_url stops the lookup like the writer")
print("All find-source-page tests passed.")
