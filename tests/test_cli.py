import os
import tempfile
import unittest

from oss_starter.cli import main


class GenerateTest(unittest.TestCase):
    def test_creates_all_files(self):
        with tempfile.TemporaryDirectory() as d:
            self.assertEqual(main(["demo", "-a", "Ada", "-o", d]), 0)
            for name in ["README.md", "LICENSE", "CONTRIBUTING.md", "CODE_OF_CONDUCT.md",
                         ".github/ISSUE_TEMPLATE/bug_report.md", ".github/pull_request_template.md"]:
                self.assertTrue(os.path.exists(os.path.join(d, name)), name)
            with open(os.path.join(d, "LICENSE")) as fh:
                self.assertIn("Ada", fh.read())
            with open(os.path.join(d, "README.md")) as fh:
                self.assertIn("# demo", fh.read())

    def test_does_not_overwrite_without_force(self):
        with tempfile.TemporaryDirectory() as d:
            path = os.path.join(d, "README.md")
            with open(path, "w") as fh:
                fh.write("mine")
            main(["demo", "-o", d])
            with open(path) as fh:
                self.assertEqual(fh.read(), "mine")


if __name__ == "__main__":
    unittest.main()
