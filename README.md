# reposkel

> Generate a professional public-repository skeleton, so an AI model only fills in the marked lines.

[![CI](https://github.com/hemat-token/reposkel/actions/workflows/ci.yml/badge.svg)](https://github.com/hemat-token/reposkel/actions/workflows/ci.yml)
[![PyPI](https://img.shields.io/pypi/v/reposkel)](https://pypi.org/project/reposkel/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)

**Ecosystem:** [projdoc](https://github.com/hemat-token/projdoc) · [source-navigator](https://github.com/hemat-token/source-navigator) · [runbook-tool](https://github.com/hemat-token/runbook-tool) — *4 tools that dogfood each other in CI*

Indonesian version: [README.id.md](README.id.md).

Writing README, license, contributing guide, CI, issue templates and project layout by hand
(or asking an AI to invent them) wastes time and tokens, and the result is inconsistent.
**reposkel** creates the complete, professional structure in one command. Every spot that needs
real, project-specific content carries a one-line `TODO(AI)` marker with a precise instruction
and a length limit. The AI reads a short brief, edits only those lines, and a built-in checker
proves nothing was forgotten.

## Features

- One command creates a full public-repo layout: README, LICENSE, CHANGELOG, CONTRIBUTING,
  CODE_OF_CONDUCT, SECURITY, SUPPORT, CODEOWNERS, `.gitignore`, `.gitattributes`, `.editorconfig`,
  issue and PR templates, Dependabot, CI.
- **16 project types** covering 14 programming languages (see below).
- **19 licenses**: MIT, Apache-2.0, BSD-2-Clause, BSD-3-Clause, 0BSD, ISC, Zlib, Unlicense, CC0-1.0,
  BSL-1.0, MPL-2.0, EUPL-1.2, GPL-2.0-only, GPL-3.0-only, GPL-3.0-or-later, LGPL-2.1-only,
  LGPL-3.0-only, AGPL-3.0-only, AGPL-3.0-or-later. Long licenses are copied verbatim from the SPDX
  license list.
- **Documents in English or Indonesian** (`--lang en|id`).
- **Short commands**: set defaults once in environment variables (`REPOSKEL_AUTHOR`, `REPOSKEL_LICENSE`, ...)
  and run `reposkel init "My Tool"`. See [docs/configuration.md](docs/configuration.md).
- **Guided setup in the terminal**: run `reposkel init` with no name for menus (arrow keys), text prompts,
  a spinner, a progress bar and a summary. Plain output is used automatically when piped.
- Token-saving workflow: `reposkel todo` prints a compact work list, one line per task.
- Release gate: `reposkel check` finds unfilled markers, leftover placeholders, committed secrets
  and forbidden files (keystores, `.env`); `reposkel finish` cleans up when everything passes.
- Works with your workflow: `--branch` sets the default branch used in CI and docs, `--no-ci` skips
  GitHub Actions workflows (for GitLab, Gitea or other CI).
- Safe by design: never overwrites existing files, supports `--dry-run`, zero dependencies.

## Supported languages

| `--type` | Language | Build / test tooling in the skeleton | Verified here |
| --- | --- | --- | --- |
| `python` | Python 3.10+ | setuptools, pytest, ruff | built and tested |
| `node` | JavaScript (Node 22+) | `node --test` | built and tested |
| `typescript` | TypeScript | tsc, `node --test` | built and tested |
| `go` | Go | go modules, `go test`, gofmt | built and tested |
| `rust` | Rust | Cargo, clippy, rustfmt | tested (fmt and clippy run in CI only) |
| `ruby` | Ruby 3.1+ | gemspec, Rake, Minitest | tests run, gem built |
| `php` | PHP 8.1+ | Composer, PHPUnit | syntax checked (PHPUnit runs in CI only) |
| `cpp` | C++17 | CMake, CTest | built and tested |
| `java` | Java 17 | Maven, JUnit 5 | structure only (CI job included) |
| `kotlin` | Kotlin (JVM library) | Gradle Kotlin DSL, kotlin.test | structure only |
| `android` | Kotlin + Jetpack Compose | Gradle, version catalog | structure only |
| `csharp` | C# / .NET | dotnet, xUnit | structure only |
| `swift` | Swift 5.9+ (SwiftPM) | SwiftPM, XCTest | structure only |
| `dart` | Dart 3.3+ | pub, `package:test`, `lints` | structure only |
| `elixir` | Elixir 1.15+ | Mix, ExUnit, `mix format` | structure only |
| `generic` | any | common files only | n/a |

"Verified here" means the generated project was built or tested while developing reposkel.
"Structure only" means the toolchain or package registry was not available, so the files follow
the standard layout but were not built. For Gradle projects the wrapper (`gradlew`) cannot be
generated; run `gradle wrapper` once. Dependency versions that go stale quickly (Android, Kotlin,
.NET) are left as markers on purpose, so an AI fills in current ones.

Not included yet: Flutter apps, Kotlin Multiplatform. Contributions are welcome;
see [docs/templates.md](docs/templates.md#adding-a-project-type).

## Requirements

- Python 3.10 or newer
- Git (optional; used for `--git` and to respect `.gitignore` during checks)

## Installation

```bash
pip install reposkel
```

From source:

```bash
git clone <repository-url>
cd reposkel
python -m pip install -e ".[dev]"
```

## Usage

```bash
reposkel init "My Tool" --type python --author "Your Name" \
  --description "Does one thing well." --owner your-github-user --git
cd my-tool
reposkel todo      # compact list of what the AI must write
reposkel check     # must report no errors
reposkel finish    # removes the .reposkel work folder
```

Give your AI model two things only: `.reposkel/BRIEF.md` and the output of `reposkel todo`.
See [docs/ai-workflow.md](docs/ai-workflow.md) for the full workflow and
[docs/templates.md](docs/templates.md) for what each project type contains.

| Command | Purpose |
| --- | --- |
| `reposkel init NAME` | create a skeleton (`-t`, `-l`, `--lang`, `-a`, `-d`, `--owner`, `--package-id`, `--branch`, `--ci/--no-ci`, `--git/--no-git`, `--year`, `-o`, `--force`, `--dry-run`, `-i`, `-y`); no name in a terminal starts the guided setup |
| `reposkel todo [PATH] [--json]` | list open AI markers |
| `reposkel check [PATH] [--strict] [--json]` | verify the project is ready to publish (exit code 1 on errors; `--strict` also fails on warnings, `--json` for tools) |
| `reposkel finish [PATH]` | run checks, then remove `.reposkel/` |
| `reposkel env [--example]` | show the environment variables that set defaults, or print lines for your shell profile |
| `reposkel list` | show project types, licenses and document languages |

`--package-id` (for example `org.acme.app`) applies to Android, Kotlin and Java projects.
`--owner` is used for Go module paths and PHP package names.

## Documentation

See the [`docs/`](docs/index.md) folder.

## Contributing

Contributions are welcome. Please read [CONTRIBUTING.md](CONTRIBUTING.md) and the
[Code of Conduct](CODE_OF_CONDUCT.md) first. To report a vulnerability, see [SECURITY.md](SECURITY.md).

## Ecosystem Integrations (Dogfooding)
Project ini **dibangun saling pakai** dengan 3 tools saudara — lihat CI [`.github/workflows/ci.yml`](.github/workflows/ci.yml):

| Tool | Peran di CI reposkel |
|------|----------------------|
| **[projdoc](https://github.com/hemat-token/projdoc)** | Generate `STRUCTURE.md` untuk project ini (lihat artifact `structure-md`) |
| **[runbook-tool](https://github.com/hemat-token/runbook-tool)** | Analisis log `pytest` sendiri → hasil `ai-task.md` (lihat artifact `runbook-self`) |
| **[source-navigator](https://github.com/hemat-token/source-navigator)** | (opsional) Navigasi Kotlin jika project type `kotlin`/`android` |

> Artifact CI: `structure-md`, `runbook-self`, `self-demo` (generate skeleton via self).

## License

Released under the MIT License. See [LICENSE](LICENSE).
