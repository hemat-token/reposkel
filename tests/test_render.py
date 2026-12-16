import pytest

from reposkel.render import TemplateError, render, render_path


def test_render_replaces_variables():
    assert render("hi @@name@@", {"name": "x"}) == "hi x"


def test_render_leaves_github_expressions_alone():
    text = "python: ${{ matrix.python-version }}"
    assert render(text, {}) == text


def test_render_unknown_variable_raises():
    with pytest.raises(TemplateError):
        render("@@nope@@", {})


def test_render_path_dotfiles_and_variables():
    ctx = {"package": "demo"}
    assert render_path("dot_github/workflows/ci.yml.tpl", ctx) == ".github/workflows/ci.yml"
    assert render_path("src/@@package@@/__init__.py.tpl", ctx) == "src/demo/__init__.py"
    assert render_path("dot_gitignore.tpl", ctx) == ".gitignore"
