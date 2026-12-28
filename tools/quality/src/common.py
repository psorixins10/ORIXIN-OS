# SPDX-License-Identifier: Apache-2.0
"""Repository facts shared by the structure and contribution checks."""

from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
SKIP_DIRS = {".git", "build", "target", "out", "__pycache__"}


def walk(root: Path):
    """Yield every file below root, ignoring generated directories."""
    for path in sorted(root.iterdir()):
        if path.is_dir():
            if path.name not in SKIP_DIRS:
                yield from walk(path)
        else:
            yield path


def components(root: Path) -> list[str]:
    """A component is any directory, except the root, with a CHANGELOG.md."""
    return sorted(
        path.parent.relative_to(root).as_posix()
        for path in walk(root)
        if path.name == "CHANGELOG.md" and path.parent != root
    )


def component_of(relative: str, known: list[str]) -> str | None:
    """Return the deepest component that contains the file."""
    matches = [c for c in known if relative.startswith(c + "/")]
    return max(matches, key=len) if matches else None
