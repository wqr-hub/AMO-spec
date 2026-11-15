#!/usr/bin/env python3
"""Check that local AMO planning cannot leak into public Git content."""

import re
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
INTERNAL = ROOT / "internal"
AGENTS = ROOT / ".agents"
LINK_TO_INTERNAL = re.compile(r"\]\([^)]*(?:^|/)internal/")
LOCAL_ABSOLUTE_PATH = re.compile(r"(?:/Users/|/Volumes/)[^\s`)]+")
PRICE_MARKERS = re.compile(r"(?:¥|CNY|RMB)\s*\d")
HAN_CHARACTERS = re.compile(r"[\u3400-\u9fff]")
PUBLIC_DIRS = {
    ".github", "LICENSES", "examples", "extensions", "proposals", "registries",
    "schemas", "sdk", "specification", "tests", "tools",
}
PUBLIC_FILES = {
    "README.md", "LICENSE", "TRADEMARK.md", "COMMERCIAL.md", "CONTRIBUTING.md",
    "GOVERNANCE.md", "ROADMAP.md", "CHANGELOG.md", "SECURITY.md",
    "CODE_OF_CONDUCT.md", "requirements-dev.txt",
}


def run(*args):
    return subprocess.run(args, cwd=ROOT, capture_output=True, text=True)


def main():
    errors = []
    warnings = []

    ignored = (ROOT / ".gitignore").read_text(encoding="utf-8").splitlines()
    if "/internal/" not in ignored and "internal/" not in ignored:
        errors.append(".gitignore does not exclude internal/")

    if INTERNAL.exists():
        ignored_result = run("git", "check-ignore", "-q", "internal")
        if ignored_result.returncode != 0:
            errors.append("internal/ exists but is not ignored by Git")

    if AGENTS.exists():
        ignored_result = run("git", "check-ignore", "-q", ".agents")
        if ignored_result.returncode != 0:
            errors.append(".agents/ exists but is not ignored by Git")

    if (ROOT / "migration").exists():
        errors.append("public migration/ must be stored under internal/migration/")

    for child in ROOT.iterdir():
        if child.name in {".git", ".obsidian", "internal", ".agents"} or child.name.startswith("."):
            continue
        if child.is_dir() and child.name not in PUBLIC_DIRS:
            warnings.append(f"public directory is not declared in README structure: {child.name}/")
        if child.is_file() and child.name not in PUBLIC_FILES:
            warnings.append(f"public root document is not declared in README structure: {child.name}")

    tracked = run("git", "ls-files", "-z")
    if tracked.returncode != 0:
        errors.append("unable to enumerate tracked files")
    else:
        tracked_paths = [path for path in tracked.stdout.split("\0") if path]
        for path in tracked_paths:
            if path == "internal" or path.startswith("internal/"):
                errors.append(f"tracked internal path: {path}")
            if path == ".agents" or path.startswith(".agents/"):
                errors.append(f"tracked local-only path: {path}")
            if path == "README.md":
                continue
            candidate = ROOT / path
            try:
                text = candidate.read_text(encoding="utf-8")
            except (UnicodeDecodeError, OSError):
                continue
            if HAN_CHARACTERS.search(text):
                errors.append(f"non-README tracked text contains Han characters: {path}")

    status = run("git", "status", "--porcelain=v1", "--untracked-files=all")
    if status.returncode == 0:
        for line in status.stdout.splitlines():
            code = line[:2]
            path = line[3:].strip()
            if path == "internal/" or path.startswith("internal/"):
                errors.append(f"internal path appears in git status: {path}")
            if (path == ".agents/" or path.startswith(".agents/")) and "D" not in code:
                errors.append(f"local-only path appears in git status: {path}")

    for path in ROOT.rglob("*.md"):
        if any(part in {".git", ".obsidian", "internal", ".agents"} for part in path.parts):
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            warnings.append(f"skipped non-UTF-8 Markdown: {path.relative_to(ROOT)}")
            continue
        if LINK_TO_INTERNAL.search(text):
            errors.append(f"public Markdown links to internal/: {path.relative_to(ROOT)}")
        if LOCAL_ABSOLUTE_PATH.search(text):
            errors.append(f"public Markdown contains a local absolute path: {path.relative_to(ROOT)}")

    commercial = ROOT / "COMMERCIAL.md"
    if commercial.exists() and PRICE_MARKERS.search(commercial.read_text(encoding="utf-8")):
        warnings.append("COMMERCIAL.md contains a numeric price marker; confirm it is formally approved for publication")

    for warning in warnings:
        print(f"WARNING {warning}")
    for error in errors:
        print(f"ERROR {error}")
    if errors:
        print(f"FAIL internal/public boundary check: {len(errors)} error(s)")
        return 1
    print("PASS internal/public boundary check")
    return 0


if __name__ == "__main__":
    sys.exit(main())
