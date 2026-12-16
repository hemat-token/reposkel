"""Terminal UI: colours, spinner, progress bar and prompts. Standard library only.

Everything degrades gracefully: when output is piped, ``NO_COLOR`` is set, ``TERM=dumb`` or
``REPOSKEL_PLAIN=1`` is set, animation and colours are skipped and menus become numbered lists.
"""

from __future__ import annotations

import builtins
import os
import re
import shutil
import sys
import threading
from collections.abc import Callable, Sequence
from typing import TextIO

from .config import plain_requested


class UiError(Exception):
    """A prompt could not be shown or was cancelled."""


# ---------------------------------------------------------------- environment checks

def plain_mode() -> bool:
    return plain_requested() or os.environ.get("TERM") == "dumb"


def can_prompt() -> bool:
    return bool(sys.stdin and sys.stdin.isatty() and sys.stdout.isatty())


def _is_tty(stream: TextIO) -> bool:
    try:
        return bool(stream.isatty())
    except (AttributeError, ValueError):
        return False


def animated(stream: TextIO | None = None) -> bool:
    return _is_tty(stream or sys.stdout) and not plain_mode()


def color_enabled(stream: TextIO | None = None) -> bool:
    return animated(stream) and not os.environ.get("NO_COLOR")


_vt_ready = False


def _enable_windows_vt() -> None:
    global _vt_ready
    if _vt_ready or os.name != "nt":
        return
    _vt_ready = True
    try:
        import ctypes

        kernel = ctypes.windll.kernel32  # type: ignore[attr-defined]
        handle = kernel.GetStdHandle(-11)
        mode = ctypes.c_uint32()
        if kernel.GetConsoleMode(handle, ctypes.byref(mode)):
            kernel.SetConsoleMode(handle, mode.value | 0x0004)
    except Exception:  # noqa: BLE001 - purely cosmetic
        pass


def _unicode_ok(stream: TextIO) -> bool:
    try:
        "✔█░❯⠋".encode(getattr(stream, "encoding", None) or "ascii")
    except (UnicodeEncodeError, LookupError):
        return False
    return True


class _Symbols:
    def __init__(self, stream: TextIO) -> None:
        if _unicode_ok(stream):
            self.ok, self.fail, self.pointer = "✔", "✖", "❯"
            self.full, self.empty = "█", "░"
            self.frames = "⠋⠙⠹⠸⠼⠴⠦⠧⠇⠏"
            self.up, self.down = "↑", "↓"
        else:
            self.ok, self.fail, self.pointer = "+", "x", ">"
            self.full, self.empty = "#", "-"
            self.frames = "|/-\\"
            self.up, self.down = "up", "down"


_CODES = {"bold": "1", "dim": "2", "red": "31", "green": "32", "yellow": "33", "cyan": "36"}


def style(text: str, *names: str, stream: TextIO | None = None) -> str:
    if not names or not color_enabled(stream):
        return text
    _enable_windows_vt()
    return "\x1b[" + ";".join(_CODES[n] for n in names) + "m" + text + "\x1b[0m"


def ok(message: str) -> str:
    """Success line; the check mark only appears on a colour terminal so piped output stays stable."""
    if not color_enabled():
        return message
    return f"{style(_Symbols(sys.stdout).ok, 'green')} {message}"


def _width(default: int = 80) -> int:
    return max(20, shutil.get_terminal_size((default, 24)).columns)


def _clip(text: str, room: int) -> str:
    return text if len(text) <= room else text[: max(0, room - 1)] + "…"


# ---------------------------------------------------------------- spinner and progress

class Spinner:
    """``with Spinner("Checking files"): ...`` shows an animated line; silent when not on a terminal."""

    def __init__(self, label: str, *, stream: TextIO | None = None, enabled: bool | None = None,
                 interval: float = 0.08) -> None:
        self.label = label
        self.stream = stream or sys.stdout
        self.enabled = animated(self.stream) if enabled is None else enabled
        self.interval = interval
        self._stop = threading.Event()
        self._thread: threading.Thread | None = None
        self._symbols = _Symbols(self.stream)

    def _write(self, text: str) -> None:
        self.stream.write(text)
        self.stream.flush()

    def _run(self) -> None:
        index = 0
        while not self._stop.is_set():
            frame = self._symbols.frames[index % len(self._symbols.frames)]
            line = _clip(f"{frame} {self.label}", _width() - 1)
            self._write(f"\r\x1b[2K{line}")
            index += 1
            self._stop.wait(self.interval)

    def update(self, label: str) -> None:
        self.label = label

    def __enter__(self) -> Spinner:
        if self.enabled:
            _enable_windows_vt()
            self._write("\x1b[?25l")
            self._thread = threading.Thread(target=self._run, daemon=True)
            self._thread.start()
        return self

    def __exit__(self, exc_type, exc, tb) -> bool:
        if self.enabled:
            self._stop.set()
            if self._thread:
                self._thread.join()
            mark = self._symbols.ok if exc_type is None else self._symbols.fail
            colour = "green" if exc_type is None else "red"
            self._write(f"\r\x1b[2K{style(mark, colour, stream=self.stream)} {self.label}\n\x1b[?25h")
        return False


class ProgressBar:
    """A one-line bar: ``Creating files ████████░░░░ 12/24 path``."""

    def __init__(self, label: str, total: int, *, stream: TextIO | None = None,
                 enabled: bool | None = None, width: int = 24) -> None:
        self.label = label
        self.total = max(total, 1)
        self.stream = stream or sys.stdout
        self.enabled = animated(self.stream) if enabled is None else enabled
        self.width = width
        self._symbols = _Symbols(self.stream)
        self._started = False

    def update(self, current: int, detail: str = "") -> None:
        if not self.enabled:
            return
        if not self._started:
            _enable_windows_vt()
            self.stream.write("\x1b[?25l")
            self._started = True
        ratio = min(max(current / self.total, 0.0), 1.0)
        filled = int(round(ratio * self.width))
        bar = self._symbols.full * filled + self._symbols.empty * (self.width - filled)
        counter = f"{current}/{self.total}"
        head = f"{self.label} "
        room = _width() - 1 - len(head) - self.width - len(counter) - 2
        tail = _clip(detail, room) if room > 8 else ""
        line = f"{head}{style(bar, 'cyan', stream=self.stream)} {counter} {style(tail, 'dim', stream=self.stream)}"
        self.stream.write(f"\r\x1b[2K{line}")
        self.stream.flush()

    def finish(self) -> None:
        if self.enabled and self._started:
            self.stream.write("\r\x1b[2K\x1b[?25h")
            self.stream.flush()
            self._started = False


# ---------------------------------------------------------------- keyboard

_ARROWS = {
    b"\x1b[A": "up", b"\x1bOA": "up", b"\x1b[B": "down", b"\x1bOB": "down",
    b"\x1b[H": "home", b"\x1b[1~": "home", b"\x1b[F": "end", b"\x1b[4~": "end",
    b"\x1b[5~": "pgup", b"\x1b[6~": "pgdn",
}
_TOKEN = re.compile(rb"\x1b\[[0-9;]*[A-Za-z~]|\x1bO.|\x1b|[\xc2-\xf4][\x80-\xbf]*|.", re.DOTALL)
_pending: list[str] = []


def _decode(token: bytes) -> str:
    if token in _ARROWS:
        return _ARROWS[token]
    if token in (b"\r", b"\n"):
        return "enter"
    if token == b"\x1b":
        return "esc"
    if token == b"\x04":
        raise EOFError
    if token.startswith(b"\x1b"):
        return ""  # unknown escape sequence: ignore
    return token.decode("utf-8", "ignore")


def read_key() -> str:
    """One key press: ``up down home end pgup pgdn enter esc`` or the typed character.

    Several keys that arrive together (fast typing, key repeat, paste) are returned one by one.
    """
    if _pending:
        return _pending.pop(0)
    if os.name == "nt":
        import msvcrt  # type: ignore[import-not-found]

        char = msvcrt.getwch()
        if char in ("\x00", "\xe0"):
            return {"H": "up", "P": "down", "G": "home", "O": "end", "I": "pgup", "Q": "pgdn"}.get(
                msvcrt.getwch(), ""
            )
        if char == "\x03":
            raise KeyboardInterrupt
        return {"\r": "enter", "\n": "enter", "\x1b": "esc"}.get(char, char)
    import termios
    import tty

    fd = sys.stdin.fileno()
    saved = termios.tcgetattr(fd)
    try:
        tty.setcbreak(fd)  # keeps Ctrl+C working
        data = os.read(fd, 64)
    finally:
        termios.tcsetattr(fd, termios.TCSADRAIN, saved)
    keys = [_decode(token) for token in _TOKEN.findall(data)]
    _pending.extend(keys[1:])
    return keys[0] if keys else ""


# ---------------------------------------------------------------- prompts

Option = tuple[str, str]  # (value, label)


def _require_terminal() -> None:
    if not can_prompt():
        raise UiError("this question needs an interactive terminal")


def _ask_line(prompt: str) -> str:
    try:
        return builtins.input(prompt)
    except EOFError as exc:
        raise UiError("input closed") from exc


def ask_text(question: str, default: str = "", *, hint: str = "",
             validate: Callable[[str], str | None] | None = None) -> str:
    """Free text. Enter keeps the default (or leaves the value empty)."""
    _require_terminal()
    suffix = f" ({style('default: ' + default, 'dim')})" if default else ""
    extra = f" {style(hint, 'dim')}" if hint else ""
    while True:
        print(f"{style('?', 'cyan')} {style(question, 'bold')}{suffix}{extra}")
        value = _ask_line("  > ").strip() or default
        problem = validate(value) if validate else None
        if problem:
            print(style(f"  {problem}", "red"))
            continue
        return value


def ask_confirm(question: str, default: bool = True) -> bool:
    _require_terminal()
    hint = "Y/n" if default else "y/N"
    while True:
        answer = _ask_line(f"{style('?', 'cyan')} {style(question, 'bold')} [{hint}] ").strip().lower()
        if not answer:
            return default
        if answer in ("y", "yes"):
            return True
        if answer in ("n", "no"):
            return False
        print(style("  please answer y or n", "red"))


def _choose_numbered(question: str, options: Sequence[Option], default: str | None) -> str:
    print(f"? {question}")
    default_index = next((i for i, (v, _) in enumerate(options) if v == default), 0)
    for number, (_, label) in enumerate(options, start=1):
        print(f"  {number:>2}) {label}")
    while True:
        raw = _ask_line(f"  choose 1-{len(options)} [{default_index + 1}]: ").strip()
        if not raw:
            return options[default_index][0]
        if raw.isdigit() and 1 <= int(raw) <= len(options):
            return options[int(raw) - 1][0]
        for value, _ in options:
            if raw == value:
                return value
        print(f"  enter a number from 1 to {len(options)}")


def ask_choice(question: str, options: Sequence[Option], default: str | None = None,
               *, page: int = 10) -> str:
    """Arrow-key menu (``j``/``k`` and Home/End also work); numbered list in plain mode."""
    _require_terminal()
    if not options:
        raise UiError("no options to choose from")
    if plain_mode():
        return _choose_numbered(question, options, default)
    symbols = _Symbols(sys.stdout)
    index = next((i for i, (v, _) in enumerate(options) if v == default), 0)
    top = 0
    drawn = 0
    out = sys.stdout
    _enable_windows_vt()
    out.write("\x1b[?25l")
    try:
        while True:
            if len(options) <= page:
                top = 0
            elif index < top:
                top = index
            elif index >= top + page:
                top = index - page + 1
            lines = [f"{style('?', 'cyan')} {style(question, 'bold')}"]
            for pos in range(top, min(top + page, len(options))):
                label = options[pos][1]
                if pos == index:
                    lines.append(f"  {style(symbols.pointer, 'cyan')} {style(label, 'cyan', 'bold')}")
                else:
                    lines.append(f"    {label}")
            more = len(options) - page
            tip = f"{symbols.up}/{symbols.down} move, Enter select" + (f", {more} more" if more > 0 else "")
            lines.append(style(f"  {tip}", "dim"))
            if drawn:
                out.write(f"\x1b[{drawn}A")
            out.write("".join(f"\r\x1b[2K{line}\n" for line in lines))
            out.flush()
            drawn = len(lines)
            key = read_key()
            if key in ("enter",):
                break
            if key in ("up", "k"):
                index = (index - 1) % len(options)
            elif key in ("down", "j"):
                index = (index + 1) % len(options)
            elif key == "home":
                index = 0
            elif key == "end":
                index = len(options) - 1
            elif key == "pgup":
                index = max(index - page, 0)
            elif key == "pgdn":
                index = min(index + page, len(options) - 1)
            elif key == "esc":
                raise KeyboardInterrupt
        out.write(f"\x1b[{drawn}A\x1b[J")
        label = options[index][1]
        out.write(f"{style(symbols.ok, 'green')} {style(question, 'bold')} {style(label, 'cyan')}\n")
        out.flush()
        return options[index][0]
    finally:
        out.write("\x1b[?25h")
        out.flush()


def print_table(rows: Sequence[tuple[str, str]], *, title: str | None = None) -> None:
    if title:
        print(style(title, "bold"))
    width = max((len(k) for k, _ in rows), default=0)
    for key, value in rows:
        print(f"  {style(key.ljust(width), 'dim')}  {value}")
