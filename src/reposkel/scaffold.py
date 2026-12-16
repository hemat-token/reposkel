"""Project model and skeleton generation."""

from __future__ import annotations

import html
import json
import re
import shutil
import subprocess
from collections.abc import Callable
from dataclasses import dataclass, field
from datetime import date
from pathlib import Path

from .licenses import LICENSE_NAMES, LICENSES, render_license
from .render import render, render_path

TEMPLATE_ROOT = Path(__file__).parent / "templates"
COMMON = "common"
PROJECT_TYPES = (
    "generic", "python", "node", "typescript", "go", "rust", "java", "kotlin",
    "android", "csharp", "php", "ruby", "cpp", "swift", "dart", "elixir",
)
LANGUAGES = {"en": "English", "id": "Indonesian"}

OWNER_PLACEHOLDER = "<" "OWNER" ">"
AUTHOR_PLACEHOLDER = "<" "AUTHOR" ">"
DESCRIPTION_PLACEHOLDER = "<" "DESCRIPTION" ">"

_NAME = re.compile(r"^[A-Za-z0-9][A-Za-z0-9 ._-]{0,63}$")
_PACKAGE_ID = re.compile(r"^[a-z][a-z0-9_]*(\.[a-z][a-z0-9_]*)+$")
_BRANCH = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._/-]{0,63}$")
WORKFLOWS_DIR = ".github/workflows/"

_COMMANDS = {
    "generic": (
        "# TODO" "(AI): command that installs dependencies",
        "# TODO" "(AI): command that runs the tests",
        "# TODO" "(AI): command that runs the linter or formatter",
    ),
    "python": ('python -m pip install -e ".[dev]"', "pytest", "ruff check ."),
    "node": ("npm install", "npm test", "npm run lint --if-present"),
    "typescript": ("npm install", "npm test", "npx tsc --noEmit"),
    "go": ("go mod download", "go test ./...", "go vet ./... && gofmt -l ."),
    "rust": ("cargo fetch", "cargo test", "cargo fmt --check && cargo clippy -- -D warnings"),
    "java": ("mvn -B install -DskipTests", "mvn -B test", "mvn -B verify"),
    "kotlin": ("./gradlew build -x test", "./gradlew test", "./gradlew check"),
    "android": ("./gradlew assembleDebug", "./gradlew testDebugUnitTest", "./gradlew lintDebug"),
    "csharp": ("dotnet restore", "dotnet test", "dotnet format --verify-no-changes"),
    "php": ("composer install", "vendor/bin/phpunit", "composer validate --strict"),
    "ruby": ("bundle install", "bundle exec rake test", "gem build *.gemspec"),
    "swift": ("swift package resolve", "swift test", "swift build -Xswiftc -warnings-as-errors"),
    "dart": (
        "dart pub get",
        "dart test",
        "dart analyze --fatal-infos && dart format --output=none --set-exit-if-changed .",
    ),
    "elixir": ("mix deps.get", "mix test", "mix format --check-formatted"),
    "cpp": (
        "cmake -S . -B build",
        "cmake --build build && ctest --test-dir build --output-on-failure",
        "# TODO" "(AI): formatter or static-analysis command (for example clang-format)",
    ),
}


class ScaffoldError(Exception):
    """User-facing error (bad input, unsafe target)."""


def slugify(text: str) -> str:
    return re.sub(r"[^a-zA-Z0-9]+", "-", text.strip()).strip("-").lower()


def to_camel(text: str) -> str:
    parts = [p for p in re.split(r"[^a-zA-Z0-9]+", text) if p]
    camel = "".join(p[:1].upper() + p[1:] for p in parts)
    return "_" + camel if camel[:1].isdigit() else camel


def to_package(text: str) -> str:
    package = slugify(text).replace("-", "_")
    return "_" + package if package[:1].isdigit() else package


@dataclass(frozen=True)
class Project:
    name: str
    project_type: str = "generic"
    license: str = "MIT"
    author: str = AUTHOR_PLACEHOLDER
    description: str = DESCRIPTION_PLACEHOLDER
    owner: str = OWNER_PLACEHOLDER
    package_id: str = ""
    lang: str = "en"
    branch: str = "main"
    ci: bool = True
    year: int = field(default_factory=lambda: date.today().year)

    def __post_init__(self) -> None:
        if not _NAME.match(self.name) or not slugify(self.name):
            raise ScaffoldError(
                "name must start with a letter or digit and use only letters, digits, "
                "spaces, '.', '_' or '-'"
            )
        if self.project_type not in PROJECT_TYPES:
            raise ScaffoldError(f"unknown project type: {self.project_type}")
        if self.license not in LICENSES:
            raise ScaffoldError(f"unsupported license: {self.license}")
        if self.lang not in LANGUAGES:
            raise ScaffoldError(f"unsupported language: {self.lang}")
        if not _BRANCH.match(self.branch) or ".." in self.branch or self.branch.endswith(("/", ".lock")):
            raise ScaffoldError("branch must be a valid git branch name such as 'main' or 'trunk'")
        if not 1970 <= self.year <= 2100:
            raise ScaffoldError("year must be between 1970 and 2100")
        if "\n" in self.description or "\n" in self.author:
            raise ScaffoldError("description and author must be a single line")
        if self.package_id and not _PACKAGE_ID.match(self.package_id):
            raise ScaffoldError("package id must look like 'org.example.app' (lowercase)")

    @property
    def slug(self) -> str:
        return slugify(self.name)

    @property
    def package(self) -> str:
        return to_package(self.name)

    @property
    def resolved_package_id(self) -> str:
        return self.package_id or f"{'com'}.example.{self.package}"

    def context(self) -> dict[str, str]:
        setup, test, lint = _COMMANDS[self.project_type]
        package_id = self.resolved_package_id
        go_package = self.package.replace("_", "")
        if go_package[:1].isdigit():
            go_package = "pkg" + go_package
        owner_lower = self.owner if self.owner == OWNER_PLACEHOLDER else self.owner.lower()
        return {
            "name": self.name,
            "slug": self.slug,
            "package": self.package,
            "package_id": package_id,
            "package_path": package_id.replace(".", "/"),
            "author": self.author,
            "author_q": json.dumps(self.author),
            "description": self.description,
            "author_xml": html.escape(self.author),
            "description_q": json.dumps(self.description),
            "description_xml": html.escape(self.description),
            "description_ex": json.dumps(self.description).replace("#{", "\\#{"),
            "camel": to_camel(self.name),
            "go_package": go_package,
            "owner_lower": owner_lower,
            "lang": self.lang,
            "branch": self.branch,
            "lang_name": LANGUAGES[self.lang],
            "license_name": LICENSE_NAMES[self.license],
            "owner": self.owner,
            "year": str(self.year),
            "license": self.license,
            "project_type": self.project_type,
            "setup_cmd": setup,
            "test_cmd": test,
            "lint_cmd": lint,
        }


@dataclass(frozen=True)
class Result:
    created: list[str]
    skipped: list[str]


def collect_templates(project_type: str, lang: str = "en") -> dict[str, Path]:
    """Template path -> file. Later layers override earlier ones:
    common, then the document-language overlay, then the project type."""
    chosen: dict[str, Path] = {}
    layers = [COMMON] + ([f"{COMMON}.{lang}"] if lang != "en" else []) + [project_type]
    for layer in layers:
        base = TEMPLATE_ROOT / layer
        if not base.is_dir():
            continue
        for path in sorted(base.rglob("*")):
            if path.is_file():
                chosen[path.relative_to(base).as_posix()] = path
    return chosen


def create(
    project: Project,
    target: Path,
    *,
    force: bool = False,
    dry_run: bool = False,
    on_progress: Callable[[int, int, str], None] | None = None,
) -> Result:
    if target.exists() and not target.is_dir():
        raise ScaffoldError(f"{target} exists and is not a directory")
    if target.is_dir() and any(target.iterdir()) and not force:
        raise ScaffoldError(f"{target} is not empty (use --force to add missing files only)")

    context = project.context()
    outputs: dict[str, str] = {}
    for template_path, source in collect_templates(project.project_type, project.lang).items():
        outputs[render_path(template_path, context)] = render(
            source.read_text(encoding="utf-8"), context
        )
    outputs["LICENSE"] = render_license(project.license, project.year, project.author)
    if not project.ci:
        outputs = {rel: text for rel, text in outputs.items() if not rel.startswith(WORKFLOWS_DIR)}

    created: list[str] = []
    skipped: list[str] = []
    total = len(outputs)
    for number, rel in enumerate(sorted(outputs), start=1):
        destination = target / rel
        if destination.exists():
            skipped.append(rel)
        else:
            created.append(rel)
            if not dry_run:
                destination.parent.mkdir(parents=True, exist_ok=True)
                destination.write_text(outputs[rel], encoding="utf-8", newline="\n")
        if on_progress is not None:
            on_progress(number, total, rel)
    return Result(created, skipped)


def git_user_name() -> str | None:
    try:
        proc = subprocess.run(
            ["git", "config", "user.name"], capture_output=True, text=True, timeout=10
        )
    except (OSError, subprocess.SubprocessError):
        return None
    name = proc.stdout.strip()
    return name or None


def git_init(target: Path, branch: str = "main") -> bool:
    if shutil.which("git") is None:
        return False
    try:
        subprocess.run(["git", "init", "-q", "-b", branch, str(target)], check=True, timeout=30)
    except (OSError, subprocess.SubprocessError):
        return False
    return True
