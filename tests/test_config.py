import pytest

from reposkel import config


def test_empty_environment_gives_no_defaults():
    assert config.load({}) == config.EnvDefaults()


def test_blank_values_count_as_unset():
    assert config.load({"REPOSKEL_LICENSE": "  ", "REPOSKEL_AUTHOR": ""}) == config.EnvDefaults()


def test_valid_values_are_parsed(tmp_path):
    env = config.load(
        {
            "REPOSKEL_AUTHOR": "Ada Lovelace",
            "REPOSKEL_OWNER": "ada",
            "REPOSKEL_LICENSE": "Apache-2.0",
            "REPOSKEL_TYPE": "rust",
            "REPOSKEL_LANG": "id",
            "REPOSKEL_BRANCH": "trunk",
            "REPOSKEL_PACKAGE_PREFIX": "org.acme",
            "REPOSKEL_DIR": str(tmp_path),
            "REPOSKEL_GIT": "yes",
            "REPOSKEL_CI": "0",
        }
    )
    assert (env.author, env.owner, env.license, env.project_type, env.lang) == (
        "Ada Lovelace", "ada", "Apache-2.0", "rust", "id",
    )
    assert env.branch == "trunk" and env.package_prefix == "org.acme"
    assert env.directory == tmp_path and env.git is True and env.ci is False


def test_directory_expands_home(monkeypatch, tmp_path):
    monkeypatch.setenv("HOME", str(tmp_path))
    monkeypatch.setenv("USERPROFILE", str(tmp_path))
    assert config.load({"REPOSKEL_DIR": "~/code"}).directory == tmp_path / "code"


@pytest.mark.parametrize(
    ("name", "value"),
    [
        ("REPOSKEL_LICENSE", "WTFPL"),
        ("REPOSKEL_TYPE", "cobol"),
        ("REPOSKEL_LANG", "xx"),
        ("REPOSKEL_BRANCH", "bad branch"),
        ("REPOSKEL_PACKAGE_PREFIX", "Org.Acme"),
        ("REPOSKEL_GIT", "maybe"),
        ("REPOSKEL_CI", "2"),
        ("REPOSKEL_AUTHOR", "a\nb"),
    ],
)
def test_bad_values_name_the_variable(name, value):
    with pytest.raises(config.ConfigError, match=name):
        config.load({name: value})


def test_bad_directory_is_a_file(tmp_path):
    file = tmp_path / "f"
    file.write_text("x")
    with pytest.raises(config.ConfigError, match="REPOSKEL_DIR"):
        config.load({"REPOSKEL_DIR": str(file)})


@pytest.mark.parametrize("raw", ["1", "TRUE", "Yes", "on", "y"])
def test_truthy_spellings(raw):
    assert config.parse_bool("X", raw) is True


def test_example_script_lists_every_variable():
    text = config.example_script()
    for var in config.ENV_VARS:
        assert f"export {var.name}=" in text and f"$env:{var.name}" in text and f"setx {var.name}" in text


@pytest.mark.parametrize("var", [v for v in config.ENV_VARS if v.name != "REPOSKEL_PLAIN"], ids=lambda v: v.name)
def test_every_documented_example_is_accepted_and_has_an_effect(var):
    assert config.load({var.name: var.example}) != config.EnvDefaults()


def test_plain_switch():
    assert config.plain_requested({"REPOSKEL_PLAIN": "1"})
    assert not config.plain_requested({"REPOSKEL_PLAIN": "0"})
    assert not config.plain_requested({})
