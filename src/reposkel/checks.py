"""Release-readiness checks: leftovers, secrets, missing essentials."""

from __future__ import annotations

import fnmatch
import re
from dataclasses import asdict, dataclass
from pathlib import Path

from .fsutil import (
    WORK_DIR,
    candidate_files,
    in_work_dir,
    is_ignored,
    load_ignore,
    read_text,
)
from .render import VARIABLE
from .tasks import find_in_text

ERROR = "error"
WARNING = "warning"

SECRET_PATTERNS = {
    "AWS access key": re.compile(r"AKIA[0-9A-Z]{16}"),
    "private key block": re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"),
    "GitHub token": re.compile(r"gh[pousr]_[A-Za-z0-9]{36,}"),
    "Google API key": re.compile(r"AIza[0-9A-Za-z_-]{35}"),
    "Slack token": re.compile(r"xox[baprs]-[0-9A-Za-z-]{10,}"),
    "API secret key": re.compile(r"sk-[A-Za-z0-9_-]{32,}"),
}
FORBIDDEN_FILES = (
    ".env", "*.jks", "*.keystore", "keystore.properties", "id_rsa", "id_ed25519", "*.p12",
)
PLACEHOLDER = re.compile(r"<(?:OWNER|AUTHOR|DESCRIPTION)>")
SAMPLE_PACKAGE = re.compile(r"com\.example\.")
LICENSE_NAMES = ("LICENSE", "LICENSE.md", "LICENSE.txt", "COPYING")
REQUIRED = ("README.md", ".gitignore")


@dataclass(frozen=True)
class Finding:
    severity: str
    code: str
    path: str
    line: int | None
    message: str

    def as_dict(self) -> dict[str, object]:
        return asdict(self)

    def format(self) -> str:
        where = self.path if self.line is None else f"{self.path}:{self.line}"
        return f"{where}: {self.severity}[{self.code}]: {self.message}"


def run_checks(root: Path) -> list[Finding]:
    findings: list[Finding] = []
    files = candidate_files(root)
    patterns = load_ignore(root)
    names = set(files)

    for required in REQUIRED:
        if required not in names:
            findings.append(Finding(ERROR, "missing-file", required, None, "required file is missing"))
    if not any(name in names for name in LICENSE_NAMES):
        findings.append(Finding(ERROR, "missing-file", "LICENSE", None, "no license file found"))
    if ("settings.gradle.kts" in names or "settings.gradle" in names) and "gradlew" not in names:
        findings.append(
            Finding(ERROR, "gradlew", "gradlew", None, "Gradle wrapper missing; run `gradle wrapper`")
        )

    for rel in files:
        base = rel.rsplit("/", 1)[-1]
        if not in_work_dir(rel) and any(fnmatch.fnmatch(base, p) for p in FORBIDDEN_FILES):
            findings.append(
                Finding(ERROR, "forbidden-file", rel, None, "must not be committed (add to .gitignore)")
            )
        if in_work_dir(rel):
            continue
        text = read_text(root / rel)
        if text is None:
            continue
        for number, line in enumerate(text.splitlines(), start=1):
            for label, pattern in SECRET_PATTERNS.items():
                if pattern.search(line):
                    findings.append(Finding(ERROR, "secret", rel, number, f"possible {label}"))
        if is_ignored(rel, patterns):
            continue
        for task in find_in_text(rel, text):
            findings.append(Finding(ERROR, "marker", rel, task.line, f"unfilled AI marker: {task.text}"))
        for number, line in enumerate(text.splitlines(), start=1):
            if VARIABLE.search(line):
                findings.append(Finding(ERROR, "placeholder", rel, number, "unresolved template variable"))
            if PLACEHOLDER.search(line):
                findings.append(Finding(ERROR, "placeholder", rel, number, "unfilled angle-bracket placeholder"))
            if SAMPLE_PACKAGE.search(line):
                findings.append(Finding(WARNING, "sample-id", rel, number, "sample package id; use your own"))

    if any(in_work_dir(name) for name in files) or (root / WORK_DIR).is_dir():
        findings.append(
            Finding(WARNING, "scaffold-left", WORK_DIR, None, "run `reposkel finish` before publishing")
        )
    return findings


def has_errors(findings: list[Finding]) -> bool:
    return any(f.severity == ERROR for f in findings)
