
import os
import re
import ast
import argparse
from pathlib import Path


class RepoGuard:
    def __init__(self, directory):
        self.directory = Path(directory)
        self.issues = []

        self.secret_pattern = re.compile(
            r"""(?i)\b(api[_-]?key|password|secret|token)\s*[:=]\s*['"][^'"]{8,}['"]"""
        )

    def check_documentation(self):
        for filename in ["README.md", "LICENSE"]:
            if not (self.directory / filename).is_file():
                self.issues.append(
                    f"[DOCS] Missing {filename}"
                )

    def scan_file(self, path):
        try:
            if path.is_symlink():
                return

            if path.stat().st_size > 1000000:
                return

            content = path.read_text(encoding="utf-8")
            relative = path.relative_to(self.directory)

            for number, line in enumerate(
                content.splitlines(), 1
            ):
                if self.secret_pattern.search(line):
                    self.issues.append(
                        f"[SECURITY] {relative}:{number} "
                        "Possible hardcoded secret"
                    )

            if path.suffix == ".py":
                try:
                    ast.parse(content)
                except SyntaxError as error:
                    self.issues.append(
                        f"[CODE] {relative}:{error.lineno} "
                        "Python syntax error"
                    )

        except (OSError, UnicodeError):
            pass

    def scan_repository(self):
        self.check_documentation()

        ignored = {
            ".git", "__pycache__", "node_modules",
            "venv", ".venv"
        }

        extensions = {
            ".py", ".js", ".ts", ".json",
            ".yaml", ".yml", ".toml"
        }

        for root, dirs, files in os.walk(self.directory):
            dirs[:] = [
                d for d in dirs if d not in ignored
            ]

            for filename in files:
                path = Path(root) / filename

                if path.suffix in extensions or filename == ".env":
                    self.scan_file(path)

    def report(self):
        print("=" * 45)
        print("RepoGuard - Repository Health Checker")
        print("Version 0.1.0")
        print("=" * 45)

        if not self.issues:
            print("No supported issues detected.")
        else:
            for issue in self.issues:
                print(issue)

        print(f"\nTotal potential issues: {len(self.issues)}")
        return int(bool(self.issues))


def main():
    parser = argparse.ArgumentParser(
        description="RepoGuard repository scanner"
    )

    parser.add_argument(
        "directory", nargs="?", default="."
    )

    args = parser.parse_args()

    if not Path(args.directory).is_dir():
        parser.error("Invalid directory")

    scanner = RepoGuard(args.directory)
    scanner.scan_repository()
    return scanner.report()


if __name__ == "__main__":
    raise SystemExit(main())
