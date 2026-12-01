"""Unit tests for scripts/uniform_guide_link_titles.py.

Fixture-driven: build a tiny skills tree in a temp dir, chdir into it, and
prove the checker rewrites a drifted label to the frontmatter title and exits
clean once the tree is uniform.
"""

import os
import subprocess
import sys
import tempfile
import textwrap
import unittest

SCRIPT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "uniform_guide_link_titles.py")


def write(path, body):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(textwrap.dedent(body))


class UniformGuideLinkTitlesTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = self.tmp.name
        write(
            os.path.join(self.root, "hermes/skills/catalog/alpha-setup.md"),
            """\
            ---
            title: "Alpha Skills - Widget Suite Setup"
            ---

            # Alpha
            """,
        )
        write(
            os.path.join(self.root, "hermes/skills/catalog/beta-setup/index.md"),
            """\
            ---
            title: 'Beta Skills - Runtime Setup'
            ---

            # Beta
            """,
        )
        write(
            os.path.join(self.root, "hermes/skills/catalog/index.md"),
            """\
            # Catalog

            - [Alpha Skills - Setup Guide](/hermes/skills/catalog/alpha-setup)
            - [Beta Skills - Setup Guide](/hermes/skills/catalog/beta-setup)
            - [Unresolved Guide](/hermes/skills/catalog/missing-setup)
            """,
        )
        write(
            os.path.join(self.root, "hermes/skills/marketplace/new-test/index.md"),
            """\
            # Batch

            - [Alpha Skills - Widget Suite Setup](/hermes/skills/catalog/alpha-setup)
            """,
        )

    def tearDown(self):
        self.tmp.cleanup()

    def run_script(self, *args):
        return subprocess.run(
            [sys.executable, SCRIPT, *args],
            cwd=self.root,
            capture_output=True,
            text=True,
        )

    def test_rewrites_drifted_titles_and_leaves_unknown_targets(self):
        result = self.run_script()
        self.assertEqual(result.returncode, 0, result.stderr)
        with open(os.path.join(self.root, "hermes/skills/catalog/index.md"), encoding="utf-8") as fh:
            body = fh.read()
        self.assertIn("- [Alpha Skills - Widget Suite Setup](/hermes/skills/catalog/alpha-setup)", body)
        self.assertIn("- [Beta Skills - Runtime Setup](/hermes/skills/catalog/beta-setup)", body)
        # No frontmatter to read: the label must be left exactly as written.
        self.assertIn("- [Unresolved Guide](/hermes/skills/catalog/missing-setup)", body)
        self.assertNotIn("Setup Guide](/hermes/skills/catalog/alpha-setup)", body)

        check = self.run_script("--check")
        self.assertEqual(check.returncode, 0, check.stdout)


if __name__ == "__main__":
    unittest.main()
