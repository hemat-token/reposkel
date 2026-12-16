# Changelog

All notable changes to this project are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [0.3.0]

### Added

- Project types: swift (SwiftPM), dart (pub), elixir (Mix). Total: 16 types.
- Licenses: BSD-2-Clause, 0BSD, Zlib, GPL-3.0-or-later, LGPL-2.1-only, AGPL-3.0-or-later, EUPL-1.2.
  Total: 19 licenses.
- `init --branch NAME` sets the default branch in CI workflows and CONTRIBUTING (and `git init -b`).
- `init --no-ci` skips GitHub Actions workflows.
- Defaults from environment variables: `REPOSKEL_AUTHOR`, `_OWNER`, `_LICENSE`, `_TYPE`, `_LANG`, `_BRANCH`,
  `_PACKAGE_PREFIX`, `_DIR`, `_GIT`, `_CI`, `_PLAIN`. Precedence: flag, variable, built-in default.
  `reposkel env` shows them; `reposkel env --example` prints lines for bash, PowerShell and Windows.
- Guided setup: `reposkel init` without a name asks for the missing values with arrow-key menus and text
  prompts; `-i` asks about everything, `-y` never asks. Includes a summary and confirmation.
- Terminal animation: spinner for `check`, `finish`, `todo` and `git init`, progress bar while files are
  written. Colours and animation switch off when piped, with `NO_COLOR`, `TERM=dumb` or `REPOSKEL_PLAIN=1`.
- `--ci/--no-ci` and `--git/--no-git` switches, so a flag can override a variable.
- `init --year` sets the copyright year; `check --strict` fails on warnings; `check --json` prints findings
  for tools.
- Common files in every project: `SUPPORT.md` (English and Indonesian), `.gitattributes`,
  `.github/CODEOWNERS`.

## [0.2.0]

### Added

- Project types: typescript, go, rust, java (Maven), kotlin (Gradle), csharp (.NET), php (Composer),
  ruby (gem), cpp (CMake). Total: 13 types.
- Licenses: Apache-2.0, GPL-2.0-only, GPL-3.0-only, LGPL-3.0-only, AGPL-3.0-only, MPL-2.0, BSL-1.0,
  CC0-1.0, shipped verbatim from the SPDX license list. Total: 12 licenses.
- `--lang` option: generated documents in English (`en`) or Indonesian (`id`).
- CI job that generates and builds sample projects of the supported types.

### Changed

- Node and TypeScript templates now target Node.js 22 and newer (Node 20 is end-of-life).

## [0.1.0]

### Added

- `init`, `todo`, `check`, `finish` and `list` commands.
- Project types: generic, python, node, android.
- Licenses: MIT, BSD-3-Clause, ISC, Unlicense.
- Secret, forbidden-file, placeholder and unfilled-marker checks.
