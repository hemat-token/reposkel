"""Command-line interface."""

from __future__ import annotations

import argparse
import json
import os
import shutil
import sys
from pathlib import Path

from . import __version__, config, ui
from .checks import ERROR, has_errors, run_checks
from .fsutil import WORK_DIR
from .licenses import LICENSE_NAMES, LICENSES
from .scaffold import (
    AUTHOR_PLACEHOLDER,
    DESCRIPTION_PLACEHOLDER,
    LANGUAGES,
    OWNER_PLACEHOLDER,
    PROJECT_TYPES,
    Project,
    ScaffoldError,
    create,
    git_init,
    git_user_name,
    to_package,
)
from .tasks import collect

ANDROID_LIKE = ("android", "kotlin", "java")
TYPE_LABELS = {
    "generic": "generic (common files only)", "python": "Python", "node": "JavaScript (Node)",
    "typescript": "TypeScript", "go": "Go", "rust": "Rust", "java": "Java (Maven)",
    "kotlin": "Kotlin (Gradle library)", "android": "Android (Kotlin + Compose)", "csharp": "C# / .NET",
    "php": "PHP (Composer)", "ruby": "Ruby (gem)", "cpp": "C++ (CMake)", "swift": "Swift (SwiftPM)",
    "dart": "Dart (pub)", "elixir": "Elixir (Mix)",
}


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="reposkel",
        description="Generate a professional public-repo skeleton; let an AI fill only the marked lines.",
    )
    parser.add_argument("--version", action="version", version=f"reposkel {__version__}")
    sub = parser.add_subparsers(dest="command", required=True)

    init = sub.add_parser(
        "init",
        help="create a new project skeleton",
        description="Create a project skeleton. Run `reposkel init` with no name in a terminal for a guided setup.",
        epilog="Defaults can come from environment variables (run `reposkel env`). "
        "Precedence: flag, then variable, then built-in default.",
    )
    init.add_argument("name", nargs="?", help="project name, e.g. 'My Tool' (omit for the guided setup)")
    init.add_argument("-t", "--type", choices=PROJECT_TYPES, dest="project_type",
                      metavar="TYPE", help="project type, see `reposkel list` [env REPOSKEL_TYPE]")
    init.add_argument("--lang", choices=sorted(LANGUAGES), metavar="LANG",
                      help="language of generated documents [env REPOSKEL_LANG]")
    init.add_argument("-l", "--license", choices=sorted(LICENSES), metavar="SPDX",
                      help="license, see `reposkel list` [env REPOSKEL_LICENSE]")
    init.add_argument("-a", "--author", help="copyright holder [env REPOSKEL_AUTHOR, else git user.name]")
    init.add_argument("-d", "--description", help="one-line summary (left for the AI when omitted)")
    init.add_argument("--owner", help="GitHub user or organisation [env REPOSKEL_OWNER]")
    init.add_argument("--package-id", help="Android application id [env REPOSKEL_PACKAGE_PREFIX builds one]")
    init.add_argument("--year", type=int, help="copyright year (default: current year)")
    init.add_argument("--branch", help="default branch used in CI and docs [env REPOSKEL_BRANCH, default main]")
    init.add_argument("--ci", action=argparse.BooleanOptionalAction, default=None,
                      help="generate GitHub Actions workflows [env REPOSKEL_CI, default on]; --no-ci skips them")
    init.add_argument("--git", action=argparse.BooleanOptionalAction, default=None,
                      help="run 'git init' on the chosen branch [env REPOSKEL_GIT]")
    init.add_argument("-o", "--output", help="target directory (default: [REPOSKEL_DIR/]<slug>)")
    init.add_argument("--force", action="store_true", help="use a non-empty directory; never overwrites files")
    init.add_argument("--dry-run", action="store_true", help="show files without writing")
    init.add_argument("-i", "--interactive", action="store_true",
                      help="ask about every option, with your defaults prefilled")
    init.add_argument("-y", "--yes", action="store_true", help="never ask questions; use flags, env and defaults")
    init.set_defaults(func=_init)

    for name, helptext, func in (
        ("todo", "list open AI markers (the compact work list)", _todo),
        ("check", "verify the project is ready to publish", _check),
        ("finish", "run checks, then remove the .reposkel work directory", _finish),
    ):
        cmd = sub.add_parser(name, help=helptext)
        cmd.add_argument("path", nargs="?", default=".")
        if name == "check":
            cmd.add_argument("--strict", action="store_true", help="treat warnings as errors (for CI)")
            cmd.add_argument("--json", action="store_true", help="machine-readable output")
        if name == "todo":
            cmd.add_argument("--json", action="store_true", help="machine-readable output")
        cmd.set_defaults(func=func)

    env_cmd = sub.add_parser("env", help="show the environment variables that set defaults")
    env_cmd.add_argument("--example", action="store_true", help="print export lines for bash, PowerShell and Windows")
    env_cmd.set_defaults(func=_env)

    listing = sub.add_parser("list", help="show project types and licenses")
    listing.set_defaults(func=_list)
    return parser


def _pick(flag, env_value, fallback):
    """Return (value, source) with precedence flag > env > fallback."""
    if flag is not None:
        return flag, "flag"
    if env_value is not None:
        return env_value, "env"
    return fallback, "default"


def _name_problem(value: str) -> str | None:
    try:
        Project(name=value)
    except ScaffoldError as exc:
        return str(exc)
    return None


def _ask_optional(question: str, current: str, placeholder: str) -> str:
    """Text question where an empty answer keeps the marker the AI will fill in later."""
    default = "" if current == placeholder else current
    hint = "" if default else "Enter to leave it for the AI"
    return ui.ask_text(question, default, hint=hint) or placeholder


def _wizard(args, values: dict, sources: dict, *, full: bool) -> None:
    """Fill `values` by asking questions. Only unanswered fields are asked unless `full`."""

    def wanted(field: str) -> bool:
        return full or sources[field] == "default"

    if not values["name"]:
        values["name"] = ui.ask_text("Project name", validate=_name_problem, hint="e.g. My Tool")
    if wanted("project_type"):
        options = [(t, TYPE_LABELS.get(t, t)) for t in PROJECT_TYPES]
        values["project_type"] = ui.ask_choice("Project type", options, values["project_type"])
    if wanted("license"):
        options = [(k, f"{k}  {LICENSE_NAMES[k]}") for k in sorted(LICENSES)]
        values["license"] = ui.ask_choice("License", options, values["license"])
    if wanted("lang"):
        languages = [(code, f"{code}  {name}") for code, name in sorted(LANGUAGES.items())]
        values["lang"] = ui.ask_choice("Document language", languages, values["lang"])
    if wanted("author") and (full or values["author"] == AUTHOR_PLACEHOLDER):
        values["author"] = _ask_optional("Copyright holder", values["author"], AUTHOR_PLACEHOLDER)
    if wanted("owner") and (full or values["owner"] == OWNER_PLACEHOLDER):
        values["owner"] = _ask_optional("GitHub user or organisation", values["owner"], OWNER_PLACEHOLDER)
    if args.description is None:
        values["description"] = _ask_optional("One-line description", values["description"], DESCRIPTION_PLACEHOLDER)
    if full:
        values["branch"] = ui.ask_text("Default branch", values["branch"])
        values["ci"] = ui.ask_confirm("Generate GitHub Actions workflows?", values["ci"])
        values["git"] = ui.ask_confirm("Run git init?", values["git"])
        if values["project_type"] in ANDROID_LIKE:
            values["package_id"] = ui.ask_text("Application id", values["package_id"], hint="e.g. org.acme.app")


def _init(args: argparse.Namespace) -> int:
    try:
        env = config.load()
    except config.ConfigError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    can_ask = ui.can_prompt() and not args.yes
    if args.interactive and not ui.can_prompt():
        print("error: --interactive needs a terminal (stdin and stdout)", file=sys.stderr)
        return 2
    guided = can_ask and (args.interactive or not args.name)
    if not args.name and not guided:
        print("error: project name is required (or run `reposkel init` in a terminal for guided setup)",
              file=sys.stderr)
        return 2

    git_author = None
    if args.author is None and env.author is None:
        git_author = git_user_name()
    values: dict = {"name": args.name}
    sources: dict = {}
    for field, flag, env_value, fallback in (
        ("project_type", args.project_type, env.project_type, "generic"),
        ("license", args.license, env.license, "MIT"),
        ("lang", args.lang, env.lang, "en"),
        ("author", args.author, env.author, git_author or AUTHOR_PLACEHOLDER),
        ("owner", args.owner, env.owner, OWNER_PLACEHOLDER),
        ("branch", args.branch, env.branch, "main"),
        ("ci", args.ci, env.ci, True),
        ("git", args.git, env.git, False),
        ("description", args.description, None, DESCRIPTION_PLACEHOLDER),
        ("package_id", args.package_id, None, ""),
    ):
        values[field], sources[field] = _pick(flag, env_value, fallback)
    if git_author:
        sources["author"] = "git"

    try:
        if guided:
            _wizard(args, values, sources, full=args.interactive)
        if not values["package_id"] and env.package_prefix and values["project_type"] in ANDROID_LIKE:
            values["package_id"] = f"{env.package_prefix}.{to_package(values['name'])}"
            sources["package_id"] = "env"
        project = Project(
            name=values["name"], project_type=values["project_type"], license=values["license"],
            author=values["author"], description=values["description"], owner=values["owner"],
            package_id=values["package_id"], lang=values["lang"], branch=values["branch"], ci=values["ci"],
            **({"year": args.year} if args.year else {}),
        )
        if args.output:
            target = Path(args.output)
        elif env.directory:
            target = env.directory / project.slug
        else:
            target = Path(project.slug)
        if guided:
            _summary(project, target, sources, values["git"])
            if not ui.ask_confirm("Create it?", True):
                print("Cancelled.")
                return 1
        bar: ui.ProgressBar | None = None

        def _progress(done: int, total: int, rel: str) -> None:
            nonlocal bar
            if bar is None:
                bar = ui.ProgressBar("Creating files", total)
            bar.update(done, rel)

        try:
            result = create(project, target, force=args.force, dry_run=args.dry_run,
                            on_progress=None if args.dry_run else _progress)
        finally:
            if bar is not None:
                bar.finish()
    except (ScaffoldError, ui.UiError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    verb = "Would create" if args.dry_run else "Created"
    if args.dry_run:
        for rel in result.created:
            print(f"  {rel}")
    print(ui.ok(f"{verb} {len(result.created)} files in {target}"))
    if result.skipped:
        print(f"Skipped {len(result.skipped)} existing files")
    if args.dry_run:
        return 0
    if values["git"] and not (target / ".git").exists():
        with ui.Spinner("Initialising git"):
            done = git_init(target, project.branch)
        if not done:
            print("warning: git init failed or git is not installed", file=sys.stderr)
    print(
        "\nNext:\n"
        f"  1. cd {target}\n"
        f"  2. give your AI model {WORK_DIR}/BRIEF.md and the output of `reposkel todo`\n"
        "  3. reposkel check   (repeat until clean)\n"
        "  4. reposkel finish"
    )
    return 0


def _summary(project: Project, target: Path, sources: dict, git: bool) -> None:
    def tag(field: str) -> str:
        source = sources.get(field)
        return f" ({source})" if source in ("env", "flag", "git") else ""

    rows = [
        ("name", project.name),
        ("type", project.project_type + tag("project_type")),
        ("license", project.license + tag("license")),
        ("language", project.lang + tag("lang")),
        ("author", project.author + tag("author")),
        ("owner", project.owner + tag("owner")),
        ("description", project.description),
        ("branch", project.branch + tag("branch")),
        ("CI", "yes" if project.ci else "no"),
        ("git init", "yes" if git else "no"),
        ("folder", str(target)),
    ]
    if project.project_type in ANDROID_LIKE:
        rows.insert(8, ("application id", project.resolved_package_id))
    print()
    ui.print_table(rows, title="Summary")
    print()


def _env(args: argparse.Namespace) -> int:
    if args.example:
        print(config.example_script())
        return 0
    rows = []
    for var in config.ENV_VARS:
        current = os.environ.get(var.name, "").strip()
        rows.append((var.name, f"{current or '(not set)'}  - {var.description}"))
    ui.print_table(rows, title="Environment variables (flag > variable > built-in default)")
    print("\nRun `reposkel env --example` for lines you can paste into your shell profile.")
    try:
        config.load()
    except config.ConfigError as exc:
        print(f"\nwarning: {exc}", file=sys.stderr)
        return 1
    return 0


def _scan(label: str, func, *, quiet: bool = False):
    """Run `func()` behind a spinner (silent when piped or when machine output is requested)."""
    with ui.Spinner(label, enabled=False if quiet else None):
        return func()


def _todo(args: argparse.Namespace) -> int:
    tasks = _scan("Collecting open tasks", lambda: collect(Path(args.path)), quiet=args.json)
    if args.json:
        print(json.dumps([t.as_dict() for t in tasks], indent=2))
        return 0
    if not tasks:
        print("No open AI tasks.")
        return 0
    for task in tasks:
        print(f"{task.path}:{task.line}  {task.text}")
    print(f"\n{len(tasks)} open task(s)")
    return 0


def _report(findings, *, strict: bool = False, as_json: bool = False) -> int:
    errors = sum(1 for f in findings if f.severity == ERROR)
    warnings = len(findings) - errors
    failed = bool(errors) or (strict and bool(warnings))
    if as_json:
        print(json.dumps([f.as_dict() for f in findings], indent=2))
        return 1 if failed else 0
    for finding in findings:
        print(finding.format())
    if strict and warnings and not errors:
        print(f"\nFAILED (--strict): {warnings} warning(s)")
        return 1
    if errors:
        print(f"\nFAILED: {errors} error(s), {warnings} warning(s)")
        return 1
    print(f"OK: no errors, {warnings} warning(s)")
    return 0


def _check(args: argparse.Namespace) -> int:
    findings = _scan("Checking the project", lambda: run_checks(Path(args.path)), quiet=args.json)
    return _report(findings, strict=args.strict, as_json=args.json)


def _finish(args: argparse.Namespace) -> int:
    root = Path(args.path)
    found = _scan("Checking the project", lambda: run_checks(root))
    findings = [f for f in found if f.code != "scaffold-left"]
    if has_errors(findings):
        _report(findings)
        print("Not finished: fix the errors above first.", file=sys.stderr)
        return 1
    work_dir = root / WORK_DIR
    if work_dir.is_dir():
        shutil.rmtree(work_dir)
    print("Done: project is clean and the .reposkel work directory was removed.")
    return _report(findings)


def _list(_args: argparse.Namespace) -> int:
    print("Project types: " + ", ".join(PROJECT_TYPES))
    print("Licenses:      " + ", ".join(sorted(LICENSES)))
    print("Doc languages: " + ", ".join(f"{k} ({v})" for k, v in sorted(LANGUAGES.items())))
    return 0


def main(argv: list[str] | None = None) -> int:
    args = _build_parser().parse_args(argv)
    try:
        return args.func(args)
    except BrokenPipeError:  # e.g. `reposkel todo | head`
        sys.stderr.close()
        return 0
    except (KeyboardInterrupt, EOFError):
        print("\nCancelled.", file=sys.stderr)
        return 130
    except ui.UiError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
