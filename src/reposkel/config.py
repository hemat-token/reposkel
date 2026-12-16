"""Defaults taken from environment variables.

Precedence everywhere: command-line flag, then environment variable, then built-in default.
An empty variable counts as unset. A bad value is reported with the variable's name.
"""

from __future__ import annotations

import os
import re
from collections.abc import Mapping
from dataclasses import dataclass
from pathlib import Path

from .licenses import LICENSES
from .scaffold import _BRANCH, LANGUAGES, PROJECT_TYPES

PACKAGE_PREFIX = re.compile(r"^[a-z][a-z0-9_]*(\.[a-z][a-z0-9_]*)*$")
_TRUE = {"1", "true", "yes", "on", "y"}
_FALSE = {"0", "false", "no", "off", "n"}


class ConfigError(Exception):
    """An environment variable holds an unusable value."""


@dataclass(frozen=True)
class EnvVar:
    name: str
    description: str
    example: str


ENV_VARS: tuple[EnvVar, ...] = (
    EnvVar("REPOSKEL_AUTHOR", "copyright holder (default: git user.name)", "Your Name"),
    EnvVar("REPOSKEL_OWNER", "GitHub user or organisation (CODEOWNERS, Go module, PHP package)", "your-github-user"),
    EnvVar("REPOSKEL_LICENSE", "license, any SPDX id from `reposkel list`", "MIT"),
    EnvVar("REPOSKEL_TYPE", "project type, see `reposkel list`", "python"),
    EnvVar("REPOSKEL_LANG", "language of generated documents (en or id)", "en"),
    EnvVar("REPOSKEL_BRANCH", "default branch used in CI and docs", "main"),
    EnvVar("REPOSKEL_PACKAGE_PREFIX", "application-id prefix for android, kotlin and java projects", "org.acme"),
    EnvVar("REPOSKEL_DIR", "parent folder where new projects are created", "~/code"),
    EnvVar("REPOSKEL_GIT", "run `git init` after creating a project (1 or 0)", "1"),
    EnvVar("REPOSKEL_CI", "generate GitHub Actions workflows (1 or 0)", "1"),
    EnvVar("REPOSKEL_PLAIN", "no colours, animation or arrow-key menus (1 or 0)", "0"),
)


@dataclass(frozen=True)
class EnvDefaults:
    author: str | None = None
    owner: str | None = None
    license: str | None = None
    project_type: str | None = None
    lang: str | None = None
    branch: str | None = None
    package_prefix: str | None = None
    directory: Path | None = None
    git: bool | None = None
    ci: bool | None = None


def parse_bool(name: str, raw: str) -> bool:
    value = raw.strip().lower()
    if value in _TRUE:
        return True
    if value in _FALSE:
        return False
    raise ConfigError(f"{name}={raw!r}: use 1 or 0 (also true/false, yes/no, on/off)")


def _choice(name: str, raw: str, allowed) -> str:
    if raw not in allowed:
        raise ConfigError(f"{name}={raw!r}: choose one of {', '.join(sorted(allowed))}")
    return raw


def load(environ: Mapping[str, str] | None = None) -> EnvDefaults:
    env = os.environ if environ is None else environ

    def get(name: str) -> str | None:
        value = env.get(name, "").strip()
        return value or None

    values: dict[str, object] = {}
    for key, name in (("author", "REPOSKEL_AUTHOR"), ("owner", "REPOSKEL_OWNER")):
        raw = get(name)
        if raw is not None and "\n" in raw:
            raise ConfigError(f"{name} must be a single line")
        values[key] = raw
    if (raw := get("REPOSKEL_LICENSE")) is not None:
        values["license"] = _choice("REPOSKEL_LICENSE", raw, LICENSES)
    if (raw := get("REPOSKEL_TYPE")) is not None:
        values["project_type"] = _choice("REPOSKEL_TYPE", raw, PROJECT_TYPES)
    if (raw := get("REPOSKEL_LANG")) is not None:
        values["lang"] = _choice("REPOSKEL_LANG", raw, LANGUAGES)
    if (raw := get("REPOSKEL_BRANCH")) is not None:
        if not _BRANCH.match(raw) or ".." in raw or raw.endswith(("/", ".lock")):
            raise ConfigError(f"REPOSKEL_BRANCH={raw!r}: not a valid git branch name")
        values["branch"] = raw
    if (raw := get("REPOSKEL_PACKAGE_PREFIX")) is not None:
        if not PACKAGE_PREFIX.match(raw):
            raise ConfigError(f"REPOSKEL_PACKAGE_PREFIX={raw!r}: use lowercase like 'org.acme'")
        values["package_prefix"] = raw
    if (raw := get("REPOSKEL_DIR")) is not None:
        directory = Path(raw).expanduser()
        if directory.exists() and not directory.is_dir():
            raise ConfigError(f"REPOSKEL_DIR={raw!r}: exists and is not a folder")
        values["directory"] = directory
    for key, name in (("git", "REPOSKEL_GIT"), ("ci", "REPOSKEL_CI")):
        if (raw := get(name)) is not None:
            values[key] = parse_bool(name, raw)
    return EnvDefaults(**values)  # type: ignore[arg-type]


def plain_requested(environ: Mapping[str, str] | None = None) -> bool:
    env = os.environ if environ is None else environ
    raw = env.get("REPOSKEL_PLAIN", "").strip().lower()
    return raw in _TRUE


def example_script() -> str:
    lines = ["# bash / zsh: add to ~/.bashrc or ~/.zshrc"]
    lines += [f'export {v.name}="{v.example}"' for v in ENV_VARS]
    lines += ["", "# PowerShell: add to $PROFILE"]
    lines += [f'$env:{v.name} = "{v.example}"' for v in ENV_VARS]
    lines += ["", "# Windows (persistent, new terminals only)"]
    lines += [f'setx {v.name} "{v.example}"' for v in ENV_VARS]
    return "\n".join(lines)
