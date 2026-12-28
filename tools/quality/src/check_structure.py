#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Check that the repository keeps its layout, licensing and link rules."""

import re
import sys
from pathlib import Path

from common import ROOT, component_of, components, walk

SOURCE_SUFFIXES = {".c", ".h", ".asm", ".rs", ".py", ".sh", ".ps1",
                   ".cmd", ".ld", ".cmake"}
LINK = re.compile(r"\]\(([^)\s]+)\)")


def check(root: Path) -> list[str]:
    errors: list[str] = []
    known = components(root)
    files = [p for p in walk(root)]
    index = (root / "CHANGELOG.md")
    index_text = index.read_text(encoding="utf-8") if index.is_file() else ""

    if (root / "src").exists():
        errors.append("src/: there is no top-level source directory; "
                      "put code inside a component")

    for name in known:
        if not (root / name / "README.md").is_file():
            errors.append(f"{name}: component has no README.md")
        if f"{name}/CHANGELOG.md" not in index_text:
            errors.append(f"CHANGELOG.md: does not link {name}/CHANGELOG.md")

    for path in files:
        relative = path.relative_to(root).as_posix()

        if ("/src/" in f"/{relative}" or "/include/" in f"/{relative}"):
            if component_of(relative, known) is None:
                errors.append(f"{relative}: code is outside every component "
                              "(no CHANGELOG.md above it)")

        if path.suffix in SOURCE_SUFFIXES or path.name == "CMakeLists.txt":
            head = path.read_text(encoding="utf-8", errors="replace")[:1500]
            if "SPDX-License-Identifier:" not in head:
                errors.append(f"{relative}: no SPDX-License-Identifier")

        if path.suffix == ".md":
            text = path.read_text(encoding="utf-8", errors="replace")
            text = re.sub(r"```.*?```", "", text, flags=re.S)
            text = re.sub(r"`[^`\n]*`", "", text)
            for target in LINK.findall(text):
                if re.match(r"^(https?:|mailto:|#)", target):
                    continue
                if not (path.parent / target.split("#")[0]).exists():
                    errors.append(f"{relative}: broken link {target}")

        if path.parent.name == "licenses" and \
                not (path.parent / "README.md").is_file():
            errors.append(f"{path.parent.relative_to(root)}: licenses/ "
                          "needs a README.md saying what each file covers")

    owners = root / ".github" / "CODEOWNERS"
    if owners.is_file():
        for line in owners.read_text(encoding="utf-8").splitlines():
            entry = line.split("#")[0].split()
            if entry and entry[0] != "*" and \
                    not (root / entry[0].strip("/")).exists():
                errors.append(f"CODEOWNERS: {entry[0]} does not exist")

    return sorted(set(errors))


def main() -> int:
    errors = check(ROOT)
    for error in errors:
        print(f"structure: {error}")
    print(f"structure: {len(components(ROOT))} components, "
          f"{len(errors)} problem(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
