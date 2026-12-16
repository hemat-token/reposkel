import json

import pytest

from reposkel.scaffold import (
    LANGUAGES,
    PROJECT_TYPES,
    TEMPLATE_ROOT,
    Project,
    ScaffoldError,
    create,
    slugify,
    to_camel,
    to_package,
)
from reposkel.tasks import collect


def test_slug_and_package():
    assert slugify("My  Cool_Tool!") == "my-cool-tool"
    assert to_package("My Cool-Tool") == "my_cool_tool"
    assert to_package("3d viewer") == "_3d_viewer"


@pytest.mark.parametrize("bad", ["", "-x", "a/b", "x" * 100, "../evil"])
def test_invalid_names_rejected(bad):
    with pytest.raises(ScaffoldError):
        Project(name=bad)


def test_invalid_package_id_rejected():
    with pytest.raises(ScaffoldError):
        Project(name="x", package_id="Bad.Id")


@pytest.mark.parametrize("kind", PROJECT_TYPES)
def test_every_type_has_the_professional_core(make_project, kind):
    root = make_project(kind)
    for name in (
        "README.md", "LICENSE", "CHANGELOG.md", "CONTRIBUTING.md", "CODE_OF_CONDUCT.md",
        "SECURITY.md", "SUPPORT.md", ".gitignore", ".gitattributes", ".editorconfig", ".github/CODEOWNERS",
        ".github/PULL_REQUEST_TEMPLATE.md",
        ".github/dependabot.yml", ".github/ISSUE_TEMPLATE/bug_report.md", ".reposkel/BRIEF.md",
        "docs/index.md",
    ):
        assert (root / name).is_file(), name
    assert collect(root), "skeleton must contain AI tasks"


def test_python_layout_and_metadata(make_project):
    root = make_project("python", description='Say "hi"')
    assert (root / "src/demo_tool/__init__.py").is_file()
    assert (root / "tests/test_smoke.py").is_file()
    assert (root / ".github/workflows/ci.yml").is_file()
    text = (root / "pyproject.toml").read_text()
    assert 'name = "demo-tool"' in text
    assert 'description = "Say \\"hi\\""' in text


def test_android_layout(make_project):
    root = make_project("android", package_id="org.acme.demo")
    assert (root / "app/src/main/java/org/acme/demo/MainActivity.kt").is_file()
    assert 'namespace = "org.acme.demo"' in (root / "app/build.gradle.kts").read_text()


def test_node_package_json_is_valid(make_project):
    root = make_project("node")
    data = json.loads((root / "package.json").read_text())
    assert data["name"] == "demo-tool" and data["license"] == "MIT"


def test_refuses_non_empty_dir_and_force_never_overwrites(tmp_path):
    (tmp_path / "README.md").write_text("mine")
    project = Project(name="x")
    with pytest.raises(ScaffoldError):
        create(project, tmp_path)
    result = create(project, tmp_path, force=True)
    assert "README.md" in result.skipped
    assert (tmp_path / "README.md").read_text() == "mine"


def test_dry_run_writes_nothing(tmp_path):
    target = tmp_path / "new"
    result = create(Project(name="x"), target, dry_run=True)
    assert result.created and not target.exists()


def test_camel_case():
    assert to_camel("my cool-tool") == "MyCoolTool"
    assert to_camel("3d viewer") == "_3dViewer"


# One representative file per type proves the type-specific layer is applied.
TYPE_MARKER_FILES = {
    "generic": None,
    "python": "pyproject.toml",
    "node": "package.json",
    "typescript": "tsconfig.json",
    "go": "go.mod",
    "rust": "Cargo.toml",
    "java": "pom.xml",
    "kotlin": "build.gradle.kts",
    "android": "app/build.gradle.kts",
    "csharp": "Directory.Build.props",
    "php": "composer.json",
    "ruby": "Gemfile",
    "cpp": "CMakeLists.txt",
    "swift": "Package.swift",
    "dart": "pubspec.yaml",
    "elixir": "mix.exs",
}


def test_marker_table_covers_all_types():
    assert set(TYPE_MARKER_FILES) == set(PROJECT_TYPES)


@pytest.mark.parametrize("kind", PROJECT_TYPES)
def test_type_specific_file_and_no_leftover_placeholders(make_project, kind):
    from reposkel.checks import run_checks

    root = make_project(kind, package_id="org.acme.demo")
    expected = TYPE_MARKER_FILES[kind]
    if expected:
        assert (root / expected).is_file()
    if kind != "generic":
        assert (root / ".github/workflows/ci.yml").is_file()
    bad = [f for f in run_checks(root) if f.code in {"placeholder", "secret", "forbidden-file"}]
    assert bad == []


def test_every_type_has_a_working_gitignore(make_project):
    for kind in PROJECT_TYPES:
        text = (make_project(kind) / ".gitignore").read_text()
        assert ".env" in text, kind


def test_indonesian_overlay_mirrors_common_layer():
    common = {p.relative_to(TEMPLATE_ROOT / "common").as_posix()
              for p in (TEMPLATE_ROOT / "common").rglob("*") if p.is_file()}
    overlay = {p.relative_to(TEMPLATE_ROOT / "common.id").as_posix()
               for p in (TEMPLATE_ROOT / "common.id").rglob("*") if p.is_file()}
    assert overlay <= common, "overlay may only translate files that exist in common"


def test_language_overlay_applies(make_project):
    root = make_project("python", lang="id")
    assert "## Fitur" in (root / "README.md").read_text()
    assert "Indonesian" in (root / ".reposkel/BRIEF.md").read_text()
    assert "Fitur" not in (make_project("go") / "README.md").read_text()


def test_unsupported_language_rejected():
    with pytest.raises(ScaffoldError):
        Project(name="x", lang="xx")
    assert set(LANGUAGES) == {"en", "id"}


def test_branch_flows_into_ci_and_contributing(make_project):
    root = make_project("python", branch="trunk")
    assert "branches: [trunk]" in (root / ".github/workflows/ci.yml").read_text()
    assert "from `trunk`" in (root / "CONTRIBUTING.md").read_text()


@pytest.mark.parametrize("bad", ["", "-x", "a b", "x..y", "feat/", "x.lock", "x" * 80])
def test_invalid_branch_rejected(bad):
    with pytest.raises(ScaffoldError):
        Project(name="x", branch=bad)


@pytest.mark.parametrize("kind", [k for k in PROJECT_TYPES if k != "generic"])
def test_no_ci_skips_workflows_only(make_project, kind):
    root = make_project(kind, ci=False)
    assert not (root / ".github/workflows").exists()
    assert (root / ".github/dependabot.yml").is_file()


def test_codeowners_uses_owner(make_project):
    assert "* @ada" in (make_project("go") / ".github/CODEOWNERS").read_text()


def test_new_types_render_expected_names(make_project):
    root = make_project("elixir", name="Demo Tool")
    assert "defmodule DemoTool.MixProject" in (root / "mix.exs").read_text()
    assert (root / "lib/demo_tool.ex").is_file()
    root = make_project("swift", name="Demo Tool")
    assert (root / "Sources/DemoTool/DemoTool.swift").is_file()
    assert (root / "Tests/DemoToolTests/DemoToolTests.swift").is_file()
    root = make_project("dart", name="Demo Tool")
    assert (root / "lib/demo_tool.dart").is_file()
    assert "name: demo_tool" in (root / "pubspec.yaml").read_text()


def test_check_flags_codeowners_until_owner_is_real(tmp_path):
    from reposkel.checks import run_checks

    create(Project(name="x"), tmp_path / "p")
    hits = [f for f in run_checks(tmp_path / "p") if f.path == ".github/CODEOWNERS"]
    assert hits and hits[0].code == "placeholder"


def test_elixir_description_does_not_interpolate(make_project):
    root = make_project("elixir", description='cost is #{x} "ok"')
    assert '\\#{x}' in (root / "mix.exs").read_text()
