"""File discovery shared by ``todo``, ``check`` and ``finish``."""

from __future__ import annotations

import fnmatch
import os
import subprocess
from pathlib import Path

IGNORE_FILE = ".reposkelignore"
WORK_DIR = ".reposkel"
MAX_BYTES = 1_000_000
SKIP_DIRS = frozenset(
    {
        ".git", ".hg", ".svn", "node_modules", "__pycache__", ".venv", "venv",
        "build", "dist", "target", "obj", "vendor", ".gradle", ".idea", ".mypy_cache", ".pytest_cache", ".ruff_cache",
    }
)


def _git_files(root: Path) -> list[str] | None:
    """Files git would commit (tracked + untracked, minus ignored), or None."""
    if not (root / ".git").exists():
        return None
    try:
        proc = subprocess.run(
            ["git", "-C", str(root), "ls-files", "-co", "--exclude-standard", "-z"],
            capture_output=True,
            check=True,
            timeout=30,
        )
    except (OSError, subprocess.SubprocessError):
        return None
    names = proc.stdout.decode("utf-8", "surrogateescape").split("\0")
    return sorted(n for n in names if n)


def _walk_files(root: Path) -> list[str]:
    found: list[str] = []
    for current, dirs, files in os.walk(root):
        dirs[:] = sorted(d for d in dirs if d not in SKIP_DIRS and not d.endswith(".egg-info"))
        for name in sorted(files):
            full = Path(current) / name
            found.append(full.relative_to(root).as_posix())
    return found


def candidate_files(root: Path) -> list[str]:
    """Relative POSIX paths of files that belong to the project."""
    names = _git_files(root)
    if names is None:
        names = _walk_files(root)
    return [n for n in names if (root / n).is_file()]


def read_text(path: Path) -> str | None:
    try:
        if path.stat().st_size > MAX_BYTES:
            return None
        return path.read_bytes().decode("utf-8")
    except (OSError, UnicodeDecodeError):
        return None


def load_ignore(root: Path) -> list[str]:
    text = read_text(root / IGNORE_FILE)
    if not text:
        return []
    lines = (line.strip() for line in text.splitlines())
    return [line for line in lines if line and not line.startswith("#")]


def is_ignored(rel: str, patterns: list[str]) -> bool:
    return any(fnmatch.fnmatch(rel, pattern) for pattern in patterns)


def in_work_dir(rel: str) -> bool:
    return rel == WORK_DIR or rel.startswith(WORK_DIR + "/")
