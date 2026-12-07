
import unittest
import tempfile
from pathlib import Path
from repoguard import RepoGuard


class TestRepoGuard(unittest.TestCase):

    def test_missing_documentation(self):
        with tempfile.TemporaryDirectory() as folder:
            scanner = RepoGuard(folder)
            scanner.scan_repository()
            self.assertTrue(
                any("[DOCS]" in i for i in scanner.issues)
            )

    def test_secret_detection(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "sample.py"
            path.write_text(
                'password = "fake_test_password"',
                encoding="utf-8"
            )
            scanner = RepoGuard(folder)
            scanner.scan_repository()
            self.assertTrue(
                any("[SECURITY]" in i for i in scanner.issues)
            )

    def test_syntax_error(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "broken.py"
            path.write_text("def broken(")
            scanner = RepoGuard(folder)
            scanner.scan_repository()
            self.assertTrue(
                any("[CODE]" in i for i in scanner.issues)
            )


if __name__ == "__main__":
    unittest.main()
