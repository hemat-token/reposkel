import json

import pytest

from reposkel.cli import main


def _init(target):
    return main(["init", "Proj", "-t", "python", "-a", "Ada", "-d", "Demo", "--owner", "ada",
                 "-o", str(target)])


def test_init_then_todo_json_check_and_finish_block(tmp_path, capsys):
    target = tmp_path / "proj"
    assert _init(target) == 0
    capsys.readouterr()
    assert main(["todo", str(target), "--json"]) == 0
    tasks = json.loads(capsys.readouterr().out)
    assert tasks and {"path", "line", "text"} <= set(tasks[0])
    assert main(["check", str(target)]) == 1
    assert main(["finish", str(target)]) == 1
    assert (target / ".reposkel").is_dir()


def test_finish_succeeds_once_markers_are_resolved(tmp_path):
    target = tmp_path / "proj"
    assert _init(target) == 0
    for path in target.rglob("*"):
        if path.is_file() and ".reposkel" not in path.parts:
            lines = path.read_text().splitlines()
            kept = [ln for ln in lines if "TO" "DO(AI)" not in ln]
            path.write_text("\n".join(kept) + "\n")
    assert main(["finish", str(target)]) == 0
    assert not (target / ".reposkel").exists()
    assert main(["check", str(target)]) == 0


def test_init_errors_return_2(tmp_path, capsys):
    assert main(["init", "bad/name", "-o", str(tmp_path / "x")]) == 2
    assert "error:" in capsys.readouterr().err


def test_list(capsys):
    assert main(["list"]) == 0
    out = capsys.readouterr().out
    assert "python" in out and "MIT" in out


def test_init_branch_and_no_ci(tmp_path):
    target = tmp_path / "p"
    assert main(["init", "Proj", "-t", "go", "-a", "Ada", "--owner", "ada", "--branch", "trunk",
                 "--no-ci", "-o", str(target)]) == 0
    assert not (target / ".github/workflows").exists()
    assert "from `trunk`" in (target / "CONTRIBUTING.md").read_text()


def test_init_rejects_bad_branch(tmp_path, capsys):
    assert main(["init", "Proj", "--branch", "bad branch", "-o", str(tmp_path / "x")]) == 2
    assert "branch" in capsys.readouterr().err


def test_check_json_and_strict(tmp_path, capsys):
    target = tmp_path / "p"
    assert main(["init", "Proj", "-t", "go", "-a", "Ada", "-d", "Demo", "--owner", "ada", "-o", str(target)]) == 0
    for path in target.rglob("*"):
        if path.is_file() and ".reposkel" not in path.parts:
            kept = [ln for ln in path.read_text().splitlines() if "TO" "DO(AI)" not in ln]
            path.write_text("\n".join(kept) + "\n")
    capsys.readouterr()
    assert main(["check", str(target)]) == 0  # only the scaffold-left warning
    assert main(["check", str(target), "--strict"]) == 1
    capsys.readouterr()
    assert main(["check", str(target), "--json"]) == 0
    data = json.loads(capsys.readouterr().out)
    assert data and {"severity", "code", "path", "line", "message"} <= set(data[0])


def test_init_year_option(tmp_path):
    target = tmp_path / "p"
    assert main(["init", "Proj", "-a", "Ada", "--year", "2020", "-o", str(target)]) == 0
    assert "Copyright (c) 2020 Ada" in (target / "LICENSE").read_text()
    assert main(["init", "Proj", "--year", "1800", "-o", str(tmp_path / "q")]) == 2


# ---------------------------------------------------------------- environment defaults

def _make(tmp_path, *extra, name="Proj"):
    target = tmp_path / "out"
    code = main(["init", name, "-d", "Demo", "-a", "Ada", "--owner", "ada", "-o", str(target), *extra])
    return code, target


def test_env_supplies_defaults(tmp_path, monkeypatch):
    monkeypatch.setenv("REPOSKEL_LICENSE", "Apache-2.0")
    monkeypatch.setenv("REPOSKEL_TYPE", "go")
    monkeypatch.setenv("REPOSKEL_BRANCH", "trunk")
    code, target = _make(tmp_path)
    assert code == 0
    assert "Apache License" in (target / "LICENSE").read_text()
    assert (target / "go.mod").is_file()
    assert "branches: [trunk]" in (target / ".github/workflows/ci.yml").read_text()


def test_flag_beats_env(tmp_path, monkeypatch):
    monkeypatch.setenv("REPOSKEL_LICENSE", "Apache-2.0")
    code, target = _make(tmp_path, "-l", "ISC")
    assert code == 0 and "ISC License" in (target / "LICENSE").read_text()


def test_env_author_and_owner_fill_markers(tmp_path, monkeypatch):
    monkeypatch.setenv("REPOSKEL_AUTHOR", "Grace")
    monkeypatch.setenv("REPOSKEL_OWNER", "grace")
    target = tmp_path / "o"
    assert main(["init", "Proj", "-d", "Demo", "-o", str(target)]) == 0
    assert "Grace" in (target / "LICENSE").read_text()
    assert "* @grace" in (target / ".github/CODEOWNERS").read_text()


def test_env_ci_off_and_flag_turns_it_on(tmp_path, monkeypatch):
    monkeypatch.setenv("REPOSKEL_CI", "0")
    code, target = _make(tmp_path, "-t", "go")
    assert code == 0 and not (target / ".github/workflows").exists()
    code, target = _make(tmp_path / "b", "-t", "go", "--ci")
    assert code == 0 and (target / ".github/workflows/ci.yml").is_file()


def test_env_dir_is_the_parent_folder(tmp_path, monkeypatch):
    monkeypatch.setenv("REPOSKEL_DIR", str(tmp_path / "code"))
    assert main(["init", "My Tool", "-a", "Ada", "-d", "Demo", "--owner", "ada"]) == 0
    assert (tmp_path / "code" / "my-tool" / "README.md").is_file()


def test_package_prefix_builds_the_application_id(tmp_path, monkeypatch):
    monkeypatch.setenv("REPOSKEL_PACKAGE_PREFIX", "org.acme")
    code, target = _make(tmp_path, "-t", "android", name="Cool App")
    assert code == 0
    assert (target / "app/src/main/java/org/acme/cool_app/MainActivity.kt").is_file()
    code, target = _make(tmp_path / "x", "-t", "android", "--package-id", "io.me.app")
    assert code == 0 and (target / "app/src/main/java/io/me/app/MainActivity.kt").is_file()


def test_bad_env_value_is_reported_with_its_name(tmp_path, monkeypatch, capsys):
    monkeypatch.setenv("REPOSKEL_LICENSE", "WTFPL")
    assert main(["init", "Proj", "-o", str(tmp_path / "x")]) == 2
    assert "REPOSKEL_LICENSE" in capsys.readouterr().err


def test_git_flag_and_env(tmp_path, monkeypatch):
    monkeypatch.setenv("REPOSKEL_GIT", "1")
    code, target = _make(tmp_path)
    assert code == 0 and (target / ".git").exists()
    code, target = _make(tmp_path / "n", "--no-git")
    assert code == 0 and not (target / ".git").exists()


def test_env_command_lists_variables(capsys, monkeypatch):
    monkeypatch.setenv("REPOSKEL_AUTHOR", "Ada")
    assert main(["env"]) == 0
    out = capsys.readouterr().out
    assert "REPOSKEL_AUTHOR" in out and "Ada" in out and "REPOSKEL_DIR" in out
    assert main(["env", "--example"]) == 0
    assert "export REPOSKEL_LICENSE=" in capsys.readouterr().out


def test_env_command_flags_a_bad_value(capsys, monkeypatch):
    monkeypatch.setenv("REPOSKEL_TYPE", "cobol")
    assert main(["env"]) == 1
    assert "REPOSKEL_TYPE" in capsys.readouterr().err


# ---------------------------------------------------------------- guided setup

@pytest.fixture
def terminal(monkeypatch):
    from reposkel import ui

    monkeypatch.setattr(ui, "can_prompt", lambda: True)

    def script(keys=(), lines=()):
        key_queue, line_queue = list(keys), list(lines)
        monkeypatch.setattr(ui, "read_key", lambda: key_queue.pop(0))
        monkeypatch.setattr("builtins.input", lambda _prompt="": line_queue.pop(0))
        return key_queue, line_queue

    return script


def test_init_without_name_needs_a_terminal(tmp_path, capsys):
    assert main(["init", "-o", str(tmp_path / "x")]) == 2
    assert "name is required" in capsys.readouterr().err


def test_yes_flag_never_asks(tmp_path, terminal, capsys):
    terminal()
    assert main(["init", "--yes", "-o", str(tmp_path / "x")]) == 2
    assert "name is required" in capsys.readouterr().err


def test_guided_setup_asks_only_what_is_missing(tmp_path, terminal, monkeypatch):
    monkeypatch.setenv("REPOSKEL_AUTHOR", "Ada")
    monkeypatch.setenv("REPOSKEL_OWNER", "ada")
    keys, lines = terminal(keys=["down", "enter", "enter", "enter"], lines=["Demo Tool", "A demo.", "y"])
    target = tmp_path / "out"
    assert main(["init", "-o", str(target)]) == 0
    assert not keys and not lines  # nothing left over: no unexpected questions
    text = (target / "pyproject.toml").read_text()  # second type option is python
    assert 'name = "demo-tool"' in text and "A demo." in text


def test_guided_setup_can_be_declined(tmp_path, terminal, monkeypatch, capsys):
    monkeypatch.setenv("REPOSKEL_AUTHOR", "Ada")
    monkeypatch.setenv("REPOSKEL_OWNER", "ada")
    monkeypatch.setenv("REPOSKEL_TYPE", "go")
    monkeypatch.setenv("REPOSKEL_LICENSE", "MIT")
    monkeypatch.setenv("REPOSKEL_LANG", "en")
    terminal(lines=["Demo", "", "n"])
    target = tmp_path / "out"
    assert main(["init", "-o", str(target)]) == 1
    assert not target.exists() and "Cancelled" in capsys.readouterr().out


def test_interactive_flag_asks_everything_with_defaults(tmp_path, terminal, monkeypatch):
    monkeypatch.setenv("REPOSKEL_AUTHOR", "Ada")
    monkeypatch.setenv("REPOSKEL_OWNER", "ada")
    monkeypatch.setenv("REPOSKEL_TYPE", "go")
    # type, license, language keep their defaults; author/owner keep env; description typed;
    # branch changed; CI yes; git no; confirm yes
    keys, lines = terminal(
        keys=["enter", "enter", "enter"],
        lines=["", "", "Desc.", "dev", "y", "n", "y"],
    )
    target = tmp_path / "out"
    assert main(["init", "Demo", "-i", "-o", str(target)]) == 0
    assert not keys and not lines
    assert "branches: [dev]" in (target / ".github/workflows/ci.yml").read_text()
    assert not (target / ".git").exists()


def test_cancelling_a_menu_returns_130(tmp_path, terminal, capsys):
    terminal(keys=["esc"], lines=["Demo"])
    assert main(["init", "-o", str(tmp_path / "x")]) == 130
    assert "Cancelled" in capsys.readouterr().err


def test_interactive_flag_without_terminal_errors(tmp_path, capsys):
    assert main(["init", "Demo", "-i", "-o", str(tmp_path / "x")]) == 2
    assert "terminal" in capsys.readouterr().err
