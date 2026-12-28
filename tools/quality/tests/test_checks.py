#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Unit tests for the checks themselves, run against throwaway repositories."""

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

import check_contribution  # noqa: E402
import check_structure  # noqa: E402

LICENSE = "/* SPDX-License-Identifier: Apache-2.0 */\n"


class Repository(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.write("CHANGELOG.md", "[m](mod/CHANGELOG.md)\n")
        self.write("mod/CHANGELOG.md", "# mod\n")
        self.write("mod/README.md", "# mod\n")
        self.write("mod/src/a.c", LICENSE)
        self.git("init", "-q")
        self.commit("base", sign=False)
        self.git("branch", "-q", "base")

    def tearDown(self):
        self.temp.cleanup()

    def write(self, name, text):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")

    def git(self, *args):
        subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@t.t",
                        "-c", "commit.gpgsign=false", *args],
                       cwd=self.root, check=True, capture_output=True)

    def commit(self, message, sign=True):
        self.git("add", "-A")
        self.git("commit", "-qm", message, *(["-s"] if sign else []))

    def errors(self):
        return check_contribution.check(self.root, "base")

    def complete_change(self, sign=True):
        record = "".join(f"## {name}\nfilled\n"
                         for name in check_contribution.SECTIONS)
        self.write("changes/0001-x.md", record)
        self.write("mod/src/a.c", LICENSE + "int a;\n")
        self.write("mod/tests/t.c", LICENSE)
        self.write("mod/CHANGELOG.md", "# mod\n- a\n")
        self.write("CHANGELOG.md",
                   "[m](mod/CHANGELOG.md)\n- a: mod/CHANGELOG.md\n")
        self.commit("change", sign)


class ContributionTests(Repository):
    def test_complete_change_passes(self):
        self.complete_change()
        self.assertEqual(self.errors(), [])

    def test_bare_code_change_is_rejected(self):
        self.write("mod/src/a.c", LICENSE + "int a;\n")
        self.commit("change", sign=False)
        text = "\n".join(self.errors())
        for expected in ("change record", "its changelog did not",
                         "links mod/CHANGELOG.md", "without a test change",
                         "Signed-off-by"):
            self.assertIn(expected, text)

    def test_unsigned_commit_is_rejected(self):
        self.complete_change(sign=False)
        self.assertEqual(len(self.errors()), 1)

    def test_comment_only_section_counts_as_empty(self):
        self.assertIn("Not tested", check_contribution.missing_sections(
            "## Not tested\n<!-- fill me in -->\n"))


class StructureTests(Repository):
    def test_clean_tree_passes(self):
        self.assertEqual(check_structure.check(self.root), [])

    def test_violations_are_reported(self):
        self.write("loose/src/b.c", "int b;\n")
        self.write("mod/README.md", "[gone](nowhere.md)\n")
        text = "\n".join(check_structure.check(self.root))
        for expected in ("outside every component", "no SPDX", "broken link"):
            self.assertIn(expected, text)


if __name__ == "__main__":
    unittest.main()
