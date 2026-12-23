"""Regression tests for adopting the rules. Uses only disposable projects."""

from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "adopt.py"


class AdoptionTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.project = Path(temp.name) / "my project"
        self.project.mkdir()

    def invoke(self, *args, check=True):
        return subprocess.run(
            [sys.executable, str(SCRIPT), str(self.project), *args],
            text=True, capture_output=True, check=check,
        )

    def files(self):
        return {p.relative_to(self.project): p.read_bytes()
                for p in self.project.rglob("*") if p.is_file()}

    def test_preview_install_and_repeat(self):
        self.assertIn("WOULD ADD", self.invoke().stdout)
        self.assertEqual(list(self.project.iterdir()), [])
        expected = {Path("AGENTS.md"): (ROOT / "AGENTS.md").read_bytes()}
        for group in ("agents", "templates"):
            for path in (ROOT / "docs" / group).glob("*.md"):
                expected[path.relative_to(ROOT)] = path.read_bytes()
        self.invoke("--apply")
        self.assertEqual(self.files(), expected)
        self.assertEqual(self.invoke("--apply").stdout.count("KEEP "), len(expected))
        self.assertEqual(self.files(), expected)

    def test_preserve_project_instructions_and_tracker(self):
        (self.project / "docs" / "agents").mkdir(parents=True)
        for name in ("AGENTS.md", "README.md", "docs/agents/issue-tracker.md"):
            (self.project / name).write_bytes(b"Project-specific content")
        original = self.files()
        result = self.invoke("--apply")
        review = {line.split(maxsplit=1)[1] for line in result.stdout.splitlines()
                  if line.startswith("REVIEW ")}
        self.assertEqual(review, {"AGENTS.md", str(Path("docs/agents/issue-tracker.md"))})
        for name, content in original.items():
            self.assertEqual((self.project / name).read_bytes(), content)
        self.assertTrue((self.project / "docs/agents/matt-pocock.md").is_file())

    def test_conflicting_path_stops_before_writing(self):
        (self.project / "docs").write_bytes(b"existing file")
        self.assertNotEqual(self.invoke("--apply", check=False).returncode, 0)
        self.assertEqual(self.files(), {Path("docs"): b"existing file"})


if __name__ == "__main__":
    unittest.main()
