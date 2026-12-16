# Configuration and interactive mode

reposkel needs no config file. Your defaults live in environment variables, so a command stays short:

```bash
export REPOSKEL_AUTHOR="Your Name"
export REPOSKEL_OWNER="your-github-user"
export REPOSKEL_LICENSE="Apache-2.0"
export REPOSKEL_DIR="$HOME/code"

reposkel init "My Tool" -t python -d "Does one thing well."   # that is the whole command
```

Precedence, highest first: **command-line flag, environment variable, built-in default.**
An empty variable counts as unset. A bad value stops the command and names the variable
(`error: REPOSKEL_LICENSE='WTFPL': choose one of ...`).

## Variables

| Variable | Meaning | Example |
| --- | --- | --- |
| `REPOSKEL_AUTHOR` | copyright holder (falls back to `git config user.name`) | `Your Name` |
| `REPOSKEL_OWNER` | GitHub user or organisation (CODEOWNERS, Go module, PHP package) | `your-github-user` |
| `REPOSKEL_LICENSE` | license, any SPDX id from `reposkel list` | `MIT` |
| `REPOSKEL_TYPE` | project type, see `reposkel list` | `python` |
| `REPOSKEL_LANG` | language of generated documents (`en` or `id`) | `en` |
| `REPOSKEL_BRANCH` | default branch used in CI and docs | `main` |
| `REPOSKEL_PACKAGE_PREFIX` | builds the application id of android, kotlin and java projects as `<prefix>.<package>` | `org.acme` |
| `REPOSKEL_DIR` | parent folder for new projects (`-o` still wins); `~` is expanded | `~/code` |
| `REPOSKEL_GIT` | run `git init` after creating a project (`1`/`0`, `true`/`false`, `yes`/`no`) | `1` |
| `REPOSKEL_CI` | generate GitHub Actions workflows (`1`/`0`) | `1` |
| `REPOSKEL_PLAIN` | no colours, animation or arrow-key menus | `0` |

`NO_COLOR` (any non-empty value) also turns colours off.

Show the current values with `reposkel env`, or print lines to paste into your shell profile with
`reposkel env --example` (bash/zsh, PowerShell and `setx` for Windows). Flags have matching switches:
`--ci/--no-ci`, `--git/--no-git`, so a flag can undo what a variable turned on.

## Guided setup

In a terminal, `reposkel init` without a name asks the questions for you:

```text
? Project name
  > My Tool
? Project type
  ❯ generic (common files only)        ↑/↓ move, Enter select
    Python
    ...
? License
? Document language
? One-line description  Enter to leave it for the AI
Summary
  name         My Tool
  author       Your Name (env)
  ...
? Create it? [Y/n]
Creating files ████████████░░░░░░░░░░░░ 12/23 CHANGELOG.md
✔ Created 23 files in /home/you/code/my-tool
```

- Only values that no flag and no variable provided are asked, so with your variables set the guided
  setup shrinks to a name and a description.
- `reposkel init "My Tool" -i` (`--interactive`) asks about **everything**, with the flag and variable
  values prefilled; this also covers the branch, CI, `git init` and the application id.
- `-y` / `--yes` never asks. With a name it just runs; without a name it fails. Use it in scripts.
- Menus: arrow keys or `j`/`k`, Home/End, PageUp/PageDown, Enter to select, Esc or Ctrl+C to cancel.
- Long lists scroll in a window of ten entries.

## Animation and plain output

A spinner shows while `check`, `finish` and `todo` scan files, and a progress bar shows while files are
written. Animation, colours and arrow-key menus switch on only when output is a terminal. They switch off
automatically when output is piped or redirected, when `TERM=dumb`, or when `REPOSKEL_PLAIN=1`. In plain
mode menus become numbered lists, so the same commands work in CI logs, over slow SSH links and in
screen readers. Machine output (`todo --json`, `check --json`) never contains animation.
