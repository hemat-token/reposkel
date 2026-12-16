import io

import pytest

from reposkel import ui


@pytest.fixture
def terminal(monkeypatch):
    monkeypatch.setattr(ui, "can_prompt", lambda: True)
    monkeypatch.delenv("REPOSKEL_PLAIN", raising=False)
    monkeypatch.delenv("TERM", raising=False)


def _keys(monkeypatch, *keys):
    queue = list(keys)
    monkeypatch.setattr(ui, "read_key", lambda: queue.pop(0))


def _inputs(monkeypatch, *answers):
    queue = list(answers)
    monkeypatch.setattr("builtins.input", lambda _prompt="": queue.pop(0))


OPTIONS = [("a", "Alpha"), ("b", "Beta"), ("c", "Gamma")]


def test_choice_moves_with_arrows_and_wraps(terminal, monkeypatch, capsys):
    _keys(monkeypatch, "down", "down", "enter")
    assert ui.ask_choice("Pick", OPTIONS) == "c"
    _keys(monkeypatch, "up", "enter")  # wraps from first to last
    assert ui.ask_choice("Pick", OPTIONS) == "c"
    assert "Pick" in capsys.readouterr().out


def test_choice_starts_on_default_and_supports_vim_keys(terminal, monkeypatch):
    _keys(monkeypatch, "enter")
    assert ui.ask_choice("Pick", OPTIONS, default="b") == "b"
    _keys(monkeypatch, "j", "k", "k", "enter")
    assert ui.ask_choice("Pick", OPTIONS, default="b") == "a"


def test_choice_home_end_and_paging(terminal, monkeypatch):
    many = [(str(i), f"item {i}") for i in range(30)]
    _keys(monkeypatch, "end", "enter")
    assert ui.ask_choice("Pick", many, page=5) == "29"
    _keys(monkeypatch, "pgdn", "pgdn", "pgup", "enter")
    assert ui.ask_choice("Pick", many, page=5) == "5"
    _keys(monkeypatch, "end", "home", "enter")
    assert ui.ask_choice("Pick", many, page=5) == "0"


def test_choice_escape_cancels(terminal, monkeypatch):
    _keys(monkeypatch, "esc")
    with pytest.raises(KeyboardInterrupt):
        ui.ask_choice("Pick", OPTIONS)


def test_choice_restores_cursor(terminal, monkeypatch, capsys):
    _keys(monkeypatch, "enter")
    ui.ask_choice("Pick", OPTIONS)
    out = capsys.readouterr().out
    assert out.index("\x1b[?25l") < out.index("\x1b[?25h")


def test_numbered_fallback_in_plain_mode(terminal, monkeypatch, capsys):
    monkeypatch.setenv("REPOSKEL_PLAIN", "1")
    _inputs(monkeypatch, "nonsense", "2")
    assert ui.ask_choice("Pick", OPTIONS) == "b"
    assert "1) Alpha" in capsys.readouterr().out
    _inputs(monkeypatch, "")
    assert ui.ask_choice("Pick", OPTIONS, default="c") == "c"
    _inputs(monkeypatch, "a")  # typing the value works too
    assert ui.ask_choice("Pick", OPTIONS) == "a"


def test_text_default_and_validation(terminal, monkeypatch, capsys):
    _inputs(monkeypatch, "")
    assert ui.ask_text("Name", "Ada") == "Ada"
    _inputs(monkeypatch, "bad", "good")
    result = ui.ask_text("Name", validate=lambda v: "no" if v == "bad" else None)
    assert result == "good"
    assert "no" in capsys.readouterr().out


def test_confirm(terminal, monkeypatch):
    _inputs(monkeypatch, "", "n", "huh", "YES")
    assert ui.ask_confirm("Go?") is True
    assert ui.ask_confirm("Go?") is False
    assert ui.ask_confirm("Go?", default=False) is True


def test_prompts_refuse_without_a_terminal(monkeypatch):
    monkeypatch.setattr(ui, "can_prompt", lambda: False)
    with pytest.raises(ui.UiError):
        ui.ask_text("x")
    with pytest.raises(ui.UiError):
        ui.ask_choice("x", OPTIONS)


def test_closed_input_is_a_ui_error(terminal, monkeypatch):
    def boom(_prompt=""):
        raise EOFError

    monkeypatch.setattr("builtins.input", boom)
    with pytest.raises(ui.UiError):
        ui.ask_confirm("x")


def test_key_tokenizer_splits_batched_keys():
    tokens = ui._TOKEN.findall(b"\x1b[B\x1b[Bj\r\x1b")
    assert [ui._decode(t) for t in tokens] == ["down", "down", "j", "enter", "esc"]
    assert ui._decode(b"\x1b[99~") == ""


def test_spinner_writes_final_line_and_restores_cursor():
    stream = io.StringIO()
    with ui.Spinner("Working", stream=stream, enabled=True, interval=0.01):
        pass
    out = stream.getvalue()
    assert "Working" in out and out.startswith("\x1b[?25l") and out.endswith("\x1b[?25h")


def test_spinner_reports_failure_and_propagates():
    stream = io.StringIO()
    with pytest.raises(ValueError), ui.Spinner("Working", stream=stream, enabled=True, interval=0.01):
        raise ValueError
    assert stream.getvalue().endswith("\x1b[?25h")


def test_spinner_is_silent_when_disabled():
    stream = io.StringIO()
    with ui.Spinner("Working", stream=stream, enabled=False):
        pass
    assert stream.getvalue() == ""


def test_progress_bar_renders_counter_and_cleans_up():
    stream = io.StringIO()
    bar = ui.ProgressBar("Creating", 4, stream=stream, enabled=True, width=8)
    bar.update(2, "README.md")
    bar.finish()
    out = stream.getvalue()
    assert "2/4" in out and "README.md" in out and out.endswith("\x1b[?25h")


def test_progress_bar_disabled_writes_nothing():
    stream = io.StringIO()
    bar = ui.ProgressBar("Creating", 4, stream=stream, enabled=False)
    bar.update(1)
    bar.finish()
    assert stream.getvalue() == ""


def test_plain_mode_and_colour_switches(monkeypatch):
    monkeypatch.setenv("REPOSKEL_PLAIN", "1")
    assert ui.plain_mode() and not ui.animated()
    assert ui.style("x", "red") == "x"
    monkeypatch.delenv("REPOSKEL_PLAIN")
    monkeypatch.setenv("TERM", "dumb")
    assert ui.plain_mode()
