import pytest

from reposkel.scaffold import Project, create


@pytest.fixture
def make_project(tmp_path):
    def _make(project_type="generic", **overrides):
        values = {
            "name": "Demo Tool",
            "project_type": project_type,
            "author": "Ada",
            "owner": "ada",
            "description": "A demo.",
        }
        values.update(overrides)
        target = tmp_path / f"out-{project_type}"
        create(Project(**values), target)
        return target

    return _make


@pytest.fixture(autouse=True)
def _clean_reposkel_env(monkeypatch):
    """Developer settings must never leak into the tests."""
    for key in list(__import__("os").environ):
        if key.startswith("REPOSKEL_"):
            monkeypatch.delenv(key)
    monkeypatch.delenv("NO_COLOR", raising=False)
