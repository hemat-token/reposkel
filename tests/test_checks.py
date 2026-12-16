from reposkel.checks import has_errors, run_checks
from reposkel.tasks import collect, find_in_text


def codes(findings):
    return {f.code for f in findings}


def test_fresh_skeleton_fails_on_markers(make_project):
    findings = run_checks(make_project("python"))
    assert "marker" in codes(findings)
    assert has_errors(findings)


def test_clean_project_passes(tmp_path):
    (tmp_path / "README.md").write_text("# ok\n")
    (tmp_path / "LICENSE").write_text("MIT\n")
    (tmp_path / ".gitignore").write_text("build/\n")
    assert not has_errors(run_checks(tmp_path))


def test_detects_secrets_without_echoing_them(tmp_path):
    (tmp_path / "README.md").write_text("# ok\n")
    (tmp_path / "LICENSE").write_text("MIT\n")
    (tmp_path / ".gitignore").write_text("x\n")
    fake = "AKIA" + "A" * 16
    (tmp_path / "config.txt").write_text(f"key={fake}\n")
    findings = run_checks(tmp_path)
    assert "secret" in codes(findings)
    assert all(fake not in f.format() for f in findings)


def test_forbidden_files_and_missing_essentials(tmp_path):
    (tmp_path / ".env").write_text("A=1\n")
    findings = run_checks(tmp_path)
    assert {"forbidden-file", "missing-file"} <= codes(findings)


def test_gradle_project_needs_wrapper(tmp_path):
    (tmp_path / "settings.gradle.kts").write_text("")
    assert "gradlew" in codes(run_checks(tmp_path))


def test_ignore_file_skips_marker_scan(tmp_path):
    marker = "# TO" + "DO(AI): fill"
    (tmp_path / "docs").mkdir()
    (tmp_path / "docs/a.md").write_text(marker + "\n")
    (tmp_path / ".reposkelignore").write_text("docs/*\n")
    assert collect(tmp_path) == []


def test_marker_forms():
    word = "TO" "DO(AI): a"
    forms = [f"<!-- {word} -->", f"# {word}", f"x = 1 // {word}", f"/* {word} */"]
    for line in forms:
        tasks = find_in_text("f", line)
        assert [t.text for t in tasks] == ["a"], line


def test_walk_skips_egg_info(tmp_path):
    (tmp_path / "x.egg-info").mkdir()
    (tmp_path / "x.egg-info/SOURCES.txt").write_text("@@a@@\n")
    for name in ("README.md", "LICENSE", ".gitignore"):
        (tmp_path / name).write_text("ok\n")
    assert not has_errors(run_checks(tmp_path))
