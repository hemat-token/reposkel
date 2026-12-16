"""Find open AI markers: the compact work list handed to an AI model."""

from __future__ import annotations

import re
from dataclasses import asdict, dataclass
from pathlib import Path

from .fsutil import candidate_files, in_work_dir, is_ignored, load_ignore, read_text

# A comment leader, the AI marker word, then a one-line instruction.
MARKER = re.compile(
    r"(?:<!--|#|//|/\*|--)\s*TODO\(AI\):\s*(?P<text>.*?)\s*(?:-->|\*/)?\s*$"
)


@dataclass(frozen=True)
class Task:
    path: str
    line: int
    text: str

    def as_dict(self) -> dict[str, object]:
        return asdict(self)


def find_in_text(path: str, text: str) -> list[Task]:
    tasks = []
    for number, line in enumerate(text.splitlines(), start=1):
        match = MARKER.search(line)
        if match:
            tasks.append(Task(path, number, match.group("text")))
    return tasks


def collect(root: Path) -> list[Task]:
    patterns = load_ignore(root)
    tasks: list[Task] = []
    for rel in candidate_files(root):
        if in_work_dir(rel) or is_ignored(rel, patterns):
            continue
        text = read_text(root / rel)
        if text is not None:
            tasks.extend(find_in_text(rel, text))
    return tasks
