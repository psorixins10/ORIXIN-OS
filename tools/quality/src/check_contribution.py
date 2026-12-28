#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""
Check that a branch follows the contribution rules before it is merged.

Usage: check_contribution.py --base origin/main
"""

import argparse
import re
import subprocess
import sys
from pathlib import Path

from common import ROOT, component_of, components

CODE_SUFFIXES = {".c", ".h", ".asm", ".rs", ".py", ".sh", ".ps1", ".ld",
                 ".cmake"}
RECORD = re.compile(r"^changes/\d{4}-[a-z0-9-]+\.md$")
SECTIONS = [
    "Issue and approval",
    "What was built",
    "What the tests check",
    "Test results",
    "What works well",
    "Limitations and gaps",
    "Not tested",
    "AI assistance",
]


def git(root: Path, *args: str) -> str:
    return subprocess.run(
        ["git", "-c", "core.quotePath=false", *args], cwd=root, check=True,
        capture_output=True, text=True, encoding="utf-8").stdout


def changed_files(root: Path, base: str) -> list[tuple[str, str]]:
    """Return (status, path) pairs; a rename keeps its new path."""
    result = []
    for line in git(root, "diff", "--name-status", "-M",
                    f"{base}...HEAD").splitlines():
        parts = line.split("\t")
        result.append((parts[0], parts[-1]))
    return result


def is_code(path: str) -> bool:
    name = path.rsplit("/", 1)[-1]
    return Path(name).suffix in CODE_SUFFIXES or name == "CMakeLists.txt"


def missing_sections(text: str) -> list[str]:
    text = re.sub(r"<!--.*?-->", "", text, flags=re.S)
    parts = re.split(r"^## +(.+?) *$", text, flags=re.M)
    bodies = {parts[i]: parts[i + 1].strip() for i in range(1, len(parts), 2)}
    return [name for name in SECTIONS if not bodies.get(name)]


def check(root: Path, base: str) -> list[str]:
    errors: list[str] = []
    changes = changed_files(root, base)
    known = components(root)

    records = [p for s, p in changes if RECORD.match(p) and s != "D"]
    if not records:
        errors.append("add a change record: changes/NNNN-short-name.md "
                      "(copy changes/TEMPLATE.md)")
    for record in records:
        for name in missing_sections(
                (root / record).read_text(encoding="utf-8")):
            errors.append(f"{record}: section '{name}' is missing or empty")

    paths = [p for _, p in changes]
    touched = {component_of(p, known) for p in paths
               if not p.endswith("CHANGELOG.md")} - {None}

    added = "".join(
        line for line in git(root, "diff", f"{base}...HEAD", "--",
                             "CHANGELOG.md").splitlines(True)
        if line.startswith("+"))
    for name in sorted(touched):
        log = f"{name}/CHANGELOG.md"
        if log not in paths:
            errors.append(f"{log}: component changed but its changelog did not")
        if log not in added:
            errors.append(f"CHANGELOG.md: add an entry that links {log}")

    outside = [p for p in paths
               if component_of(p, known) is None
               and not p.startswith("changes/")]
    if outside and "CHANGELOG.md" not in paths:
        errors.append("CHANGELOG.md: repository files changed without an entry")

    tests = [p for s, p in changes if "/tests/" in f"/{p}" and s != "D"]
    for name in sorted(touched):
        code = [p for s, p in changes
                if s not in ("R100", "D") and is_code(p)
                and component_of(p, known) == name
                and "/tests/" not in f"/{p}"]
        if code and not any(t.startswith((f"{name}/tests/",
                                          "tests/integration/"))
                            for t in tests):
            errors.append(f"{name}: code changed without a test change in "
                          f"{name}/tests/ or tests/integration/")

    for commit in git(root, "rev-list", "--no-merges",
                      f"{base}..HEAD").split():
        message = git(root, "log", "-1", "--format=%B", commit)
        if not re.search(r"^Signed-off-by: .+ <.+@.+>$", message, re.M):
            errors.append(f"commit {commit[:8]}: no Signed-off-by line "
                          "(git commit -s)")

    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--base", default="origin/main")
    arguments = parser.parse_args()

    errors = check(ROOT, arguments.base)
    for error in errors:
        print(f"contribution: {error}")
    print(f"contribution: {len(errors)} problem(s) against {arguments.base}")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
