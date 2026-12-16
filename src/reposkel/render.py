"""Tiny, dependency-free template rendering.

Variables are written between double at-signs (see ``VARIABLE``) so they never collide with the ``${{ }}``
expressions of GitHub Actions or with Gradle / shell syntax.
"""

from __future__ import annotations

import re
from collections.abc import Mapping

VARIABLE = re.compile(r"@@(\w+)@@")


class TemplateError(Exception):
    """Raised when a template references an unknown variable."""


def render(text: str, context: Mapping[str, str]) -> str:
    def _sub(match: re.Match[str]) -> str:
        key = match.group(1)
        if key not in context:
            raise TemplateError(f"unknown template variable: {key}")
        return str(context[key])

    return VARIABLE.sub(_sub, text)


def render_path(template_path: str, context: Mapping[str, str]) -> str:
    """Map a template path to an output path.

    * a trailing ``.tpl`` is dropped
    * a ``dot_`` prefix on any segment becomes ``.`` (package-data safe dotfiles)
    * variables inside segments are rendered (for example a package-named source folder)
    """
    parts = template_path.split("/")
    if parts[-1].endswith(".tpl"):
        parts[-1] = parts[-1][: -len(".tpl")]
    rendered = []
    for part in parts:
        if part.startswith("dot_"):
            part = "." + part[len("dot_"):]
        rendered.append(render(part, context))
    return "/".join(rendered)
