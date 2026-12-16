# reposkel — Struktur File & Penjelasan Logika

> Dihasilkan otomatis oleh `projdoc.py` v1.2 pada 2026-12-16 10:34. Jangan edit manual: isi deskripsi lewat `STRUCTURE.notes.json` lalu generate ulang.

---

## 1. Ringkasan

- **Total:** 196 file (0 aset/biner)
- **Bahasa/jenis:** Python 19 file/2553 baris, Markdown 14 file/679 baris, Teks 12 file/2307 baris, YAML 5 file/223 baris, TOML 1 file/47 baris
- **Deskripsi:** 0 manual (notes) + 10 dari komentar kode, dari 19 file kode

### Pohon direktori

```
reposkel/  (11 file di root)
├── .github/  (8 file)
│   ├── ISSUE_TEMPLATE/  (3 file)
│   └── workflows/  (3 file)
├── docs/  (5 file)
├── src/reposkel/  (164 file)
│   ├── license_texts/  (12 file)
│   └── templates/  (140 file)
│       ├── android/  (13 file)
│       │   ├── app/  (6 file)
│       │   │   └── src/  (4 file)
│       │   │       ├── main/  (3 file)
│       │   │       │   └── …
│       │   │       └── test/java/@@package_path@@/  (1 file)
│       │   ├── dot_github/  (2 file)
│       │   │   └── workflows/  (1 file)
│       │   └── gradle/  (1 file)
│       ├── common/  (18 file)
│       │   ├── assets/  (1 file)
│       │   ├── docs/  (1 file)
│       │   ├── dot_github/  (6 file)
│       │   │   └── ISSUE_TEMPLATE/  (3 file)
│       │   └── dot_reposkel/  (1 file)
│       ├── common.id/  (9 file)
│       │   ├── docs/  (1 file)
│       │   └── dot_github/  (3 file)
│       │       └── ISSUE_TEMPLATE/  (2 file)
│       ├── cpp/  (7 file)
│       │   ├── dot_github/workflows/  (1 file)
│       │   ├── include/@@package@@/  (1 file)
│       │   ├── src/  (1 file)
│       │   └── tests/  (1 file)
│       ├── csharp/  (8 file)
│       │   ├── dot_github/  (2 file)
│       │   │   └── workflows/  (1 file)
│       │   ├── src/@@camel@@/  (2 file)
│       │   └── tests/@@camel@@.Tests/  (2 file)
│       ├── dart/  (7 file)
│       │   ├── dot_github/  (2 file)
│       │   │   └── workflows/  (1 file)
│       │   ├── lib/  (1 file)
│       │   └── test/  (1 file)
│       ├── elixir/  (8 file)
│       │   ├── dot_github/  (2 file)
│       │   │   └── workflows/  (1 file)
│       │   ├── lib/  (1 file)
│       │   └── test/  (2 file)
│       ├── go/  (6 file)
│       │   └── dot_github/  (2 file)
│       │       └── workflows/  (1 file)
│       ├── java/  (6 file)
│       │   ├── dot_github/  (2 file)
│       │   │   └── workflows/  (1 file)
│       │   └── src/  (2 file)
│       │       ├── main/java/@@package_path@@/  (1 file)
│       │       └── test/java/@@package_path@@/  (1 file)
│       ├── kotlin/  (9 file)
│       │   ├── dot_github/  (2 file)
│       │   │   └── workflows/  (1 file)
│       │   ├── gradle/  (1 file)
│       │   └── src/  (2 file)
│       │       ├── main/kotlin/@@package_path@@/  (1 file)
│       │       └── test/kotlin/@@package_path@@/  (1 file)
│       ├── node/  (6 file)
│       │   ├── dot_github/  (2 file)
│       │   │   └── workflows/  (1 file)
│       │   ├── src/  (1 file)
│       │   └── test/  (1 file)
│       ├── php/  (7 file)
│       │   ├── dot_github/  (2 file)
│       │   │   └── workflows/  (1 file)
│       │   ├── src/  (1 file)
│       │   └── tests/  (1 file)
│       ├── python/  (8 file)
│       │   ├── dot_github/  (2 file)
│       │   │   └── workflows/  (1 file)
│       │   ├── examples/  (1 file)
│       │   ├── src/@@package@@/  (2 file)
│       │   └── tests/  (1 file)
│       ├── ruby/  (10 file)
│       │   ├── dot_github/  (2 file)
│       │   │   └── workflows/  (1 file)
│       │   ├── lib/  (2 file)
│       │   │   └── @@package@@/  (1 file)
│       │   └── test/  (2 file)
│       ├── rust/  (5 file)
│       │   ├── dot_github/  (2 file)
│       │   │   └── workflows/  (1 file)
│       │   └── src/  (1 file)
│       ├── swift/  (6 file)
│       │   ├── Sources/@@camel@@/  (1 file)
│       │   ├── Tests/@@camel@@Tests/  (1 file)
│       │   └── dot_github/  (2 file)
│       │       └── workflows/  (1 file)
│       └── typescript/  (7 file)
│           ├── dot_github/  (2 file)
│           │   └── workflows/  (1 file)
│           ├── src/  (1 file)
│           └── test/  (1 file)
└── tests/  (8 file)
```

## 2. Build & dependensi

_Tidak ditemukan file build/dependensi yang dikenal._

## 3. Route

### 3.1 Route navigasi internal (aplikasi)

_Tidak ada route navigasi terdeteksi._

### 3.2 Route server / HTTP (yang didefinisikan project ini)

_Tidak ada route server terdeteksi._

## 4. API & endpoint yang dipakai

_Tidak ada panggilan API/URL terdeteksi._

## 5. Struktur file & deklarasi

Format deklarasi mencakup class, interface, object, enum, data model, typealias, function/method, property/field, dan konstanta. `·` = anggota container di atasnya; nilai yang terindikasi rahasia disensor sebagai `***`.

### 5.1 `.github`

#### `./`

| File | Fungsi / deklarasi |
|---|---|
| `PULL_REQUEST_TEMPLATE.md`<br><sub>11 baris</sub> | — |
| `dependabot.yml`<br><sub>11 baris</sub> | — |

#### `ISSUE_TEMPLATE/`

| File | Fungsi / deklarasi |
|---|---|
| `bug_report.md`<br><sub>17 baris</sub> | — |
| `config.yml`<br><sub>2 baris</sub> | — |
| `feature_request.md`<br><sub>12 baris</sub> | — |

#### `workflows/`

| File | Fungsi / deklarasi |
|---|---|
| `ci.yml`<br><sub>57 baris</sub> | — |
| `generated-projects.yml`<br><sub>94 baris</sub> | — |
| `release.yml`<br><sub>59 baris</sub> | — |

### 5.2 `docs`

#### `./`

| File | Fungsi / deklarasi |
|---|---|
| `ai-workflow.md`<br><sub>68 baris</sub> | AI workflow |
| `configuration.md`<br><sub>78 baris</sub> | Configuration and interactive mode |
| `index.md`<br><sub>7 baris</sub> | reposkel documentation |
| `releasing.md`<br><sub>31 baris</sub> | Releasing |
| `templates.md`<br><sub>69 baris</sub> | Templates |

### 5.3 `src/reposkel`

#### `./`

| File | Fungsi / deklarasi |
|---|---|
| `__init__.py`<br><sub>4 baris</sub> | reposkel: generate a professional public-repository skeleton for humans and AI models. |
| `__main__.py`<br><sub>4 baris</sub> | — |
| `checks.py`<br><sub>109 baris</sub> | Release-readiness checks: leftovers, secrets, missing essentials.<br>`ERROR = 'error'`<br>`WARNING = 'warning'`<br>`SECRET_PATTERNS = ***`<br>`FORBIDDEN_FILES = ('.env', '*.jks', '*.keystore', 'keystore.properties', 'id_rsa', 'id_…`<br>`LICENSE_NAMES = ('LICENSE', 'LICENSE.md', 'LICENSE.txt', 'COPYING')`<br>`REQUIRED = ('README.md', '.gitignore')`<br>`@dataclass(frozen=True) class Finding {severity: str, code: str, path: str, line: int \| None, message: str}`<br>· `severity: str`<br>· `code: str`<br>· `path: str`<br>· `line: int \| None`<br>· `message: str`<br>· `def as_dict() -> dict[str, object]`<br>· `def format() -> str`<br>`def run_checks(root: Path) -> list[Finding]`<br>`def has_errors(findings: list[Finding]) -> bool` |
| `cli.py`<br><sub>384 baris</sub> | Command-line interface.<br>CLI: --version, -t, --type, --lang, -l, --license, -a, --author, -d, --description, --owner, --package-id, --year, --branch, --ci, --git, -o, --output, --force, --dry-run, -i, --interactive, -y, --yes, --example, --strict, --json<br>`ANDROID_LIKE = ('android', 'kotlin', 'java')`<br>`TYPE_LABELS = {'generic': 'generic (common files only)', 'python': 'Python', 'node'…`<br>`def main(argv: list[str] \| None = None) -> int`<br><sub>+14 private/preview/lokal disembunyikan</sub> |
| `config.py`<br><sub>130 baris</sub> | Defaults taken from environment variables.<br>`class ConfigError(Exception)` — An environment variable holds an unusable value.<br>`@dataclass(frozen=True) class EnvVar {name: str, description: str, example: str}`<br>· `name: str`<br>· `description: str`<br>· `example: str`<br>`@dataclass(frozen=True) class EnvDefaults {author: str \| None, owner: str \| None, license: str \| None, project_type: str \| None, lang: str \| None, branch: str \| N…}`<br>· `author: str \| None = None`<br>· `owner: str \| None = None`<br>· `license: str \| None = None`<br>· `project_type: str \| None = None`<br>· `lang: str \| None = None`<br>· `branch: str \| None = None`<br>· `package_prefix: str \| None = None`<br>· `directory: Path \| None = None`<br>· `git: bool \| None = None`<br>· `ci: bool \| None = None`<br>`def parse_bool(name: str, raw: str) -> bool`<br>`def load(environ: Mapping[str, str] \| None = None) -> EnvDefaults`<br>`def plain_requested(environ: Mapping[str, str] \| None = None) -> bool`<br>`def example_script() -> str`<br><sub>+1 private/preview/lokal disembunyikan</sub> |
| `fsutil.py`<br><sub>79 baris</sub> | File discovery shared by todo, check and finish.<br>`IGNORE_FILE = '.reposkelignore'`<br>`WORK_DIR = '.reposkel'`<br>`MAX_BYTES = 1000000`<br>`def candidate_files(root: Path) -> list[str]` — Relative POSIX paths of files that belong to the project.<br>`def read_text(path: Path) -> str \| None`<br>`def load_ignore(root: Path) -> list[str]`<br>`def is_ignored(rel: str, patterns: list[str]) -> bool`<br>`def in_work_dir(rel: str) -> bool`<br><sub>+2 private/preview/lokal disembunyikan</sub> |
| `licenses.py`<br><sub>226 baris</sub> | Built-in license texts (SPDX identifiers as keys).<br>`_MIT = 'MIT License\n\nCopyright (c) {year} {author}\n\nPermission is hereby…`<br>`_BSD3 = 'BSD 3-Clause License\n\nCopyright (c) {year}, {author}\n\nRedistribu…`<br>`_ISC = 'ISC License\n\nCopyright (c) {year}, {author}\n\nPermission to use,…`<br>`_UNLICENSE = 'This is free and unencumbered software released into the public doma…`<br>`_BSD2 = 'BSD 2-Clause License\n\nCopyright (c) {year}, {author}\n\nRedistribu…`<br>`_0BSD = 'BSD Zero Clause License\n\nCopyright (c) {year} {author}\n\nPermissi…`<br>`_ZLIB = "zlib License\n\nCopyright (c) {year} {author}\n\nThis software is pr…`<br>`def render_license(spdx_id: str, year: int, author: str) -> str` |
| `py.typed`<br><sub>1 baris</sub> | — |
| `render.py`<br><sub>45 baris</sub> | Tiny, dependency-free template rendering.<br>`class TemplateError(Exception)` — Raised when a template references an unknown variable.<br>`def render(text: str, context: Mapping[str, str]) -> str`<br>`def render_path(template_path: str, context: Mapping[str, str]) -> str` — Map a template path to an output path. |
| `scaffold.py`<br><sub>250 baris</sub> | Project model and skeleton generation.<br>`COMMON = 'common'`<br>`PROJECT_TYPES = ('generic', 'python', 'node', 'typescript', 'go', 'rust', 'java', 'ko…`<br>`LANGUAGES = {'en': 'English', 'id': 'Indonesian'}`<br>`OWNER_PLACEHOLDER = 'hemat-token'`<br>`AUTHOR_PLACEHOLDER = '<AUTHOR>'`<br>`DESCRIPTION_PLACEHOLDER = '<DESCRIPTION>'`<br>`WORKFLOWS_DIR = '.github/workflows/'`<br>`_COMMANDS = {'generic': ('# TODO(AI): command that installs dependencies', '# TOD…`<br>`class ScaffoldError(Exception)` — User-facing error (bad input, unsafe target).<br>`def slugify(text: str) -> str`<br>`def to_camel(text: str) -> str`<br>`def to_package(text: str) -> str`<br>`@dataclass(frozen=True) class Project {name: str, project_type: str, license: str, author: str, description: str, owner: str, package_id: str, lang: str, bran…}`<br>· `name: str`<br>· `project_type: str = 'generic'`<br>· `license: str = 'MIT'`<br>· `author: str = AUTHOR_PLACEHOLDER`<br>· `description: str = DESCRIPTION_PLACEHOLDER`<br>· `owner: str = OWNER_PLACEHOLDER`<br>· `package_id: str = ''`<br>· `lang: str = 'en'`<br>· `branch: str = 'main'`<br>· `ci: bool = True`<br>· `year: int = field(default_factory=lambda: date.today().y…`<br>· `def __post_init__() -> None`<br>· `def slug() -> str`<br>· `def package() -> str`<br>· `def resolved_package_id() -> str`<br>· `def context() -> dict[str, str]`<br>`@dataclass(frozen=True) class Result {created: list[str], skipped: list[str]}`<br>· `created: list[str]`<br>· `skipped: list[str]`<br>`def collect_templates(project_type: str, lang: str = 'en') -> dict[str, Path]` — Template path -> file. Later layers override earlier ones: common, then the document-lang…<br>`def create(project: Project, target: Path, *, force: bool = False, dry_run: bool = False, on_progress: Callable[[int, int, str], None] \| None = None) -> Result`<br>`def git_user_name() -> str \| None`<br>`def git_init(target: Path, branch: str = 'main') -> bool` |
| `tasks.py`<br><sub>46 baris</sub> | Find open AI markers: the compact work list handed to an AI model.<br>`@dataclass(frozen=True) class Task {path: str, line: int, text: str}`<br>· `path: str`<br>· `line: int`<br>· `text: str`<br>· `def as_dict() -> dict[str, object]`<br>`def find_in_text(path: str, text: str) -> list[Task]`<br>`def collect(root: Path) -> list[Task]` |
| `ui.py`<br><sub>398 baris</sub> | Terminal UI: colours, spinner, progress bar and prompts.<br>`class UiError(Exception)` — A prompt could not be shown or was cancelled.<br>`def plain_mode() -> bool`<br>`def can_prompt() -> bool`<br>`def animated(stream: TextIO \| None = None) -> bool`<br>`def color_enabled(stream: TextIO \| None = None) -> bool`<br>· `def __init__(stream: TextIO) -> None`<br>`_CODES = {'bold': '1', 'dim': '2', 'red': '31', 'green': '32', 'yellow': '33',…`<br>`def style(text: str, *names, stream: TextIO \| None = None) -> str`<br>`def ok(message: str) -> str` — Success line; the check mark only appears on a colour terminal so piped output stays stab…<br>`class Spinner` — with Spinner("Checking files"): ...<br>· `def __init__(label: str, *, stream: TextIO \| None = None, enabled: bool \| None = None, interval: float = 0.08) -> None`<br>· `def update(label: str) -> None`<br>· `def __enter__() -> Spinner`<br>· `def __exit__(exc_type, exc, tb) -> bool`<br>`class ProgressBar` — A one-line bar: Creating files ████████░░░░ 12/24 path.<br>· `def __init__(label: str, total: int, *, stream: TextIO \| None = None, enabled: bool \| None = None, width: int = 24) -> None`<br>· `def update(current: int, detail: str = '') -> None`<br>· `def finish() -> None`<br>`_ARROWS = {b'\x1b[A': 'up', b'\x1bOA': 'up', b'\x1b[B': 'down', b'\x1bOB': 'dow…`<br>`def read_key() -> str` — One key press: up down home end pgup pgdn enter esc or the typed character.<br>`def ask_text(question: str, default: str = '', *, hint: str = '', validate: Callable[[str], str \| None] \| None = None) -> str` — Free text. Enter keeps the default (or leaves the value empty).<br>`def ask_confirm(question: str, default: bool = True) -> bool`<br>`def ask_choice(question: str, options: Sequence[Option], default: str \| None = None, *, page: int = 10) -> str` — Arrow-key menu (j/k and Home/End also work); numbered list in plain mode.<br>`def print_table(rows: Sequence[tuple[str, str]], *, title: str \| None = None) -> None`<br><sub>+12 private/preview/lokal disembunyikan</sub> |

#### `license_texts/`

| File | Fungsi / deklarasi |
|---|---|
| `AGPL-3.0-only.txt`<br><sub>236 baris</sub> | — |
| `AGPL-3.0-or-later.txt`<br><sub>236 baris</sub> | — |
| `Apache-2.0.txt`<br><sub>74 baris</sub> | — |
| `BSL-1.0.txt`<br><sub>8 baris</sub> | — |
| `CC0-1.0.txt`<br><sub>122 baris</sub> | — |
| `EUPL-1.2.txt`<br><sub>191 baris</sub> | — |
| `GPL-2.0-only.txt`<br><sub>118 baris</sub> | — |
| `GPL-3.0-only.txt`<br><sub>233 baris</sub> | — |
| `GPL-3.0-or-later.txt`<br><sub>233 baris</sub> | — |
| `LGPL-2.1-only.txt`<br><sub>177 baris</sub> | — |
| `LGPL-3.0-only.txt`<br><sub>305 baris</sub> | — |
| `MPL-2.0.txt`<br><sub>374 baris</sub> | — |

#### `templates/android/`

| File | Fungsi / deklarasi |
|---|---|
| `build.gradle.kts.tpl`<br><sub>6 baris</sub> | — |
| `dot_gitignore.tpl`<br><sub>31 baris</sub> | — |
| `gradle.properties.tpl`<br><sub>6 baris</sub> | — |
| `settings.gradle.kts.tpl`<br><sub>19 baris</sub> | — |

#### `templates/android/app/`

| File | Fungsi / deklarasi |
|---|---|
| `build.gradle.kts.tpl`<br><sub>51 baris</sub> | — |
| `proguard-rules.pro.tpl`<br><sub>3 baris</sub> | — |

#### `templates/android/app/src/main/`

| File | Fungsi / deklarasi |
|---|---|
| `AndroidManifest.xml.tpl`<br><sub>20 baris</sub> | — |

#### `templates/android/app/src/main/java/@@package_path@@/`

| File | Fungsi / deklarasi |
|---|---|
| `MainActivity.kt.tpl`<br><sub>21 baris</sub> | — |

#### `templates/android/app/src/main/res/values/`

| File | Fungsi / deklarasi |
|---|---|
| `strings.xml.tpl`<br><sub>5 baris</sub> | — |

#### `templates/android/app/src/test/java/@@package_path@@/`

| File | Fungsi / deklarasi |
|---|---|
| `SmokeTest.kt.tpl`<br><sub>12 baris</sub> | — |

#### `templates/android/dot_github/`

| File | Fungsi / deklarasi |
|---|---|
| `dependabot.yml.tpl`<br><sub>11 baris</sub> | — |

#### `templates/android/dot_github/workflows/`

| File | Fungsi / deklarasi |
|---|---|
| `ci.yml.tpl`<br><sub>23 baris</sub> | — |

#### `templates/android/gradle/`

| File | Fungsi / deklarasi |
|---|---|
| `libs.versions.toml.tpl`<br><sub>24 baris</sub> | — |

#### `templates/common/`

| File | Fungsi / deklarasi |
|---|---|
| `CHANGELOG.md.tpl`<br><sub>13 baris</sub> | — |
| `CODE_OF_CONDUCT.md.tpl`<br><sub>36 baris</sub> | — |
| `CONTRIBUTING.md.tpl`<br><sub>38 baris</sub> | — |
| `README.md.tpl`<br><sub>37 baris</sub> | — |
| `SECURITY.md.tpl`<br><sub>16 baris</sub> | — |
| `SUPPORT.md.tpl`<br><sub>12 baris</sub> | — |
| `dot_editorconfig.tpl`<br><sub>19 baris</sub> | — |
| `dot_gitattributes.tpl`<br><sub>17 baris</sub> | — |
| `dot_gitignore.tpl`<br><sub>15 baris</sub> | — |

#### `templates/common.id/`

| File | Fungsi / deklarasi |
|---|---|
| `CODE_OF_CONDUCT.md.tpl`<br><sub>34 baris</sub> | — |
| `CONTRIBUTING.md.tpl`<br><sub>38 baris</sub> | — |
| `README.md.tpl`<br><sub>37 baris</sub> | — |
| `SECURITY.md.tpl`<br><sub>16 baris</sub> | — |
| `SUPPORT.md.tpl`<br><sub>12 baris</sub> | — |

#### `templates/common.id/docs/`

| File | Fungsi / deklarasi |
|---|---|
| `index.md.tpl`<br><sub>4 baris</sub> | — |

#### `templates/common.id/dot_github/`

| File | Fungsi / deklarasi |
|---|---|
| `PULL_REQUEST_TEMPLATE.md.tpl`<br><sub>11 baris</sub> | — |

#### `templates/common.id/dot_github/ISSUE_TEMPLATE/`

| File | Fungsi / deklarasi |
|---|---|
| `bug_report.md.tpl`<br><sub>17 baris</sub> | — |
| `feature_request.md.tpl`<br><sub>12 baris</sub> | — |

#### `templates/common/assets/`

| File | Fungsi / deklarasi |
|---|---|
| `dot_gitkeep.tpl`<br><sub>1 baris</sub> | — |

#### `templates/common/docs/`

| File | Fungsi / deklarasi |
|---|---|
| `index.md.tpl`<br><sub>4 baris</sub> | — |

#### `templates/common/dot_github/`

| File | Fungsi / deklarasi |
|---|---|
| `CODEOWNERS.tpl`<br><sub>4 baris</sub> | — |
| `PULL_REQUEST_TEMPLATE.md.tpl`<br><sub>11 baris</sub> | — |
| `dependabot.yml.tpl`<br><sub>7 baris</sub> | — |

#### `templates/common/dot_github/ISSUE_TEMPLATE/`

| File | Fungsi / deklarasi |
|---|---|
| `bug_report.md.tpl`<br><sub>17 baris</sub> | — |
| `config.yml.tpl`<br><sub>2 baris</sub> | — |
| `feature_request.md.tpl`<br><sub>12 baris</sub> | — |

#### `templates/common/dot_reposkel/`

| File | Fungsi / deklarasi |
|---|---|
| `BRIEF.md.tpl`<br><sub>18 baris</sub> | — |

#### `templates/cpp/`

| File | Fungsi / deklarasi |
|---|---|
| `CMakeLists.txt.tpl`<br><sub>23 baris</sub> | — |
| `dot_clang-format.tpl`<br><sub>4 baris</sub> | — |
| `dot_gitignore.tpl`<br><sub>27 baris</sub> | — |

#### `templates/cpp/dot_github/workflows/`

| File | Fungsi / deklarasi |
|---|---|
| `ci.yml.tpl`<br><sub>23 baris</sub> | — |

#### `templates/cpp/include/@@package@@/`

| File | Fungsi / deklarasi |
|---|---|
| `@@package@@.hpp.tpl`<br><sub>9 baris</sub> | — |

#### `templates/cpp/src/`

| File | Fungsi / deklarasi |
|---|---|
| `@@package@@.cpp.tpl`<br><sub>10 baris</sub> | — |

#### `templates/cpp/tests/`

| File | Fungsi / deklarasi |
|---|---|
| `test_main.cpp.tpl`<br><sub>14 baris</sub> | — |

#### `templates/csharp/`

| File | Fungsi / deklarasi |
|---|---|
| `Directory.Build.props.tpl`<br><sub>10 baris</sub> | — |
| `dot_gitignore.tpl`<br><sub>23 baris</sub> | — |

#### `templates/csharp/dot_github/`

| File | Fungsi / deklarasi |
|---|---|
| `dependabot.yml.tpl`<br><sub>11 baris</sub> | — |

#### `templates/csharp/dot_github/workflows/`

| File | Fungsi / deklarasi |
|---|---|
| `ci.yml.tpl`<br><sub>21 baris</sub> | — |

#### `templates/csharp/src/@@camel@@/`

| File | Fungsi / deklarasi |
|---|---|
| `@@camel@@.csproj.tpl`<br><sub>15 baris</sub> | — |
| `Info.cs.tpl`<br><sub>9 baris</sub> | — |

#### `templates/csharp/tests/@@camel@@.Tests/`

| File | Fungsi / deklarasi |
|---|---|
| `@@camel@@.Tests.csproj.tpl`<br><sub>15 baris</sub> | — |
| `InfoTests.cs.tpl`<br><sub>13 baris</sub> | — |

#### `templates/dart/`

| File | Fungsi / deklarasi |
|---|---|
| `analysis_options.yaml.tpl`<br><sub>7 baris</sub> | — |
| `dot_gitignore.tpl`<br><sub>22 baris</sub> | — |
| `pubspec.yaml.tpl`<br><sub>12 baris</sub> | — |

#### `templates/dart/dot_github/`

| File | Fungsi / deklarasi |
|---|---|
| `dependabot.yml.tpl`<br><sub>11 baris</sub> | — |

#### `templates/dart/dot_github/workflows/`

| File | Fungsi / deklarasi |
|---|---|
| `ci.yml.tpl`<br><sub>21 baris</sub> | — |

#### `templates/dart/lib/`

| File | Fungsi / deklarasi |
|---|---|
| `@@package@@.dart.tpl`<br><sub>6 baris</sub> | — |

#### `templates/dart/test/`

| File | Fungsi / deklarasi |
|---|---|
| `@@package@@_test.dart.tpl`<br><sub>9 baris</sub> | — |

#### `templates/elixir/`

| File | Fungsi / deklarasi |
|---|---|
| `dot_formatter.exs.tpl`<br><sub>4 baris</sub> | — |
| `dot_gitignore.tpl`<br><sub>23 baris</sub> | — |
| `mix.exs.tpl`<br><sub>32 baris</sub> | — |

#### `templates/elixir/dot_github/`

| File | Fungsi / deklarasi |
|---|---|
| `dependabot.yml.tpl`<br><sub>11 baris</sub> | — |

#### `templates/elixir/dot_github/workflows/`

| File | Fungsi / deklarasi |
|---|---|
| `ci.yml.tpl`<br><sub>24 baris</sub> | — |

#### `templates/elixir/lib/`

| File | Fungsi / deklarasi |
|---|---|
| `@@package@@.ex.tpl`<br><sub>12 baris</sub> | — |

#### `templates/elixir/test/`

| File | Fungsi / deklarasi |
|---|---|
| `@@package@@_test.exs.tpl`<br><sub>8 baris</sub> | — |
| `test_helper.exs.tpl`<br><sub>2 baris</sub> | — |

#### `templates/go/`

| File | Fungsi / deklarasi |
|---|---|
| `@@go_package@@.go.tpl`<br><sub>6 baris</sub> | — |
| `@@go_package@@_test.go.tpl`<br><sub>10 baris</sub> | — |
| `dot_gitignore.tpl`<br><sub>23 baris</sub> | — |
| `go.mod.tpl`<br><sub>4 baris</sub> | — |

#### `templates/go/dot_github/`

| File | Fungsi / deklarasi |
|---|---|
| `dependabot.yml.tpl`<br><sub>11 baris</sub> | — |

#### `templates/go/dot_github/workflows/`

| File | Fungsi / deklarasi |
|---|---|
| `ci.yml.tpl`<br><sub>23 baris</sub> | — |

#### `templates/java/`

| File | Fungsi / deklarasi |
|---|---|
| `dot_gitignore.tpl`<br><sub>21 baris</sub> | — |
| `pom.xml.tpl`<br><sub>40 baris</sub> | — |

#### `templates/java/dot_github/`

| File | Fungsi / deklarasi |
|---|---|
| `dependabot.yml.tpl`<br><sub>11 baris</sub> | — |

#### `templates/java/dot_github/workflows/`

| File | Fungsi / deklarasi |
|---|---|
| `ci.yml.tpl`<br><sub>22 baris</sub> | — |

#### `templates/java/src/main/java/@@package_path@@/`

| File | Fungsi / deklarasi |
|---|---|
| `Version.java.tpl`<br><sub>10 baris</sub> | — |

#### `templates/java/src/test/java/@@package_path@@/`

| File | Fungsi / deklarasi |
|---|---|
| `VersionTest.java.tpl`<br><sub>13 baris</sub> | — |

#### `templates/kotlin/`

| File | Fungsi / deklarasi |
|---|---|
| `build.gradle.kts.tpl`<br><sub>20 baris</sub> | — |
| `dot_gitignore.tpl`<br><sub>22 baris</sub> | — |
| `gradle.properties.tpl`<br><sub>4 baris</sub> | — |
| `settings.gradle.kts.tpl`<br><sub>15 baris</sub> | — |

#### `templates/kotlin/dot_github/`

| File | Fungsi / deklarasi |
|---|---|
| `dependabot.yml.tpl`<br><sub>11 baris</sub> | — |

#### `templates/kotlin/dot_github/workflows/`

| File | Fungsi / deklarasi |
|---|---|
| `ci.yml.tpl`<br><sub>22 baris</sub> | — |

#### `templates/kotlin/gradle/`

| File | Fungsi / deklarasi |
|---|---|
| `libs.versions.toml.tpl`<br><sub>7 baris</sub> | — |

#### `templates/kotlin/src/main/kotlin/@@package_path@@/`

| File | Fungsi / deklarasi |
|---|---|
| `Version.kt.tpl`<br><sub>7 baris</sub> | — |

#### `templates/kotlin/src/test/kotlin/@@package_path@@/`

| File | Fungsi / deklarasi |
|---|---|
| `VersionTest.kt.tpl`<br><sub>12 baris</sub> | — |

#### `templates/node/`

| File | Fungsi / deklarasi |
|---|---|
| `dot_gitignore.tpl`<br><sub>21 baris</sub> | — |
| `package.json.tpl`<br><sub>17 baris</sub> | — |

#### `templates/node/dot_github/`

| File | Fungsi / deklarasi |
|---|---|
| `dependabot.yml.tpl`<br><sub>11 baris</sub> | — |

#### `templates/node/dot_github/workflows/`

| File | Fungsi / deklarasi |
|---|---|
| `ci.yml.tpl`<br><sub>26 baris</sub> | — |

#### `templates/node/src/`

| File | Fungsi / deklarasi |
|---|---|
| `index.js.tpl`<br><sub>8 baris</sub> | — |

#### `templates/node/test/`

| File | Fungsi / deklarasi |
|---|---|
| `index.test.js.tpl`<br><sub>9 baris</sub> | — |

#### `templates/php/`

| File | Fungsi / deklarasi |
|---|---|
| `composer.json.tpl`<br><sub>27 baris</sub> | — |
| `dot_gitignore.tpl`<br><sub>21 baris</sub> | — |
| `phpunit.xml.dist.tpl`<br><sub>17 baris</sub> | — |

#### `templates/php/dot_github/`

| File | Fungsi / deklarasi |
|---|---|
| `dependabot.yml.tpl`<br><sub>11 baris</sub> | — |

#### `templates/php/dot_github/workflows/`

| File | Fungsi / deklarasi |
|---|---|
| `ci.yml.tpl`<br><sub>26 baris</sub> | — |

#### `templates/php/src/`

| File | Fungsi / deklarasi |
|---|---|
| `Version.php.tpl`<br><sub>11 baris</sub> | — |

#### `templates/php/tests/`

| File | Fungsi / deklarasi |
|---|---|
| `VersionTest.php.tpl`<br><sub>17 baris</sub> | — |

#### `templates/python/`

| File | Fungsi / deklarasi |
|---|---|
| `dot_gitignore.tpl`<br><sub>29 baris</sub> | — |
| `pyproject.toml.tpl`<br><sub>36 baris</sub> | — |

#### `templates/python/dot_github/`

| File | Fungsi / deklarasi |
|---|---|
| `dependabot.yml.tpl`<br><sub>11 baris</sub> | — |

#### `templates/python/dot_github/workflows/`

| File | Fungsi / deklarasi |
|---|---|
| `ci.yml.tpl`<br><sub>29 baris</sub> | — |

#### `templates/python/examples/`

| File | Fungsi / deklarasi |
|---|---|
| `basic.py.tpl`<br><sub>7 baris</sub> | — |

#### `templates/python/src/@@package@@/`

| File | Fungsi / deklarasi |
|---|---|
| `__init__.py.tpl`<br><sub>4 baris</sub> | — |
| `py.typed.tpl`<br><sub>1 baris</sub> | — |

#### `templates/python/tests/`

| File | Fungsi / deklarasi |
|---|---|
| `test_smoke.py.tpl`<br><sub>6 baris</sub> | — |

#### `templates/ruby/`

| File | Fungsi / deklarasi |
|---|---|
| `@@slug@@.gemspec.tpl`<br><sub>14 baris</sub> | — |
| `Gemfile.tpl`<br><sub>9 baris</sub> | — |
| `Rakefile.tpl`<br><sub>9 baris</sub> | — |
| `dot_gitignore.tpl`<br><sub>23 baris</sub> | — |

#### `templates/ruby/dot_github/`

| File | Fungsi / deklarasi |
|---|---|
| `dependabot.yml.tpl`<br><sub>11 baris</sub> | — |

#### `templates/ruby/dot_github/workflows/`

| File | Fungsi / deklarasi |
|---|---|
| `ci.yml.tpl`<br><sub>25 baris</sub> | — |

#### `templates/ruby/lib/`

| File | Fungsi / deklarasi |
|---|---|
| `@@package@@.rb.tpl`<br><sub>5 baris</sub> | — |

#### `templates/ruby/lib/@@package@@/`

| File | Fungsi / deklarasi |
|---|---|
| `version.rb.tpl`<br><sub>4 baris</sub> | — |

#### `templates/ruby/test/`

| File | Fungsi / deklarasi |
|---|---|
| `@@package@@_test.rb.tpl`<br><sub>8 baris</sub> | — |
| `test_helper.rb.tpl`<br><sub>5 baris</sub> | — |

#### `templates/rust/`

| File | Fungsi / deklarasi |
|---|---|
| `Cargo.toml.tpl`<br><sub>13 baris</sub> | — |
| `dot_gitignore.tpl`<br><sub>19 baris</sub> | — |

#### `templates/rust/dot_github/`

| File | Fungsi / deklarasi |
|---|---|
| `dependabot.yml.tpl`<br><sub>11 baris</sub> | — |

#### `templates/rust/dot_github/workflows/`

| File | Fungsi / deklarasi |
|---|---|
| `ci.yml.tpl`<br><sub>22 baris</sub> | — |

#### `templates/rust/src/`

| File | Fungsi / deklarasi |
|---|---|
| `lib.rs.tpl`<br><sub>17 baris</sub> | — |

#### `templates/swift/`

| File | Fungsi / deklarasi |
|---|---|
| `Package.swift.tpl`<br><sub>14 baris</sub> | — |
| `dot_gitignore.tpl`<br><sub>23 baris</sub> | — |

#### `templates/swift/Sources/@@camel@@/`

| File | Fungsi / deklarasi |
|---|---|
| `@@camel@@.swift.tpl`<br><sub>6 baris</sub> | — |

#### `templates/swift/Tests/@@camel@@Tests/`

| File | Fungsi / deklarasi |
|---|---|
| `@@camel@@Tests.swift.tpl`<br><sub>9 baris</sub> | — |

#### `templates/swift/dot_github/`

| File | Fungsi / deklarasi |
|---|---|
| `dependabot.yml.tpl`<br><sub>11 baris</sub> | — |

#### `templates/swift/dot_github/workflows/`

| File | Fungsi / deklarasi |
|---|---|
| `ci.yml.tpl`<br><sub>24 baris</sub> | — |

#### `templates/typescript/`

| File | Fungsi / deklarasi |
|---|---|
| `dot_gitignore.tpl`<br><sub>22 baris</sub> | — |
| `package.json.tpl`<br><sub>23 baris</sub> | — |
| `tsconfig.json.tpl`<br><sub>15 baris</sub> | — |

#### `templates/typescript/dot_github/`

| File | Fungsi / deklarasi |
|---|---|
| `dependabot.yml.tpl`<br><sub>11 baris</sub> | — |

#### `templates/typescript/dot_github/workflows/`

| File | Fungsi / deklarasi |
|---|---|
| `ci.yml.tpl`<br><sub>25 baris</sub> | — |

#### `templates/typescript/src/`

| File | Fungsi / deklarasi |
|---|---|
| `index.ts.tpl`<br><sub>8 baris</sub> | — |

#### `templates/typescript/test/`

| File | Fungsi / deklarasi |
|---|---|
| `index.test.ts.tpl`<br><sub>9 baris</sub> | — |

### 5.4 `tests`

#### `./`

| File | Fungsi / deklarasi |
|---|---|
| `conftest.py`<br><sub>31 baris</sub> | `make_project` |
| `test_checks.py`<br><sub>66 baris</sub> | 8 test: `test_fresh_skeleton_fails_on_markers`, `test_clean_project_passes`, `test_detects_secrets_without_echoing_them`, `test_forbidden_files_and_missing_essentials`, `test_gradle_project_needs_wrapper` … |
| `test_cli.py`<br><sub>248 baris</sub> | 25 test: `test_init_then_todo_json_check_and_finish_block`, `test_finish_succeeds_once_markers_are_resolved`, `test_init_errors_return_2`, `test_list`, `test_init_branch_and_no_ci` … |
| `test_config.py`<br><sub>87 baris</sub> | 10 test: `test_empty_environment_gives_no_defaults`, `test_blank_values_count_as_unset`, `test_valid_values_are_parsed`, `test_directory_expands_home`, `test_bad_values_name_the_variable` … |
| `test_licenses.py`<br><sub>54 baris</sub> | 7 test: `test_every_license_has_a_friendly_name`, `test_license_renders`, `test_short_licenses_carry_copyright_line`, `test_canonical_texts_are_verbatim`, `test_new_short_licenses_carry_copyright_line` … |
| `test_render.py`<br><sub>25 baris</sub> | 4 test: `test_render_replaces_variables`, `test_render_leaves_github_expressions_alone`, `test_render_unknown_variable_raises`, `test_render_path_dotfiles_and_variables` |
| `test_scaffold.py`<br><sub>205 baris</sub> | 23 test: `test_slug_and_package`, `test_invalid_names_rejected`, `test_invalid_package_id_rejected`, `test_every_type_has_the_professional_core`, `test_python_layout_and_metadata` … |
| `test_ui.py`<br><sub>162 baris</sub> | 17 test: `test_choice_moves_with_arrows_and_wraps`, `test_choice_starts_on_default_and_supports_vim_keys`, `test_choice_home_end_and_paging`, `test_choice_escape_cancels`, `test_choice_restores_cursor` … |

### 5.5 `(root)`

#### `./`

| File | Fungsi / deklarasi |
|---|---|
| `.editorconfig`<br><sub>16 baris</sub> | — |
| `.gitignore`<br><sub>29 baris</sub> | — |
| `.reposkelignore`<br><sub>5 baris</sub> | — |
| `CHANGELOG.md`<br><sub>55 baris</sub> | Changelog |
| `CODE_OF_CONDUCT.md`<br><sub>37 baris</sub> | Code of Conduct |
| `CONTRIBUTING.md`<br><sub>38 baris</sub> | Contributing to reposkel |
| `LICENSE`<br><sub>22 baris</sub> | — |
| `README.id.md`<br><sub>116 baris</sub> | reposkel |
| `README.md`<br><sub>124 baris</sub> | reposkel |
| `SECURITY.md`<br><sub>16 baris</sub> | Security Policy |
| `pyproject.toml`<br><sub>47 baris</sub> | — |

---

## 7. Peta Pemanggilan Fungsi

Dokumen ini menunjukkan **di mana fungsi dipanggil** dan **di mana fungsi tujuan dideklarasikan**.

## Ringkasan

- Jumlah deklarasi fungsi: **179**
- Jumlah lokasi pemanggilan terdeteksi: **313**
- File yang memiliki pemanggilan: **18**

## Daftar pemanggilan per file

### `src/reposkel/__main__.py`

**1. `main()`**

- Dipanggil pada: `src/reposkel/__main__.py:3`
- Pemanggil terdekat: `<module>()` (perkiraan: `src/reposkel/__main__.py:1`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/cli.py:371` — `def main(argv: list[str] | None = None) -> int`
- Tingkat kecocokan: `name-match`

---

### `src/reposkel/checks.py`

**2. `candidate_files()`**

- Dipanggil pada: `src/reposkel/checks.py:59`
- Pemanggil terdekat: `run_checks()` (perkiraan: `src/reposkel/checks.py:57`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/fsutil.py:48` — `def candidate_files(root: Path) -> list[str]`
- Tingkat kecocokan: `name-match`

**3. `load_ignore()`**

- Dipanggil pada: `src/reposkel/checks.py:60`
- Pemanggil terdekat: `run_checks()` (perkiraan: `src/reposkel/checks.py:57`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/fsutil.py:65` — `def load_ignore(root: Path) -> list[str]`
- Tingkat kecocokan: `name-match`

**4. `in_work_dir()`**

- Dipanggil pada: `src/reposkel/checks.py:75`
- Pemanggil terdekat: `run_checks()` (perkiraan: `src/reposkel/checks.py:57`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/fsutil.py:77` — `def in_work_dir(rel: str) -> bool`
- Tingkat kecocokan: `name-match`

**5. `in_work_dir()`**

- Dipanggil pada: `src/reposkel/checks.py:79`
- Pemanggil terdekat: `run_checks()` (perkiraan: `src/reposkel/checks.py:57`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/fsutil.py:77` — `def in_work_dir(rel: str) -> bool`
- Tingkat kecocokan: `name-match`

**6. `read_text()`**

- Dipanggil pada: `src/reposkel/checks.py:81`
- Pemanggil terdekat: `run_checks()` (perkiraan: `src/reposkel/checks.py:57`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/fsutil.py:56` — `def read_text(path: Path) -> str | None`
- Tingkat kecocokan: `name-match`

**7. `is_ignored()`**

- Dipanggil pada: `src/reposkel/checks.py:88`
- Pemanggil terdekat: `run_checks()` (perkiraan: `src/reposkel/checks.py:57`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/fsutil.py:73` — `def is_ignored(rel: str, patterns: list[str]) -> bool`
- Tingkat kecocokan: `name-match`

**8. `find_in_text()`**

- Dipanggil pada: `src/reposkel/checks.py:90`
- Pemanggil terdekat: `run_checks()` (perkiraan: `src/reposkel/checks.py:57`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/tasks.py:27` — `def find_in_text(path: str, text: str) -> list[Task]`
- Tingkat kecocokan: `name-match`

**9. `in_work_dir()`**

- Dipanggil pada: `src/reposkel/checks.py:100`
- Pemanggil terdekat: `run_checks()` (perkiraan: `src/reposkel/checks.py:57`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/fsutil.py:77` — `def in_work_dir(rel: str) -> bool`
- Tingkat kecocokan: `name-match`

---

### `src/reposkel/cli.py`

**10. `ask_text()`**

- Dipanggil pada: `src/reposkel/cli.py:125`
- Pemanggil terdekat: `_ask_optional()` (perkiraan: `src/reposkel/cli.py:121`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/ui.py:280` — `def ask_text(question: str, default: str = '', *, hint: str = '', validate: Callable[[str], str | None] | None = None) -> str`
- Tingkat kecocokan: `name-match`

**11. `ask_text()`**

- Dipanggil pada: `src/reposkel/cli.py:135`
- Pemanggil terdekat: `_wizard()` (perkiraan: `src/reposkel/cli.py:128`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/ui.py:280` — `def ask_text(question: str, default: str = '', *, hint: str = '', validate: Callable[[str], str | None] | None = None) -> str`
- Tingkat kecocokan: `name-match`

**12. `ask_choice()`**

- Dipanggil pada: `src/reposkel/cli.py:138`
- Pemanggil terdekat: `_wizard()` (perkiraan: `src/reposkel/cli.py:128`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/ui.py:327` — `def ask_choice(question: str, options: Sequence[Option], default: str | None = None, *, page: int = 10) -> str`
- Tingkat kecocokan: `name-match`

**13. `ask_choice()`**

- Dipanggil pada: `src/reposkel/cli.py:141`
- Pemanggil terdekat: `_wizard()` (perkiraan: `src/reposkel/cli.py:128`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/ui.py:327` — `def ask_choice(question: str, options: Sequence[Option], default: str | None = None, *, page: int = 10) -> str`
- Tingkat kecocokan: `name-match`

**14. `ask_choice()`**

- Dipanggil pada: `src/reposkel/cli.py:144`
- Pemanggil terdekat: `_wizard()` (perkiraan: `src/reposkel/cli.py:128`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/ui.py:327` — `def ask_choice(question: str, options: Sequence[Option], default: str | None = None, *, page: int = 10) -> str`
- Tingkat kecocokan: `name-match`

**15. `_ask_optional()`**

- Dipanggil pada: `src/reposkel/cli.py:146`
- Pemanggil terdekat: `_wizard()` (perkiraan: `src/reposkel/cli.py:128`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/cli.py:121` — `def _ask_optional(question: str, current: str, placeholder: str) -> str`
- Tingkat kecocokan: `same-file`

**16. `_ask_optional()`**

- Dipanggil pada: `src/reposkel/cli.py:148`
- Pemanggil terdekat: `_wizard()` (perkiraan: `src/reposkel/cli.py:128`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/cli.py:121` — `def _ask_optional(question: str, current: str, placeholder: str) -> str`
- Tingkat kecocokan: `same-file`

**17. `_ask_optional()`**

- Dipanggil pada: `src/reposkel/cli.py:150`
- Pemanggil terdekat: `_wizard()` (perkiraan: `src/reposkel/cli.py:128`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/cli.py:121` — `def _ask_optional(question: str, current: str, placeholder: str) -> str`
- Tingkat kecocokan: `same-file`

**18. `ask_text()`**

- Dipanggil pada: `src/reposkel/cli.py:152`
- Pemanggil terdekat: `_wizard()` (perkiraan: `src/reposkel/cli.py:128`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/ui.py:280` — `def ask_text(question: str, default: str = '', *, hint: str = '', validate: Callable[[str], str | None] | None = None) -> str`
- Tingkat kecocokan: `name-match`

**19. `ask_confirm()`**

- Dipanggil pada: `src/reposkel/cli.py:153`
- Pemanggil terdekat: `_wizard()` (perkiraan: `src/reposkel/cli.py:128`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/ui.py:296` — `def ask_confirm(question: str, default: bool = True) -> bool`
- Tingkat kecocokan: `name-match`

**20. `ask_confirm()`**

- Dipanggil pada: `src/reposkel/cli.py:154`
- Pemanggil terdekat: `_wizard()` (perkiraan: `src/reposkel/cli.py:128`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/ui.py:296` — `def ask_confirm(question: str, default: bool = True) -> bool`
- Tingkat kecocokan: `name-match`

**21. `ask_text()`**

- Dipanggil pada: `src/reposkel/cli.py:156`
- Pemanggil terdekat: `_wizard()` (perkiraan: `src/reposkel/cli.py:128`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/ui.py:280` — `def ask_text(question: str, default: str = '', *, hint: str = '', validate: Callable[[str], str | None] | None = None) -> str`
- Tingkat kecocokan: `name-match`

**22. `load()`**

- Dipanggil pada: `src/reposkel/cli.py:161`
- Pemanggil terdekat: `_init()` (perkiraan: `src/reposkel/cli.py:159`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/config.py:78` — `def load(environ: Mapping[str, str] | None = None) -> EnvDefaults`
- Tingkat kecocokan: `name-match`

**23. `can_prompt()`**

- Dipanggil pada: `src/reposkel/cli.py:166`
- Pemanggil terdekat: `_init()` (perkiraan: `src/reposkel/cli.py:159`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/ui.py:31` — `def can_prompt() -> bool`
- Tingkat kecocokan: `name-match`

**24. `can_prompt()`**

- Dipanggil pada: `src/reposkel/cli.py:167`
- Pemanggil terdekat: `_init()` (perkiraan: `src/reposkel/cli.py:159`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/ui.py:31` — `def can_prompt() -> bool`
- Tingkat kecocokan: `name-match`

**25. `git_user_name()`**

- Dipanggil pada: `src/reposkel/cli.py:178`
- Pemanggil terdekat: `_init()` (perkiraan: `src/reposkel/cli.py:159`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/scaffold.py:231` — `def git_user_name() -> str | None`
- Tingkat kecocokan: `name-match`

**26. `_pick()`**

- Dipanggil pada: `src/reposkel/cli.py:193`
- Pemanggil terdekat: `_init()` (perkiraan: `src/reposkel/cli.py:159`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/cli.py:104` — `def _pick(flag, env_value, fallback)`
- Tingkat kecocokan: `same-file`

**27. `_wizard()`**

- Dipanggil pada: `src/reposkel/cli.py:199`
- Pemanggil terdekat: `_init()` (perkiraan: `src/reposkel/cli.py:159`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/cli.py:128` — `def _wizard(args, values: dict, sources: dict, *, full: bool) -> None`
- Tingkat kecocokan: `same-file`

**28. `to_package()`**

- Dipanggil pada: `src/reposkel/cli.py:201`
- Pemanggil terdekat: `_init()` (perkiraan: `src/reposkel/cli.py:159`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/scaffold.py:81` — `def to_package(text: str) -> str`
- Tingkat kecocokan: `name-match`

**29. `_summary()`**

- Dipanggil pada: `src/reposkel/cli.py:216`
- Pemanggil terdekat: `_init()` (perkiraan: `src/reposkel/cli.py:159`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/cli.py:262` — `def _summary(project: Project, target: Path, sources: dict, git: bool) -> None`
- Tingkat kecocokan: `same-file`

**30. `ask_confirm()`**

- Dipanggil pada: `src/reposkel/cli.py:217`
- Pemanggil terdekat: `_init()` (perkiraan: `src/reposkel/cli.py:159`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/ui.py:296` — `def ask_confirm(question: str, default: bool = True) -> bool`
- Tingkat kecocokan: `name-match`

**31. `update()`**

- Dipanggil pada: `src/reposkel/cli.py:226`
- Pemanggil terdekat: `_progress()` (perkiraan: `src/reposkel/cli.py:222`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/ui.py:145` — `def update(label: str) -> None`
  - `src/reposkel/ui.py:180` — `def update(current: int, detail: str = '') -> None`
- Tingkat kecocokan: `name-match`

**32. `create()`**

- Dipanggil pada: `src/reposkel/cli.py:229`
- Pemanggil terdekat: `_init()` (perkiraan: `src/reposkel/cli.py:159`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/scaffold.py:191` — `def create(project: Project, target: Path, *, force: bool = False, dry_run: bool = False, on_progress: Callable[[int, int, str], None] | None = None) -> Result`
- Tingkat kecocokan: `name-match`

**33. `finish()`**

- Dipanggil pada: `src/reposkel/cli.py:233`
- Pemanggil terdekat: `_init()` (perkiraan: `src/reposkel/cli.py:159`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/ui.py:198` — `def finish() -> None`
- Tingkat kecocokan: `name-match`

**34. `ok()`**

- Dipanggil pada: `src/reposkel/cli.py:242`
- Pemanggil terdekat: `_init()` (perkiraan: `src/reposkel/cli.py:159`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/ui.py:102` — `def ok(message: str) -> str`
- Tingkat kecocokan: `name-match`

**35. `git_init()`**

- Dipanggil pada: `src/reposkel/cli.py:249`
- Pemanggil terdekat: `_init()` (perkiraan: `src/reposkel/cli.py:159`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/scaffold.py:242` — `def git_init(target: Path, branch: str = 'main') -> bool`
- Tingkat kecocokan: `name-match`

**36. `print_table()`**

- Dipanggil pada: `src/reposkel/cli.py:283`
- Pemanggil terdekat: `_summary()` (perkiraan: `src/reposkel/cli.py:262`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/ui.py:392` — `def print_table(rows: Sequence[tuple[str, str]], *, title: str | None = None) -> None`
- Tingkat kecocokan: `name-match`

**37. `example_script()`**

- Dipanggil pada: `src/reposkel/cli.py:289`
- Pemanggil terdekat: `_env()` (perkiraan: `src/reposkel/cli.py:287`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/config.py:122` — `def example_script() -> str`
- Tingkat kecocokan: `name-match`

**38. `print_table()`**

- Dipanggil pada: `src/reposkel/cli.py:295`
- Pemanggil terdekat: `_env()` (perkiraan: `src/reposkel/cli.py:287`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/ui.py:392` — `def print_table(rows: Sequence[tuple[str, str]], *, title: str | None = None) -> None`
- Tingkat kecocokan: `name-match`

**39. `load()`**

- Dipanggil pada: `src/reposkel/cli.py:298`
- Pemanggil terdekat: `_env()` (perkiraan: `src/reposkel/cli.py:287`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/config.py:78` — `def load(environ: Mapping[str, str] | None = None) -> EnvDefaults`
- Tingkat kecocokan: `name-match`

**40. `_scan()`**

- Dipanggil pada: `src/reposkel/cli.py:312`
- Pemanggil terdekat: `_todo()` (perkiraan: `src/reposkel/cli.py:311`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/cli.py:305` — `def _scan(label: str, func, *, quiet: bool = False)`
- Tingkat kecocokan: `same-file`

**41. `collect()`**

- Dipanggil pada: `src/reposkel/cli.py:312`
- Pemanggil terdekat: `_todo()` (perkiraan: `src/reposkel/cli.py:311`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/tasks.py:36` — `def collect(root: Path) -> list[Task]`
- Tingkat kecocokan: `name-match`

**42. `as_dict()`**

- Dipanggil pada: `src/reposkel/cli.py:314`
- Pemanggil terdekat: `_todo()` (perkiraan: `src/reposkel/cli.py:311`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/checks.py:49` — `def as_dict() -> dict[str, object]`
  - `src/reposkel/tasks.py:23` — `def as_dict() -> dict[str, object]`
- Tingkat kecocokan: `name-match`

**43. `as_dict()`**

- Dipanggil pada: `src/reposkel/cli.py:330`
- Pemanggil terdekat: `_report()` (perkiraan: `src/reposkel/cli.py:325`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/checks.py:49` — `def as_dict() -> dict[str, object]`
  - `src/reposkel/tasks.py:23` — `def as_dict() -> dict[str, object]`
- Tingkat kecocokan: `name-match`

**44. `format()`**

- Dipanggil pada: `src/reposkel/cli.py:333`
- Pemanggil terdekat: `_report()` (perkiraan: `src/reposkel/cli.py:325`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/checks.py:52` — `def format() -> str`
- Tingkat kecocokan: `name-match`

**45. `_scan()`**

- Dipanggil pada: `src/reposkel/cli.py:345`
- Pemanggil terdekat: `_check()` (perkiraan: `src/reposkel/cli.py:344`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/cli.py:305` — `def _scan(label: str, func, *, quiet: bool = False)`
- Tingkat kecocokan: `same-file`

**46. `run_checks()`**

- Dipanggil pada: `src/reposkel/cli.py:345`
- Pemanggil terdekat: `_check()` (perkiraan: `src/reposkel/cli.py:344`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/checks.py:57` — `def run_checks(root: Path) -> list[Finding]`
- Tingkat kecocokan: `name-match`

**47. `_report()`**

- Dipanggil pada: `src/reposkel/cli.py:346`
- Pemanggil terdekat: `_check()` (perkiraan: `src/reposkel/cli.py:344`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/cli.py:325` — `def _report(findings, *, strict: bool = False, as_json: bool = False) -> int`
- Tingkat kecocokan: `same-file`

**48. `_scan()`**

- Dipanggil pada: `src/reposkel/cli.py:351`
- Pemanggil terdekat: `_finish()` (perkiraan: `src/reposkel/cli.py:349`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/cli.py:305` — `def _scan(label: str, func, *, quiet: bool = False)`
- Tingkat kecocokan: `same-file`

**49. `run_checks()`**

- Dipanggil pada: `src/reposkel/cli.py:351`
- Pemanggil terdekat: `_finish()` (perkiraan: `src/reposkel/cli.py:349`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/checks.py:57` — `def run_checks(root: Path) -> list[Finding]`
- Tingkat kecocokan: `name-match`

**50. `has_errors()`**

- Dipanggil pada: `src/reposkel/cli.py:353`
- Pemanggil terdekat: `_finish()` (perkiraan: `src/reposkel/cli.py:349`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/checks.py:107` — `def has_errors(findings: list[Finding]) -> bool`
- Tingkat kecocokan: `name-match`

**51. `_report()`**

- Dipanggil pada: `src/reposkel/cli.py:354`
- Pemanggil terdekat: `_finish()` (perkiraan: `src/reposkel/cli.py:349`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/cli.py:325` — `def _report(findings, *, strict: bool = False, as_json: bool = False) -> int`
- Tingkat kecocokan: `same-file`

**52. `_report()`**

- Dipanggil pada: `src/reposkel/cli.py:361`
- Pemanggil terdekat: `_finish()` (perkiraan: `src/reposkel/cli.py:349`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/cli.py:325` — `def _report(findings, *, strict: bool = False, as_json: bool = False) -> int`
- Tingkat kecocokan: `same-file`

**53. `_build_parser()`**

- Dipanggil pada: `src/reposkel/cli.py:372`
- Pemanggil terdekat: `main()` (perkiraan: `src/reposkel/cli.py:371`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/cli.py:41` — `def _build_parser() -> argparse.ArgumentParser`
- Tingkat kecocokan: `same-file`

---

### `src/reposkel/config.py`

**54. `_choice()`**

- Dipanggil pada: `src/reposkel/config.py:92`
- Pemanggil terdekat: `load()` (perkiraan: `src/reposkel/config.py:78`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/config.py:72` — `def _choice(name: str, raw: str, allowed) -> str`
- Tingkat kecocokan: `same-file`

**55. `_choice()`**

- Dipanggil pada: `src/reposkel/config.py:94`
- Pemanggil terdekat: `load()` (perkiraan: `src/reposkel/config.py:78`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/config.py:72` — `def _choice(name: str, raw: str, allowed) -> str`
- Tingkat kecocokan: `same-file`

**56. `_choice()`**

- Dipanggil pada: `src/reposkel/config.py:96`
- Pemanggil terdekat: `load()` (perkiraan: `src/reposkel/config.py:78`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/config.py:72` — `def _choice(name: str, raw: str, allowed) -> str`
- Tingkat kecocokan: `same-file`

**57. `parse_bool()`**

- Dipanggil pada: `src/reposkel/config.py:112`
- Pemanggil terdekat: `load()` (perkiraan: `src/reposkel/config.py:78`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/config.py:63` — `def parse_bool(name: str, raw: str) -> bool`
- Tingkat kecocokan: `same-file`

---

### `src/reposkel/fsutil.py`

**58. `_git_files()`**

- Dipanggil pada: `src/reposkel/fsutil.py:50`
- Pemanggil terdekat: `candidate_files()` (perkiraan: `src/reposkel/fsutil.py:48`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/fsutil.py:21` — `def _git_files(root: Path) -> list[str] | None`
- Tingkat kecocokan: `same-file`

**59. `_walk_files()`**

- Dipanggil pada: `src/reposkel/fsutil.py:52`
- Pemanggil terdekat: `candidate_files()` (perkiraan: `src/reposkel/fsutil.py:48`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/fsutil.py:38` — `def _walk_files(root: Path) -> list[str]`
- Tingkat kecocokan: `same-file`

**60. `read_text()`**

- Dipanggil pada: `src/reposkel/fsutil.py:66`
- Pemanggil terdekat: `load_ignore()` (perkiraan: `src/reposkel/fsutil.py:65`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/fsutil.py:56` — `def read_text(path: Path) -> str | None`
- Tingkat kecocokan: `same-file`

---

### `src/reposkel/licenses.py`

**61. `read_text()`**

- Dipanggil pada: `src/reposkel/licenses.py:224`
- Pemanggil terdekat: `render_license()` (perkiraan: `src/reposkel/licenses.py:221`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/fsutil.py:56` — `def read_text(path: Path) -> str | None`
- Tingkat kecocokan: `name-match`

**62. `format()`**

- Dipanggil pada: `src/reposkel/licenses.py:225`
- Pemanggil terdekat: `render_license()` (perkiraan: `src/reposkel/licenses.py:221`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/checks.py:52` — `def format() -> str`
- Tingkat kecocokan: `name-match`

---

### `src/reposkel/render.py`

**63. `render()`**

- Dipanggil pada: `src/reposkel/render.py:43`
- Pemanggil terdekat: `render_path()` (perkiraan: `src/reposkel/render.py:29`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/render.py:19` — `def render(text: str, context: Mapping[str, str]) -> str`
- Tingkat kecocokan: `same-file`

---

### `src/reposkel/scaffold.py`

**64. `slugify()`**

- Dipanggil pada: `src/reposkel/scaffold.py:82`
- Pemanggil terdekat: `to_package()` (perkiraan: `src/reposkel/scaffold.py:81`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/scaffold.py:71` — `def slugify(text: str) -> str`
- Tingkat kecocokan: `same-file`

**65. `slugify()`**

- Dipanggil pada: `src/reposkel/scaffold.py:101`
- Pemanggil terdekat: `__post_init__()` (perkiraan: `src/reposkel/scaffold.py:100`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/scaffold.py:71` — `def slugify(text: str) -> str`
- Tingkat kecocokan: `same-file`

**66. `slugify()`**

- Dipanggil pada: `src/reposkel/scaffold.py:123`
- Pemanggil terdekat: `slug()` (perkiraan: `src/reposkel/scaffold.py:122`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/scaffold.py:71` — `def slugify(text: str) -> str`
- Tingkat kecocokan: `same-file`

**67. `to_package()`**

- Dipanggil pada: `src/reposkel/scaffold.py:127`
- Pemanggil terdekat: `package()` (perkiraan: `src/reposkel/scaffold.py:126`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/scaffold.py:81` — `def to_package(text: str) -> str`
- Tingkat kecocokan: `same-file`

**68. `to_camel()`**

- Dipanggil pada: `src/reposkel/scaffold.py:153`
- Pemanggil terdekat: `context()` (perkiraan: `src/reposkel/scaffold.py:133`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/scaffold.py:75` — `def to_camel(text: str) -> str`
- Tingkat kecocokan: `same-file`

**69. `context()`**

- Dipanggil pada: `src/reposkel/scaffold.py:204`
- Pemanggil terdekat: `create()` (perkiraan: `src/reposkel/scaffold.py:191`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/scaffold.py:133` — `def context() -> dict[str, str]`
- Tingkat kecocokan: `same-file`

**70. `collect_templates()`**

- Dipanggil pada: `src/reposkel/scaffold.py:206`
- Pemanggil terdekat: `create()` (perkiraan: `src/reposkel/scaffold.py:191`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/scaffold.py:176` — `def collect_templates(project_type: str, lang: str = 'en') -> dict[str, Path]`
- Tingkat kecocokan: `same-file`

**71. `render()`**

- Dipanggil pada: `src/reposkel/scaffold.py:207`
- Pemanggil terdekat: `create()` (perkiraan: `src/reposkel/scaffold.py:191`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/render.py:19` — `def render(text: str, context: Mapping[str, str]) -> str`
- Tingkat kecocokan: `name-match`

**72. `render_path()`**

- Dipanggil pada: `src/reposkel/scaffold.py:207`
- Pemanggil terdekat: `create()` (perkiraan: `src/reposkel/scaffold.py:191`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/render.py:29` — `def render_path(template_path: str, context: Mapping[str, str]) -> str`
- Tingkat kecocokan: `name-match`

**73. `read_text()`**

- Dipanggil pada: `src/reposkel/scaffold.py:208`
- Pemanggil terdekat: `create()` (perkiraan: `src/reposkel/scaffold.py:191`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/fsutil.py:56` — `def read_text(path: Path) -> str | None`
- Tingkat kecocokan: `name-match`

**74. `render_license()`**

- Dipanggil pada: `src/reposkel/scaffold.py:210`
- Pemanggil terdekat: `create()` (perkiraan: `src/reposkel/scaffold.py:191`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/licenses.py:221` — `def render_license(spdx_id: str, year: int, author: str) -> str`
- Tingkat kecocokan: `name-match`

---

### `src/reposkel/tasks.py`

**75. `load_ignore()`**

- Dipanggil pada: `src/reposkel/tasks.py:37`
- Pemanggil terdekat: `collect()` (perkiraan: `src/reposkel/tasks.py:36`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/fsutil.py:65` — `def load_ignore(root: Path) -> list[str]`
- Tingkat kecocokan: `name-match`

**76. `candidate_files()`**

- Dipanggil pada: `src/reposkel/tasks.py:39`
- Pemanggil terdekat: `collect()` (perkiraan: `src/reposkel/tasks.py:36`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/fsutil.py:48` — `def candidate_files(root: Path) -> list[str]`
- Tingkat kecocokan: `name-match`

**77. `in_work_dir()`**

- Dipanggil pada: `src/reposkel/tasks.py:40`
- Pemanggil terdekat: `collect()` (perkiraan: `src/reposkel/tasks.py:36`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/fsutil.py:77` — `def in_work_dir(rel: str) -> bool`
- Tingkat kecocokan: `name-match`

**78. `is_ignored()`**

- Dipanggil pada: `src/reposkel/tasks.py:40`
- Pemanggil terdekat: `collect()` (perkiraan: `src/reposkel/tasks.py:36`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/fsutil.py:73` — `def is_ignored(rel: str, patterns: list[str]) -> bool`
- Tingkat kecocokan: `name-match`

**79. `read_text()`**

- Dipanggil pada: `src/reposkel/tasks.py:42`
- Pemanggil terdekat: `collect()` (perkiraan: `src/reposkel/tasks.py:36`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/fsutil.py:56` — `def read_text(path: Path) -> str | None`
- Tingkat kecocokan: `name-match`

**80. `find_in_text()`**

- Dipanggil pada: `src/reposkel/tasks.py:44`
- Pemanggil terdekat: `collect()` (perkiraan: `src/reposkel/tasks.py:36`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/tasks.py:27` — `def find_in_text(path: str, text: str) -> list[Task]`
- Tingkat kecocokan: `same-file`

---

### `src/reposkel/ui.py`

**81. `plain_requested()`**

- Dipanggil pada: `src/reposkel/ui.py:28`
- Pemanggil terdekat: `plain_mode()` (perkiraan: `src/reposkel/ui.py:27`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/config.py:116` — `def plain_requested(environ: Mapping[str, str] | None = None) -> bool`
- Tingkat kecocokan: `name-match`

**82. `_is_tty()`**

- Dipanggil pada: `src/reposkel/ui.py:43`
- Pemanggil terdekat: `animated()` (perkiraan: `src/reposkel/ui.py:42`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/ui.py:35` — `def _is_tty(stream: TextIO) -> bool`
- Tingkat kecocokan: `same-file`

**83. `plain_mode()`**

- Dipanggil pada: `src/reposkel/ui.py:43`
- Pemanggil terdekat: `animated()` (perkiraan: `src/reposkel/ui.py:42`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/ui.py:27` — `def plain_mode() -> bool`
- Tingkat kecocokan: `same-file`

**84. `animated()`**

- Dipanggil pada: `src/reposkel/ui.py:47`
- Pemanggil terdekat: `color_enabled()` (perkiraan: `src/reposkel/ui.py:46`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/ui.py:42` — `def animated(stream: TextIO | None = None) -> bool`
- Tingkat kecocokan: `same-file`

**85. `_unicode_ok()`**

- Dipanggil pada: `src/reposkel/ui.py:80`
- Pemanggil terdekat: `__init__()` (perkiraan: `src/reposkel/ui.py:79`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/ui.py:70` — `def _unicode_ok(stream: TextIO) -> bool`
- Tingkat kecocokan: `same-file`

**86. `color_enabled()`**

- Dipanggil pada: `src/reposkel/ui.py:96`
- Pemanggil terdekat: `style()` (perkiraan: `src/reposkel/ui.py:95`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/ui.py:46` — `def color_enabled(stream: TextIO | None = None) -> bool`
- Tingkat kecocokan: `same-file`

**87. `_enable_windows_vt()`**

- Dipanggil pada: `src/reposkel/ui.py:98`
- Pemanggil terdekat: `style()` (perkiraan: `src/reposkel/ui.py:95`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/ui.py:53` — `def _enable_windows_vt() -> None`
- Tingkat kecocokan: `same-file`

**88. `color_enabled()`**

- Dipanggil pada: `src/reposkel/ui.py:104`
- Pemanggil terdekat: `ok()` (perkiraan: `src/reposkel/ui.py:102`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/ui.py:46` — `def color_enabled(stream: TextIO | None = None) -> bool`
- Tingkat kecocokan: `same-file`

**89. `style()`**

- Dipanggil pada: `src/reposkel/ui.py:106`
- Pemanggil terdekat: `ok()` (perkiraan: `src/reposkel/ui.py:102`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/ui.py:95` — `def style(text: str, *names, stream: TextIO | None = None) -> str`
- Tingkat kecocokan: `same-file`

**90. `animated()`**

- Dipanggil pada: `src/reposkel/ui.py:126`
- Pemanggil terdekat: `__init__()` (perkiraan: `src/reposkel/ui.py:122`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/ui.py:42` — `def animated(stream: TextIO | None = None) -> bool`
- Tingkat kecocokan: `same-file`

**91. `_clip()`**

- Dipanggil pada: `src/reposkel/ui.py:140`
- Pemanggil terdekat: `_run()` (perkiraan: `src/reposkel/ui.py:136`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/ui.py:113` — `def _clip(text: str, room: int) -> str`
- Tingkat kecocokan: `same-file`

**92. `_width()`**

- Dipanggil pada: `src/reposkel/ui.py:140`
- Pemanggil terdekat: `_run()` (perkiraan: `src/reposkel/ui.py:136`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/ui.py:109` — `def _width(default: int = 80) -> int`
- Tingkat kecocokan: `same-file`

**93. `_write()`**

- Dipanggil pada: `src/reposkel/ui.py:141`
- Pemanggil terdekat: `_run()` (perkiraan: `src/reposkel/ui.py:136`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/ui.py:132` — `def _write(text: str) -> None`
- Tingkat kecocokan: `same-file`

**94. `_enable_windows_vt()`**

- Dipanggil pada: `src/reposkel/ui.py:150`
- Pemanggil terdekat: `__enter__()` (perkiraan: `src/reposkel/ui.py:148`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/ui.py:53` — `def _enable_windows_vt() -> None`
- Tingkat kecocokan: `same-file`

**95. `_write()`**

- Dipanggil pada: `src/reposkel/ui.py:151`
- Pemanggil terdekat: `__enter__()` (perkiraan: `src/reposkel/ui.py:148`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/ui.py:132` — `def _write(text: str) -> None`
- Tingkat kecocokan: `same-file`

**96. `_write()`**

- Dipanggil pada: `src/reposkel/ui.py:163`
- Pemanggil terdekat: `__exit__()` (perkiraan: `src/reposkel/ui.py:156`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/ui.py:132` — `def _write(text: str) -> None`
- Tingkat kecocokan: `same-file`

**97. `style()`**

- Dipanggil pada: `src/reposkel/ui.py:163`
- Pemanggil terdekat: `__exit__()` (perkiraan: `src/reposkel/ui.py:156`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/ui.py:95` — `def style(text: str, *names, stream: TextIO | None = None) -> str`
- Tingkat kecocokan: `same-file`

**98. `animated()`**

- Dipanggil pada: `src/reposkel/ui.py:175`
- Pemanggil terdekat: `__init__()` (perkiraan: `src/reposkel/ui.py:170`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/ui.py:42` — `def animated(stream: TextIO | None = None) -> bool`
- Tingkat kecocokan: `same-file`

**99. `_enable_windows_vt()`**

- Dipanggil pada: `src/reposkel/ui.py:184`
- Pemanggil terdekat: `update()` (perkiraan: `src/reposkel/ui.py:180`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/ui.py:53` — `def _enable_windows_vt() -> None`
- Tingkat kecocokan: `same-file`

**100. `_width()`**

- Dipanggil pada: `src/reposkel/ui.py:192`
- Pemanggil terdekat: `update()` (perkiraan: `src/reposkel/ui.py:180`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/ui.py:109` — `def _width(default: int = 80) -> int`
- Tingkat kecocokan: `same-file`

**101. `_clip()`**

- Dipanggil pada: `src/reposkel/ui.py:193`
- Pemanggil terdekat: `update()` (perkiraan: `src/reposkel/ui.py:180`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/ui.py:113` — `def _clip(text: str, room: int) -> str`
- Tingkat kecocokan: `same-file`

**102. `style()`**

- Dipanggil pada: `src/reposkel/ui.py:194`
- Pemanggil terdekat: `update()` (perkiraan: `src/reposkel/ui.py:180`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/ui.py:95` — `def style(text: str, *names, stream: TextIO | None = None) -> str`
- Tingkat kecocokan: `same-file`

**103. `_decode()`**

- Dipanggil pada: `src/reposkel/ui.py:258`
- Pemanggil terdekat: `read_key()` (perkiraan: `src/reposkel/ui.py:230`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/ui.py:216` — `def _decode(token: bytes) -> str`
- Tingkat kecocokan: `same-file`

**104. `can_prompt()`**

- Dipanggil pada: `src/reposkel/ui.py:269`
- Pemanggil terdekat: `_require_terminal()` (perkiraan: `src/reposkel/ui.py:268`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/ui.py:31` — `def can_prompt() -> bool`
- Tingkat kecocokan: `same-file`

**105. `_require_terminal()`**

- Dipanggil pada: `src/reposkel/ui.py:283`
- Pemanggil terdekat: `ask_text()` (perkiraan: `src/reposkel/ui.py:280`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/ui.py:268` — `def _require_terminal() -> None`
- Tingkat kecocokan: `same-file`

**106. `style()`**

- Dipanggil pada: `src/reposkel/ui.py:284`
- Pemanggil terdekat: `ask_text()` (perkiraan: `src/reposkel/ui.py:280`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/ui.py:95` — `def style(text: str, *names, stream: TextIO | None = None) -> str`
- Tingkat kecocokan: `same-file`

**107. `style()`**

- Dipanggil pada: `src/reposkel/ui.py:285`
- Pemanggil terdekat: `ask_text()` (perkiraan: `src/reposkel/ui.py:280`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/ui.py:95` — `def style(text: str, *names, stream: TextIO | None = None) -> str`
- Tingkat kecocokan: `same-file`

**108. `style()`**

- Dipanggil pada: `src/reposkel/ui.py:287`
- Pemanggil terdekat: `ask_text()` (perkiraan: `src/reposkel/ui.py:280`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/ui.py:95` — `def style(text: str, *names, stream: TextIO | None = None) -> str`
- Tingkat kecocokan: `same-file`

**109. `_ask_line()`**

- Dipanggil pada: `src/reposkel/ui.py:288`
- Pemanggil terdekat: `ask_text()` (perkiraan: `src/reposkel/ui.py:280`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/ui.py:273` — `def _ask_line(prompt: str) -> str`
- Tingkat kecocokan: `same-file`

**110. `style()`**

- Dipanggil pada: `src/reposkel/ui.py:291`
- Pemanggil terdekat: `ask_text()` (perkiraan: `src/reposkel/ui.py:280`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/ui.py:95` — `def style(text: str, *names, stream: TextIO | None = None) -> str`
- Tingkat kecocokan: `same-file`

**111. `_require_terminal()`**

- Dipanggil pada: `src/reposkel/ui.py:297`
- Pemanggil terdekat: `ask_confirm()` (perkiraan: `src/reposkel/ui.py:296`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/ui.py:268` — `def _require_terminal() -> None`
- Tingkat kecocokan: `same-file`

**112. `_ask_line()`**

- Dipanggil pada: `src/reposkel/ui.py:300`
- Pemanggil terdekat: `ask_confirm()` (perkiraan: `src/reposkel/ui.py:296`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/ui.py:273` — `def _ask_line(prompt: str) -> str`
- Tingkat kecocokan: `same-file`

**113. `style()`**

- Dipanggil pada: `src/reposkel/ui.py:300`
- Pemanggil terdekat: `ask_confirm()` (perkiraan: `src/reposkel/ui.py:296`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/ui.py:95` — `def style(text: str, *names, stream: TextIO | None = None) -> str`
- Tingkat kecocokan: `same-file`

**114. `style()`**

- Dipanggil pada: `src/reposkel/ui.py:307`
- Pemanggil terdekat: `ask_confirm()` (perkiraan: `src/reposkel/ui.py:296`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/ui.py:95` — `def style(text: str, *names, stream: TextIO | None = None) -> str`
- Tingkat kecocokan: `same-file`

**115. `_ask_line()`**

- Dipanggil pada: `src/reposkel/ui.py:316`
- Pemanggil terdekat: `_choose_numbered()` (perkiraan: `src/reposkel/ui.py:310`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/ui.py:273` — `def _ask_line(prompt: str) -> str`
- Tingkat kecocokan: `same-file`

**116. `_require_terminal()`**

- Dipanggil pada: `src/reposkel/ui.py:330`
- Pemanggil terdekat: `ask_choice()` (perkiraan: `src/reposkel/ui.py:327`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/ui.py:268` — `def _require_terminal() -> None`
- Tingkat kecocokan: `same-file`

**117. `plain_mode()`**

- Dipanggil pada: `src/reposkel/ui.py:333`
- Pemanggil terdekat: `ask_choice()` (perkiraan: `src/reposkel/ui.py:327`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/ui.py:27` — `def plain_mode() -> bool`
- Tingkat kecocokan: `same-file`

**118. `_choose_numbered()`**

- Dipanggil pada: `src/reposkel/ui.py:334`
- Pemanggil terdekat: `ask_choice()` (perkiraan: `src/reposkel/ui.py:327`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/ui.py:310` — `def _choose_numbered(question: str, options: Sequence[Option], default: str | None) -> str`
- Tingkat kecocokan: `same-file`

**119. `_enable_windows_vt()`**

- Dipanggil pada: `src/reposkel/ui.py:340`
- Pemanggil terdekat: `ask_choice()` (perkiraan: `src/reposkel/ui.py:327`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/ui.py:53` — `def _enable_windows_vt() -> None`
- Tingkat kecocokan: `same-file`

**120. `style()`**

- Dipanggil pada: `src/reposkel/ui.py:350`
- Pemanggil terdekat: `ask_choice()` (perkiraan: `src/reposkel/ui.py:327`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/ui.py:95` — `def style(text: str, *names, stream: TextIO | None = None) -> str`
- Tingkat kecocokan: `same-file`

**121. `style()`**

- Dipanggil pada: `src/reposkel/ui.py:354`
- Pemanggil terdekat: `ask_choice()` (perkiraan: `src/reposkel/ui.py:327`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/ui.py:95` — `def style(text: str, *names, stream: TextIO | None = None) -> str`
- Tingkat kecocokan: `same-file`

**122. `style()`**

- Dipanggil pada: `src/reposkel/ui.py:359`
- Pemanggil terdekat: `ask_choice()` (perkiraan: `src/reposkel/ui.py:327`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/ui.py:95` — `def style(text: str, *names, stream: TextIO | None = None) -> str`
- Tingkat kecocokan: `same-file`

**123. `read_key()`**

- Dipanggil pada: `src/reposkel/ui.py:365`
- Pemanggil terdekat: `ask_choice()` (perkiraan: `src/reposkel/ui.py:327`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/ui.py:230` — `def read_key() -> str`
- Tingkat kecocokan: `same-file`

**124. `style()`**

- Dipanggil pada: `src/reposkel/ui.py:384`
- Pemanggil terdekat: `ask_choice()` (perkiraan: `src/reposkel/ui.py:327`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/ui.py:95` — `def style(text: str, *names, stream: TextIO | None = None) -> str`
- Tingkat kecocokan: `same-file`

**125. `style()`**

- Dipanggil pada: `src/reposkel/ui.py:394`
- Pemanggil terdekat: `print_table()` (perkiraan: `src/reposkel/ui.py:392`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/ui.py:95` — `def style(text: str, *names, stream: TextIO | None = None) -> str`
- Tingkat kecocokan: `same-file`

**126. `style()`**

- Dipanggil pada: `src/reposkel/ui.py:397`
- Pemanggil terdekat: `print_table()` (perkiraan: `src/reposkel/ui.py:392`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/ui.py:95` — `def style(text: str, *names, stream: TextIO | None = None) -> str`
- Tingkat kecocokan: `same-file`

---

### `tests/conftest.py`

**127. `update()`**

- Dipanggil pada: `tests/conftest.py:16`
- Pemanggil terdekat: `_make()` (perkiraan: `tests/conftest.py:8`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/ui.py:145` — `def update(label: str) -> None`
  - `src/reposkel/ui.py:180` — `def update(current: int, detail: str = '') -> None`
- Tingkat kecocokan: `name-match`

**128. `create()`**

- Dipanggil pada: `tests/conftest.py:18`
- Pemanggil terdekat: `_make()` (perkiraan: `tests/conftest.py:8`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/scaffold.py:191` — `def create(project: Project, target: Path, *, force: bool = False, dry_run: bool = False, on_progress: Callable[[int, int, str], None] | None = None) -> Result`
- Tingkat kecocokan: `name-match`

---

### `tests/test_checks.py`

**129. `make_project()`**

- Dipanggil pada: `tests/test_checks.py:10`
- Pemanggil terdekat: `test_fresh_skeleton_fails_on_markers()` (perkiraan: `tests/test_checks.py:9`)
- Lokasi deklarasi yang cocok:
  - `tests/conftest.py:7` — `@pytest.fixture def make_project(tmp_path)`
- Tingkat kecocokan: `name-match`

**130. `run_checks()`**

- Dipanggil pada: `tests/test_checks.py:10`
- Pemanggil terdekat: `test_fresh_skeleton_fails_on_markers()` (perkiraan: `tests/test_checks.py:9`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/checks.py:57` — `def run_checks(root: Path) -> list[Finding]`
- Tingkat kecocokan: `name-match`

**131. `codes()`**

- Dipanggil pada: `tests/test_checks.py:11`
- Pemanggil terdekat: `test_fresh_skeleton_fails_on_markers()` (perkiraan: `tests/test_checks.py:9`)
- Lokasi deklarasi yang cocok:
  - `tests/test_checks.py:5` — `def codes(findings)`
- Tingkat kecocokan: `same-file`

**132. `has_errors()`**

- Dipanggil pada: `tests/test_checks.py:12`
- Pemanggil terdekat: `test_fresh_skeleton_fails_on_markers()` (perkiraan: `tests/test_checks.py:9`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/checks.py:107` — `def has_errors(findings: list[Finding]) -> bool`
- Tingkat kecocokan: `name-match`

**133. `has_errors()`**

- Dipanggil pada: `tests/test_checks.py:19`
- Pemanggil terdekat: `test_clean_project_passes()` (perkiraan: `tests/test_checks.py:15`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/checks.py:107` — `def has_errors(findings: list[Finding]) -> bool`
- Tingkat kecocokan: `name-match`

**134. `run_checks()`**

- Dipanggil pada: `tests/test_checks.py:19`
- Pemanggil terdekat: `test_clean_project_passes()` (perkiraan: `tests/test_checks.py:15`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/checks.py:57` — `def run_checks(root: Path) -> list[Finding]`
- Tingkat kecocokan: `name-match`

**135. `run_checks()`**

- Dipanggil pada: `tests/test_checks.py:28`
- Pemanggil terdekat: `test_detects_secrets_without_echoing_them()` (perkiraan: `tests/test_checks.py:22`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/checks.py:57` — `def run_checks(root: Path) -> list[Finding]`
- Tingkat kecocokan: `name-match`

**136. `codes()`**

- Dipanggil pada: `tests/test_checks.py:29`
- Pemanggil terdekat: `test_detects_secrets_without_echoing_them()` (perkiraan: `tests/test_checks.py:22`)
- Lokasi deklarasi yang cocok:
  - `tests/test_checks.py:5` — `def codes(findings)`
- Tingkat kecocokan: `same-file`

**137. `format()`**

- Dipanggil pada: `tests/test_checks.py:30`
- Pemanggil terdekat: `test_detects_secrets_without_echoing_them()` (perkiraan: `tests/test_checks.py:22`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/checks.py:52` — `def format() -> str`
- Tingkat kecocokan: `name-match`

**138. `run_checks()`**

- Dipanggil pada: `tests/test_checks.py:35`
- Pemanggil terdekat: `test_forbidden_files_and_missing_essentials()` (perkiraan: `tests/test_checks.py:33`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/checks.py:57` — `def run_checks(root: Path) -> list[Finding]`
- Tingkat kecocokan: `name-match`

**139. `codes()`**

- Dipanggil pada: `tests/test_checks.py:36`
- Pemanggil terdekat: `test_forbidden_files_and_missing_essentials()` (perkiraan: `tests/test_checks.py:33`)
- Lokasi deklarasi yang cocok:
  - `tests/test_checks.py:5` — `def codes(findings)`
- Tingkat kecocokan: `same-file`

**140. `codes()`**

- Dipanggil pada: `tests/test_checks.py:41`
- Pemanggil terdekat: `test_gradle_project_needs_wrapper()` (perkiraan: `tests/test_checks.py:39`)
- Lokasi deklarasi yang cocok:
  - `tests/test_checks.py:5` — `def codes(findings)`
- Tingkat kecocokan: `same-file`

**141. `run_checks()`**

- Dipanggil pada: `tests/test_checks.py:41`
- Pemanggil terdekat: `test_gradle_project_needs_wrapper()` (perkiraan: `tests/test_checks.py:39`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/checks.py:57` — `def run_checks(root: Path) -> list[Finding]`
- Tingkat kecocokan: `name-match`

**142. `collect()`**

- Dipanggil pada: `tests/test_checks.py:49`
- Pemanggil terdekat: `test_ignore_file_skips_marker_scan()` (perkiraan: `tests/test_checks.py:44`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/tasks.py:36` — `def collect(root: Path) -> list[Task]`
- Tingkat kecocokan: `name-match`

**143. `find_in_text()`**

- Dipanggil pada: `tests/test_checks.py:56`
- Pemanggil terdekat: `test_marker_forms()` (perkiraan: `tests/test_checks.py:52`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/tasks.py:27` — `def find_in_text(path: str, text: str) -> list[Task]`
- Tingkat kecocokan: `name-match`

**144. `has_errors()`**

- Dipanggil pada: `tests/test_checks.py:65`
- Pemanggil terdekat: `test_walk_skips_egg_info()` (perkiraan: `tests/test_checks.py:60`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/checks.py:107` — `def has_errors(findings: list[Finding]) -> bool`
- Tingkat kecocokan: `name-match`

**145. `run_checks()`**

- Dipanggil pada: `tests/test_checks.py:65`
- Pemanggil terdekat: `test_walk_skips_egg_info()` (perkiraan: `tests/test_checks.py:60`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/checks.py:57` — `def run_checks(root: Path) -> list[Finding]`
- Tingkat kecocokan: `name-match`

---

### `tests/test_cli.py`

**146. `main()`**

- Dipanggil pada: `tests/test_cli.py:9`
- Pemanggil terdekat: `_init()` (perkiraan: `tests/test_cli.py:8`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/cli.py:371` — `def main(argv: list[str] | None = None) -> int`
- Tingkat kecocokan: `name-match`

**147. `_init()`**

- Dipanggil pada: `tests/test_cli.py:15`
- Pemanggil terdekat: `test_init_then_todo_json_check_and_finish_block()` (perkiraan: `tests/test_cli.py:13`)
- Lokasi deklarasi yang cocok:
  - `tests/test_cli.py:8` — `def _init(target)`
- Tingkat kecocokan: `same-file`

**148. `main()`**

- Dipanggil pada: `tests/test_cli.py:17`
- Pemanggil terdekat: `test_init_then_todo_json_check_and_finish_block()` (perkiraan: `tests/test_cli.py:13`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/cli.py:371` — `def main(argv: list[str] | None = None) -> int`
- Tingkat kecocokan: `name-match`

**149. `main()`**

- Dipanggil pada: `tests/test_cli.py:20`
- Pemanggil terdekat: `test_init_then_todo_json_check_and_finish_block()` (perkiraan: `tests/test_cli.py:13`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/cli.py:371` — `def main(argv: list[str] | None = None) -> int`
- Tingkat kecocokan: `name-match`

**150. `main()`**

- Dipanggil pada: `tests/test_cli.py:21`
- Pemanggil terdekat: `test_init_then_todo_json_check_and_finish_block()` (perkiraan: `tests/test_cli.py:13`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/cli.py:371` — `def main(argv: list[str] | None = None) -> int`
- Tingkat kecocokan: `name-match`

**151. `_init()`**

- Dipanggil pada: `tests/test_cli.py:27`
- Pemanggil terdekat: `test_finish_succeeds_once_markers_are_resolved()` (perkiraan: `tests/test_cli.py:25`)
- Lokasi deklarasi yang cocok:
  - `tests/test_cli.py:8` — `def _init(target)`
- Tingkat kecocokan: `same-file`

**152. `read_text()`**

- Dipanggil pada: `tests/test_cli.py:30`
- Pemanggil terdekat: `test_finish_succeeds_once_markers_are_resolved()` (perkiraan: `tests/test_cli.py:25`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/fsutil.py:56` — `def read_text(path: Path) -> str | None`
- Tingkat kecocokan: `name-match`

**153. `main()`**

- Dipanggil pada: `tests/test_cli.py:33`
- Pemanggil terdekat: `test_finish_succeeds_once_markers_are_resolved()` (perkiraan: `tests/test_cli.py:25`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/cli.py:371` — `def main(argv: list[str] | None = None) -> int`
- Tingkat kecocokan: `name-match`

**154. `main()`**

- Dipanggil pada: `tests/test_cli.py:35`
- Pemanggil terdekat: `test_finish_succeeds_once_markers_are_resolved()` (perkiraan: `tests/test_cli.py:25`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/cli.py:371` — `def main(argv: list[str] | None = None) -> int`
- Tingkat kecocokan: `name-match`

**155. `main()`**

- Dipanggil pada: `tests/test_cli.py:39`
- Pemanggil terdekat: `test_init_errors_return_2()` (perkiraan: `tests/test_cli.py:38`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/cli.py:371` — `def main(argv: list[str] | None = None) -> int`
- Tingkat kecocokan: `name-match`

**156. `main()`**

- Dipanggil pada: `tests/test_cli.py:44`
- Pemanggil terdekat: `test_list()` (perkiraan: `tests/test_cli.py:43`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/cli.py:371` — `def main(argv: list[str] | None = None) -> int`
- Tingkat kecocokan: `name-match`

**157. `main()`**

- Dipanggil pada: `tests/test_cli.py:51`
- Pemanggil terdekat: `test_init_branch_and_no_ci()` (perkiraan: `tests/test_cli.py:49`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/cli.py:371` — `def main(argv: list[str] | None = None) -> int`
- Tingkat kecocokan: `name-match`

**158. `read_text()`**

- Dipanggil pada: `tests/test_cli.py:54`
- Pemanggil terdekat: `test_init_branch_and_no_ci()` (perkiraan: `tests/test_cli.py:49`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/fsutil.py:56` — `def read_text(path: Path) -> str | None`
- Tingkat kecocokan: `name-match`

**159. `main()`**

- Dipanggil pada: `tests/test_cli.py:58`
- Pemanggil terdekat: `test_init_rejects_bad_branch()` (perkiraan: `tests/test_cli.py:57`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/cli.py:371` — `def main(argv: list[str] | None = None) -> int`
- Tingkat kecocokan: `name-match`

**160. `main()`**

- Dipanggil pada: `tests/test_cli.py:64`
- Pemanggil terdekat: `test_check_json_and_strict()` (perkiraan: `tests/test_cli.py:62`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/cli.py:371` — `def main(argv: list[str] | None = None) -> int`
- Tingkat kecocokan: `name-match`

**161. `read_text()`**

- Dipanggil pada: `tests/test_cli.py:67`
- Pemanggil terdekat: `test_check_json_and_strict()` (perkiraan: `tests/test_cli.py:62`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/fsutil.py:56` — `def read_text(path: Path) -> str | None`
- Tingkat kecocokan: `name-match`

**162. `main()`**

- Dipanggil pada: `tests/test_cli.py:70`
- Pemanggil terdekat: `test_check_json_and_strict()` (perkiraan: `tests/test_cli.py:62`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/cli.py:371` — `def main(argv: list[str] | None = None) -> int`
- Tingkat kecocokan: `name-match`

**163. `main()`**

- Dipanggil pada: `tests/test_cli.py:71`
- Pemanggil terdekat: `test_check_json_and_strict()` (perkiraan: `tests/test_cli.py:62`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/cli.py:371` — `def main(argv: list[str] | None = None) -> int`
- Tingkat kecocokan: `name-match`

**164. `main()`**

- Dipanggil pada: `tests/test_cli.py:73`
- Pemanggil terdekat: `test_check_json_and_strict()` (perkiraan: `tests/test_cli.py:62`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/cli.py:371` — `def main(argv: list[str] | None = None) -> int`
- Tingkat kecocokan: `name-match`

**165. `main()`**

- Dipanggil pada: `tests/test_cli.py:80`
- Pemanggil terdekat: `test_init_year_option()` (perkiraan: `tests/test_cli.py:78`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/cli.py:371` — `def main(argv: list[str] | None = None) -> int`
- Tingkat kecocokan: `name-match`

**166. `read_text()`**

- Dipanggil pada: `tests/test_cli.py:81`
- Pemanggil terdekat: `test_init_year_option()` (perkiraan: `tests/test_cli.py:78`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/fsutil.py:56` — `def read_text(path: Path) -> str | None`
- Tingkat kecocokan: `name-match`

**167. `main()`**

- Dipanggil pada: `tests/test_cli.py:82`
- Pemanggil terdekat: `test_init_year_option()` (perkiraan: `tests/test_cli.py:78`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/cli.py:371` — `def main(argv: list[str] | None = None) -> int`
- Tingkat kecocokan: `name-match`

**168. `main()`**

- Dipanggil pada: `tests/test_cli.py:89`
- Pemanggil terdekat: `_make()` (perkiraan: `tests/test_cli.py:87`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/cli.py:371` — `def main(argv: list[str] | None = None) -> int`
- Tingkat kecocokan: `name-match`

**169. `_make()`**

- Dipanggil pada: `tests/test_cli.py:97`
- Pemanggil terdekat: `test_env_supplies_defaults()` (perkiraan: `tests/test_cli.py:93`)
- Lokasi deklarasi yang cocok:
  - `tests/test_cli.py:87` — `def _make(tmp_path, *extra, name = 'Proj')`
- Tingkat kecocokan: `same-file`

**170. `read_text()`**

- Dipanggil pada: `tests/test_cli.py:99`
- Pemanggil terdekat: `test_env_supplies_defaults()` (perkiraan: `tests/test_cli.py:93`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/fsutil.py:56` — `def read_text(path: Path) -> str | None`
- Tingkat kecocokan: `name-match`

**171. `read_text()`**

- Dipanggil pada: `tests/test_cli.py:101`
- Pemanggil terdekat: `test_env_supplies_defaults()` (perkiraan: `tests/test_cli.py:93`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/fsutil.py:56` — `def read_text(path: Path) -> str | None`
- Tingkat kecocokan: `name-match`

**172. `_make()`**

- Dipanggil pada: `tests/test_cli.py:106`
- Pemanggil terdekat: `test_flag_beats_env()` (perkiraan: `tests/test_cli.py:104`)
- Lokasi deklarasi yang cocok:
  - `tests/test_cli.py:87` — `def _make(tmp_path, *extra, name = 'Proj')`
- Tingkat kecocokan: `same-file`

**173. `read_text()`**

- Dipanggil pada: `tests/test_cli.py:107`
- Pemanggil terdekat: `test_flag_beats_env()` (perkiraan: `tests/test_cli.py:104`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/fsutil.py:56` — `def read_text(path: Path) -> str | None`
- Tingkat kecocokan: `name-match`

**174. `main()`**

- Dipanggil pada: `tests/test_cli.py:114`
- Pemanggil terdekat: `test_env_author_and_owner_fill_markers()` (perkiraan: `tests/test_cli.py:110`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/cli.py:371` — `def main(argv: list[str] | None = None) -> int`
- Tingkat kecocokan: `name-match`

**175. `read_text()`**

- Dipanggil pada: `tests/test_cli.py:115`
- Pemanggil terdekat: `test_env_author_and_owner_fill_markers()` (perkiraan: `tests/test_cli.py:110`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/fsutil.py:56` — `def read_text(path: Path) -> str | None`
- Tingkat kecocokan: `name-match`

**176. `read_text()`**

- Dipanggil pada: `tests/test_cli.py:116`
- Pemanggil terdekat: `test_env_author_and_owner_fill_markers()` (perkiraan: `tests/test_cli.py:110`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/fsutil.py:56` — `def read_text(path: Path) -> str | None`
- Tingkat kecocokan: `name-match`

**177. `_make()`**

- Dipanggil pada: `tests/test_cli.py:121`
- Pemanggil terdekat: `test_env_ci_off_and_flag_turns_it_on()` (perkiraan: `tests/test_cli.py:119`)
- Lokasi deklarasi yang cocok:
  - `tests/test_cli.py:87` — `def _make(tmp_path, *extra, name = 'Proj')`
- Tingkat kecocokan: `same-file`

**178. `_make()`**

- Dipanggil pada: `tests/test_cli.py:123`
- Pemanggil terdekat: `test_env_ci_off_and_flag_turns_it_on()` (perkiraan: `tests/test_cli.py:119`)
- Lokasi deklarasi yang cocok:
  - `tests/test_cli.py:87` — `def _make(tmp_path, *extra, name = 'Proj')`
- Tingkat kecocokan: `same-file`

**179. `main()`**

- Dipanggil pada: `tests/test_cli.py:129`
- Pemanggil terdekat: `test_env_dir_is_the_parent_folder()` (perkiraan: `tests/test_cli.py:127`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/cli.py:371` — `def main(argv: list[str] | None = None) -> int`
- Tingkat kecocokan: `name-match`

**180. `_make()`**

- Dipanggil pada: `tests/test_cli.py:135`
- Pemanggil terdekat: `test_package_prefix_builds_the_application_id()` (perkiraan: `tests/test_cli.py:133`)
- Lokasi deklarasi yang cocok:
  - `tests/test_cli.py:87` — `def _make(tmp_path, *extra, name = 'Proj')`
- Tingkat kecocokan: `same-file`

**181. `_make()`**

- Dipanggil pada: `tests/test_cli.py:138`
- Pemanggil terdekat: `test_package_prefix_builds_the_application_id()` (perkiraan: `tests/test_cli.py:133`)
- Lokasi deklarasi yang cocok:
  - `tests/test_cli.py:87` — `def _make(tmp_path, *extra, name = 'Proj')`
- Tingkat kecocokan: `same-file`

**182. `main()`**

- Dipanggil pada: `tests/test_cli.py:144`
- Pemanggil terdekat: `test_bad_env_value_is_reported_with_its_name()` (perkiraan: `tests/test_cli.py:142`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/cli.py:371` — `def main(argv: list[str] | None = None) -> int`
- Tingkat kecocokan: `name-match`

**183. `_make()`**

- Dipanggil pada: `tests/test_cli.py:150`
- Pemanggil terdekat: `test_git_flag_and_env()` (perkiraan: `tests/test_cli.py:148`)
- Lokasi deklarasi yang cocok:
  - `tests/test_cli.py:87` — `def _make(tmp_path, *extra, name = 'Proj')`
- Tingkat kecocokan: `same-file`

**184. `_make()`**

- Dipanggil pada: `tests/test_cli.py:152`
- Pemanggil terdekat: `test_git_flag_and_env()` (perkiraan: `tests/test_cli.py:148`)
- Lokasi deklarasi yang cocok:
  - `tests/test_cli.py:87` — `def _make(tmp_path, *extra, name = 'Proj')`
- Tingkat kecocokan: `same-file`

**185. `main()`**

- Dipanggil pada: `tests/test_cli.py:158`
- Pemanggil terdekat: `test_env_command_lists_variables()` (perkiraan: `tests/test_cli.py:156`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/cli.py:371` — `def main(argv: list[str] | None = None) -> int`
- Tingkat kecocokan: `name-match`

**186. `main()`**

- Dipanggil pada: `tests/test_cli.py:161`
- Pemanggil terdekat: `test_env_command_lists_variables()` (perkiraan: `tests/test_cli.py:156`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/cli.py:371` — `def main(argv: list[str] | None = None) -> int`
- Tingkat kecocokan: `name-match`

**187. `main()`**

- Dipanggil pada: `tests/test_cli.py:167`
- Pemanggil terdekat: `test_env_command_flags_a_bad_value()` (perkiraan: `tests/test_cli.py:165`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/cli.py:371` — `def main(argv: list[str] | None = None) -> int`
- Tingkat kecocokan: `name-match`

**188. `main()`**

- Dipanggil pada: `tests/test_cli.py:189`
- Pemanggil terdekat: `test_init_without_name_needs_a_terminal()` (perkiraan: `tests/test_cli.py:188`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/cli.py:371` — `def main(argv: list[str] | None = None) -> int`
- Tingkat kecocokan: `name-match`

**189. `terminal()`**

- Dipanggil pada: `tests/test_cli.py:194`
- Pemanggil terdekat: `test_yes_flag_never_asks()` (perkiraan: `tests/test_cli.py:193`)
- Lokasi deklarasi yang cocok:
  - `tests/test_cli.py:174` — `@pytest.fixture def terminal(monkeypatch)`
- Tingkat kecocokan: `same-file`

**190. `main()`**

- Dipanggil pada: `tests/test_cli.py:195`
- Pemanggil terdekat: `test_yes_flag_never_asks()` (perkiraan: `tests/test_cli.py:193`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/cli.py:371` — `def main(argv: list[str] | None = None) -> int`
- Tingkat kecocokan: `name-match`

**191. `terminal()`**

- Dipanggil pada: `tests/test_cli.py:202`
- Pemanggil terdekat: `test_guided_setup_asks_only_what_is_missing()` (perkiraan: `tests/test_cli.py:199`)
- Lokasi deklarasi yang cocok:
  - `tests/test_cli.py:174` — `@pytest.fixture def terminal(monkeypatch)`
- Tingkat kecocokan: `same-file`

**192. `main()`**

- Dipanggil pada: `tests/test_cli.py:204`
- Pemanggil terdekat: `test_guided_setup_asks_only_what_is_missing()` (perkiraan: `tests/test_cli.py:199`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/cli.py:371` — `def main(argv: list[str] | None = None) -> int`
- Tingkat kecocokan: `name-match`

**193. `read_text()`**

- Dipanggil pada: `tests/test_cli.py:206`
- Pemanggil terdekat: `test_guided_setup_asks_only_what_is_missing()` (perkiraan: `tests/test_cli.py:199`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/fsutil.py:56` — `def read_text(path: Path) -> str | None`
- Tingkat kecocokan: `name-match`

**194. `terminal()`**

- Dipanggil pada: `tests/test_cli.py:216`
- Pemanggil terdekat: `test_guided_setup_can_be_declined()` (perkiraan: `tests/test_cli.py:210`)
- Lokasi deklarasi yang cocok:
  - `tests/test_cli.py:174` — `@pytest.fixture def terminal(monkeypatch)`
- Tingkat kecocokan: `same-file`

**195. `main()`**

- Dipanggil pada: `tests/test_cli.py:218`
- Pemanggil terdekat: `test_guided_setup_can_be_declined()` (perkiraan: `tests/test_cli.py:210`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/cli.py:371` — `def main(argv: list[str] | None = None) -> int`
- Tingkat kecocokan: `name-match`

**196. `terminal()`**

- Dipanggil pada: `tests/test_cli.py:228`
- Pemanggil terdekat: `test_interactive_flag_asks_everything_with_defaults()` (perkiraan: `tests/test_cli.py:222`)
- Lokasi deklarasi yang cocok:
  - `tests/test_cli.py:174` — `@pytest.fixture def terminal(monkeypatch)`
- Tingkat kecocokan: `same-file`

**197. `main()`**

- Dipanggil pada: `tests/test_cli.py:233`
- Pemanggil terdekat: `test_interactive_flag_asks_everything_with_defaults()` (perkiraan: `tests/test_cli.py:222`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/cli.py:371` — `def main(argv: list[str] | None = None) -> int`
- Tingkat kecocokan: `name-match`

**198. `read_text()`**

- Dipanggil pada: `tests/test_cli.py:235`
- Pemanggil terdekat: `test_interactive_flag_asks_everything_with_defaults()` (perkiraan: `tests/test_cli.py:222`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/fsutil.py:56` — `def read_text(path: Path) -> str | None`
- Tingkat kecocokan: `name-match`

**199. `terminal()`**

- Dipanggil pada: `tests/test_cli.py:240`
- Pemanggil terdekat: `test_cancelling_a_menu_returns_130()` (perkiraan: `tests/test_cli.py:239`)
- Lokasi deklarasi yang cocok:
  - `tests/test_cli.py:174` — `@pytest.fixture def terminal(monkeypatch)`
- Tingkat kecocokan: `same-file`

**200. `main()`**

- Dipanggil pada: `tests/test_cli.py:241`
- Pemanggil terdekat: `test_cancelling_a_menu_returns_130()` (perkiraan: `tests/test_cli.py:239`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/cli.py:371` — `def main(argv: list[str] | None = None) -> int`
- Tingkat kecocokan: `name-match`

**201. `main()`**

- Dipanggil pada: `tests/test_cli.py:246`
- Pemanggil terdekat: `test_interactive_flag_without_terminal_errors()` (perkiraan: `tests/test_cli.py:245`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/cli.py:371` — `def main(argv: list[str] | None = None) -> int`
- Tingkat kecocokan: `name-match`

---

### `tests/test_config.py`

**202. `load()`**

- Dipanggil pada: `tests/test_config.py:7`
- Pemanggil terdekat: `test_empty_environment_gives_no_defaults()` (perkiraan: `tests/test_config.py:6`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/config.py:78` — `def load(environ: Mapping[str, str] | None = None) -> EnvDefaults`
- Tingkat kecocokan: `name-match`

**203. `load()`**

- Dipanggil pada: `tests/test_config.py:11`
- Pemanggil terdekat: `test_blank_values_count_as_unset()` (perkiraan: `tests/test_config.py:10`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/config.py:78` — `def load(environ: Mapping[str, str] | None = None) -> EnvDefaults`
- Tingkat kecocokan: `name-match`

**204. `load()`**

- Dipanggil pada: `tests/test_config.py:15`
- Pemanggil terdekat: `test_valid_values_are_parsed()` (perkiraan: `tests/test_config.py:14`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/config.py:78` — `def load(environ: Mapping[str, str] | None = None) -> EnvDefaults`
- Tingkat kecocokan: `name-match`

**205. `load()`**

- Dipanggil pada: `tests/test_config.py:39`
- Pemanggil terdekat: `test_directory_expands_home()` (perkiraan: `tests/test_config.py:36`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/config.py:78` — `def load(environ: Mapping[str, str] | None = None) -> EnvDefaults`
- Tingkat kecocokan: `name-match`

**206. `load()`**

- Dipanggil pada: `tests/test_config.py:57`
- Pemanggil terdekat: `test_bad_values_name_the_variable()` (perkiraan: `tests/test_config.py:55`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/config.py:78` — `def load(environ: Mapping[str, str] | None = None) -> EnvDefaults`
- Tingkat kecocokan: `name-match`

**207. `load()`**

- Dipanggil pada: `tests/test_config.py:64`
- Pemanggil terdekat: `test_bad_directory_is_a_file()` (perkiraan: `tests/test_config.py:60`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/config.py:78` — `def load(environ: Mapping[str, str] | None = None) -> EnvDefaults`
- Tingkat kecocokan: `name-match`

**208. `parse_bool()`**

- Dipanggil pada: `tests/test_config.py:69`
- Pemanggil terdekat: `test_truthy_spellings()` (perkiraan: `tests/test_config.py:68`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/config.py:63` — `def parse_bool(name: str, raw: str) -> bool`
- Tingkat kecocokan: `name-match`

**209. `example_script()`**

- Dipanggil pada: `tests/test_config.py:73`
- Pemanggil terdekat: `test_example_script_lists_every_variable()` (perkiraan: `tests/test_config.py:72`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/config.py:122` — `def example_script() -> str`
- Tingkat kecocokan: `name-match`

**210. `load()`**

- Dipanggil pada: `tests/test_config.py:80`
- Pemanggil terdekat: `test_every_documented_example_is_accepted_and_has_an_effect()` (perkiraan: `tests/test_config.py:79`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/config.py:78` — `def load(environ: Mapping[str, str] | None = None) -> EnvDefaults`
- Tingkat kecocokan: `name-match`

**211. `plain_requested()`**

- Dipanggil pada: `tests/test_config.py:84`
- Pemanggil terdekat: `test_plain_switch()` (perkiraan: `tests/test_config.py:83`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/config.py:116` — `def plain_requested(environ: Mapping[str, str] | None = None) -> bool`
- Tingkat kecocokan: `name-match`

**212. `plain_requested()`**

- Dipanggil pada: `tests/test_config.py:85`
- Pemanggil terdekat: `test_plain_switch()` (perkiraan: `tests/test_config.py:83`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/config.py:116` — `def plain_requested(environ: Mapping[str, str] | None = None) -> bool`
- Tingkat kecocokan: `name-match`

**213. `plain_requested()`**

- Dipanggil pada: `tests/test_config.py:86`
- Pemanggil terdekat: `test_plain_switch()` (perkiraan: `tests/test_config.py:83`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/config.py:116` — `def plain_requested(environ: Mapping[str, str] | None = None) -> bool`
- Tingkat kecocokan: `name-match`

---

### `tests/test_licenses.py`

**214. `render_license()`**

- Dipanggil pada: `tests/test_licenses.py:13`
- Pemanggil terdekat: `test_license_renders()` (perkiraan: `tests/test_licenses.py:12`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/licenses.py:221` — `def render_license(spdx_id: str, year: int, author: str) -> str`
- Tingkat kecocokan: `name-match`

**215. `render_license()`**

- Dipanggil pada: `tests/test_licenses.py:19`
- Pemanggil terdekat: `test_short_licenses_carry_copyright_line()` (perkiraan: `tests/test_licenses.py:18`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/licenses.py:221` — `def render_license(spdx_id: str, year: int, author: str) -> str`
- Tingkat kecocokan: `name-match`

**216. `render_license()`**

- Dipanggil pada: `tests/test_licenses.py:36`
- Pemanggil terdekat: `test_canonical_texts_are_verbatim()` (perkiraan: `tests/test_licenses.py:35`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/licenses.py:221` — `def render_license(spdx_id: str, year: int, author: str) -> str`
- Tingkat kecocokan: `name-match`

**217. `render_license()`**

- Dipanggil pada: `tests/test_licenses.py:41`
- Pemanggil terdekat: `test_new_short_licenses_carry_copyright_line()` (perkiraan: `tests/test_licenses.py:40`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/licenses.py:221` — `def render_license(spdx_id: str, year: int, author: str) -> str`
- Tingkat kecocokan: `name-match`

**218. `create()`**

- Dipanggil pada: `tests/test_licenses.py:45`
- Pemanggil terdekat: `test_license_flows_into_project()` (perkiraan: `tests/test_licenses.py:44`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/scaffold.py:191` — `def create(project: Project, target: Path, *, force: bool = False, dry_run: bool = False, on_progress: Callable[[int, int, str], None] | None = None) -> Result`
- Tingkat kecocokan: `name-match`

**219. `read_text()`**

- Dipanggil pada: `tests/test_licenses.py:46`
- Pemanggil terdekat: `test_license_flows_into_project()` (perkiraan: `tests/test_licenses.py:44`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/fsutil.py:56` — `def read_text(path: Path) -> str | None`
- Tingkat kecocokan: `name-match`

**220. `read_text()`**

- Dipanggil pada: `tests/test_licenses.py:47`
- Pemanggil terdekat: `test_license_flows_into_project()` (perkiraan: `tests/test_licenses.py:44`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/fsutil.py:56` — `def read_text(path: Path) -> str | None`
- Tingkat kecocokan: `name-match`

**221. `read_text()`**

- Dipanggil pada: `tests/test_licenses.py:48`
- Pemanggil terdekat: `test_license_flows_into_project()` (perkiraan: `tests/test_licenses.py:44`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/fsutil.py:56` — `def read_text(path: Path) -> str | None`
- Tingkat kecocokan: `name-match`

---

### `tests/test_render.py`

**222. `render()`**

- Dipanggil pada: `tests/test_render.py:7`
- Pemanggil terdekat: `test_render_replaces_variables()` (perkiraan: `tests/test_render.py:6`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/render.py:19` — `def render(text: str, context: Mapping[str, str]) -> str`
- Tingkat kecocokan: `name-match`

**223. `render()`**

- Dipanggil pada: `tests/test_render.py:12`
- Pemanggil terdekat: `test_render_leaves_github_expressions_alone()` (perkiraan: `tests/test_render.py:10`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/render.py:19` — `def render(text: str, context: Mapping[str, str]) -> str`
- Tingkat kecocokan: `name-match`

**224. `render()`**

- Dipanggil pada: `tests/test_render.py:17`
- Pemanggil terdekat: `test_render_unknown_variable_raises()` (perkiraan: `tests/test_render.py:15`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/render.py:19` — `def render(text: str, context: Mapping[str, str]) -> str`
- Tingkat kecocokan: `name-match`

**225. `render_path()`**

- Dipanggil pada: `tests/test_render.py:22`
- Pemanggil terdekat: `test_render_path_dotfiles_and_variables()` (perkiraan: `tests/test_render.py:20`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/render.py:29` — `def render_path(template_path: str, context: Mapping[str, str]) -> str`
- Tingkat kecocokan: `name-match`

**226. `render_path()`**

- Dipanggil pada: `tests/test_render.py:23`
- Pemanggil terdekat: `test_render_path_dotfiles_and_variables()` (perkiraan: `tests/test_render.py:20`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/render.py:29` — `def render_path(template_path: str, context: Mapping[str, str]) -> str`
- Tingkat kecocokan: `name-match`

**227. `render_path()`**

- Dipanggil pada: `tests/test_render.py:24`
- Pemanggil terdekat: `test_render_path_dotfiles_and_variables()` (perkiraan: `tests/test_render.py:20`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/render.py:29` — `def render_path(template_path: str, context: Mapping[str, str]) -> str`
- Tingkat kecocokan: `name-match`

---

### `tests/test_scaffold.py`

**228. `slugify()`**

- Dipanggil pada: `tests/test_scaffold.py:20`
- Pemanggil terdekat: `test_slug_and_package()` (perkiraan: `tests/test_scaffold.py:19`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/scaffold.py:71` — `def slugify(text: str) -> str`
- Tingkat kecocokan: `name-match`

**229. `to_package()`**

- Dipanggil pada: `tests/test_scaffold.py:21`
- Pemanggil terdekat: `test_slug_and_package()` (perkiraan: `tests/test_scaffold.py:19`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/scaffold.py:81` — `def to_package(text: str) -> str`
- Tingkat kecocokan: `name-match`

**230. `to_package()`**

- Dipanggil pada: `tests/test_scaffold.py:22`
- Pemanggil terdekat: `test_slug_and_package()` (perkiraan: `tests/test_scaffold.py:19`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/scaffold.py:81` — `def to_package(text: str) -> str`
- Tingkat kecocokan: `name-match`

**231. `make_project()`**

- Dipanggil pada: `tests/test_scaffold.py:38`
- Pemanggil terdekat: `test_every_type_has_the_professional_core()` (perkiraan: `tests/test_scaffold.py:37`)
- Lokasi deklarasi yang cocok:
  - `tests/conftest.py:7` — `@pytest.fixture def make_project(tmp_path)`
- Tingkat kecocokan: `name-match`

**232. `collect()`**

- Dipanggil pada: `tests/test_scaffold.py:47`
- Pemanggil terdekat: `test_every_type_has_the_professional_core()` (perkiraan: `tests/test_scaffold.py:37`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/tasks.py:36` — `def collect(root: Path) -> list[Task]`
- Tingkat kecocokan: `name-match`

**233. `make_project()`**

- Dipanggil pada: `tests/test_scaffold.py:51`
- Pemanggil terdekat: `test_python_layout_and_metadata()` (perkiraan: `tests/test_scaffold.py:50`)
- Lokasi deklarasi yang cocok:
  - `tests/conftest.py:7` — `@pytest.fixture def make_project(tmp_path)`
- Tingkat kecocokan: `name-match`

**234. `read_text()`**

- Dipanggil pada: `tests/test_scaffold.py:55`
- Pemanggil terdekat: `test_python_layout_and_metadata()` (perkiraan: `tests/test_scaffold.py:50`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/fsutil.py:56` — `def read_text(path: Path) -> str | None`
- Tingkat kecocokan: `name-match`

**235. `make_project()`**

- Dipanggil pada: `tests/test_scaffold.py:61`
- Pemanggil terdekat: `test_android_layout()` (perkiraan: `tests/test_scaffold.py:60`)
- Lokasi deklarasi yang cocok:
  - `tests/conftest.py:7` — `@pytest.fixture def make_project(tmp_path)`
- Tingkat kecocokan: `name-match`

**236. `read_text()`**

- Dipanggil pada: `tests/test_scaffold.py:63`
- Pemanggil terdekat: `test_android_layout()` (perkiraan: `tests/test_scaffold.py:60`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/fsutil.py:56` — `def read_text(path: Path) -> str | None`
- Tingkat kecocokan: `name-match`

**237. `make_project()`**

- Dipanggil pada: `tests/test_scaffold.py:67`
- Pemanggil terdekat: `test_node_package_json_is_valid()` (perkiraan: `tests/test_scaffold.py:66`)
- Lokasi deklarasi yang cocok:
  - `tests/conftest.py:7` — `@pytest.fixture def make_project(tmp_path)`
- Tingkat kecocokan: `name-match`

**238. `read_text()`**

- Dipanggil pada: `tests/test_scaffold.py:68`
- Pemanggil terdekat: `test_node_package_json_is_valid()` (perkiraan: `tests/test_scaffold.py:66`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/fsutil.py:56` — `def read_text(path: Path) -> str | None`
- Tingkat kecocokan: `name-match`

**239. `create()`**

- Dipanggil pada: `tests/test_scaffold.py:76`
- Pemanggil terdekat: `test_refuses_non_empty_dir_and_force_never_overwrites()` (perkiraan: `tests/test_scaffold.py:72`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/scaffold.py:191` — `def create(project: Project, target: Path, *, force: bool = False, dry_run: bool = False, on_progress: Callable[[int, int, str], None] | None = None) -> Result`
- Tingkat kecocokan: `name-match`

**240. `create()`**

- Dipanggil pada: `tests/test_scaffold.py:77`
- Pemanggil terdekat: `test_refuses_non_empty_dir_and_force_never_overwrites()` (perkiraan: `tests/test_scaffold.py:72`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/scaffold.py:191` — `def create(project: Project, target: Path, *, force: bool = False, dry_run: bool = False, on_progress: Callable[[int, int, str], None] | None = None) -> Result`
- Tingkat kecocokan: `name-match`

**241. `read_text()`**

- Dipanggil pada: `tests/test_scaffold.py:79`
- Pemanggil terdekat: `test_refuses_non_empty_dir_and_force_never_overwrites()` (perkiraan: `tests/test_scaffold.py:72`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/fsutil.py:56` — `def read_text(path: Path) -> str | None`
- Tingkat kecocokan: `name-match`

**242. `create()`**

- Dipanggil pada: `tests/test_scaffold.py:84`
- Pemanggil terdekat: `test_dry_run_writes_nothing()` (perkiraan: `tests/test_scaffold.py:82`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/scaffold.py:191` — `def create(project: Project, target: Path, *, force: bool = False, dry_run: bool = False, on_progress: Callable[[int, int, str], None] | None = None) -> Result`
- Tingkat kecocokan: `name-match`

**243. `to_camel()`**

- Dipanggil pada: `tests/test_scaffold.py:89`
- Pemanggil terdekat: `test_camel_case()` (perkiraan: `tests/test_scaffold.py:88`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/scaffold.py:75` — `def to_camel(text: str) -> str`
- Tingkat kecocokan: `name-match`

**244. `to_camel()`**

- Dipanggil pada: `tests/test_scaffold.py:90`
- Pemanggil terdekat: `test_camel_case()` (perkiraan: `tests/test_scaffold.py:88`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/scaffold.py:75` — `def to_camel(text: str) -> str`
- Tingkat kecocokan: `name-match`

**245. `make_project()`**

- Dipanggil pada: `tests/test_scaffold.py:122`
- Pemanggil terdekat: `test_type_specific_file_and_no_leftover_placeholders()` (perkiraan: `tests/test_scaffold.py:119`)
- Lokasi deklarasi yang cocok:
  - `tests/conftest.py:7` — `@pytest.fixture def make_project(tmp_path)`
- Tingkat kecocokan: `name-match`

**246. `run_checks()`**

- Dipanggil pada: `tests/test_scaffold.py:128`
- Pemanggil terdekat: `test_type_specific_file_and_no_leftover_placeholders()` (perkiraan: `tests/test_scaffold.py:119`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/checks.py:57` — `def run_checks(root: Path) -> list[Finding]`
- Tingkat kecocokan: `name-match`

**247. `make_project()`**

- Dipanggil pada: `tests/test_scaffold.py:134`
- Pemanggil terdekat: `test_every_type_has_a_working_gitignore()` (perkiraan: `tests/test_scaffold.py:132`)
- Lokasi deklarasi yang cocok:
  - `tests/conftest.py:7` — `@pytest.fixture def make_project(tmp_path)`
- Tingkat kecocokan: `name-match`

**248. `read_text()`**

- Dipanggil pada: `tests/test_scaffold.py:134`
- Pemanggil terdekat: `test_every_type_has_a_working_gitignore()` (perkiraan: `tests/test_scaffold.py:132`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/fsutil.py:56` — `def read_text(path: Path) -> str | None`
- Tingkat kecocokan: `name-match`

**249. `make_project()`**

- Dipanggil pada: `tests/test_scaffold.py:147`
- Pemanggil terdekat: `test_language_overlay_applies()` (perkiraan: `tests/test_scaffold.py:146`)
- Lokasi deklarasi yang cocok:
  - `tests/conftest.py:7` — `@pytest.fixture def make_project(tmp_path)`
- Tingkat kecocokan: `name-match`

**250. `read_text()`**

- Dipanggil pada: `tests/test_scaffold.py:148`
- Pemanggil terdekat: `test_language_overlay_applies()` (perkiraan: `tests/test_scaffold.py:146`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/fsutil.py:56` — `def read_text(path: Path) -> str | None`
- Tingkat kecocokan: `name-match`

**251. `read_text()`**

- Dipanggil pada: `tests/test_scaffold.py:149`
- Pemanggil terdekat: `test_language_overlay_applies()` (perkiraan: `tests/test_scaffold.py:146`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/fsutil.py:56` — `def read_text(path: Path) -> str | None`
- Tingkat kecocokan: `name-match`

**252. `make_project()`**

- Dipanggil pada: `tests/test_scaffold.py:150`
- Pemanggil terdekat: `test_language_overlay_applies()` (perkiraan: `tests/test_scaffold.py:146`)
- Lokasi deklarasi yang cocok:
  - `tests/conftest.py:7` — `@pytest.fixture def make_project(tmp_path)`
- Tingkat kecocokan: `name-match`

**253. `read_text()`**

- Dipanggil pada: `tests/test_scaffold.py:150`
- Pemanggil terdekat: `test_language_overlay_applies()` (perkiraan: `tests/test_scaffold.py:146`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/fsutil.py:56` — `def read_text(path: Path) -> str | None`
- Tingkat kecocokan: `name-match`

**254. `make_project()`**

- Dipanggil pada: `tests/test_scaffold.py:160`
- Pemanggil terdekat: `test_branch_flows_into_ci_and_contributing()` (perkiraan: `tests/test_scaffold.py:159`)
- Lokasi deklarasi yang cocok:
  - `tests/conftest.py:7` — `@pytest.fixture def make_project(tmp_path)`
- Tingkat kecocokan: `name-match`

**255. `read_text()`**

- Dipanggil pada: `tests/test_scaffold.py:161`
- Pemanggil terdekat: `test_branch_flows_into_ci_and_contributing()` (perkiraan: `tests/test_scaffold.py:159`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/fsutil.py:56` — `def read_text(path: Path) -> str | None`
- Tingkat kecocokan: `name-match`

**256. `read_text()`**

- Dipanggil pada: `tests/test_scaffold.py:162`
- Pemanggil terdekat: `test_branch_flows_into_ci_and_contributing()` (perkiraan: `tests/test_scaffold.py:159`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/fsutil.py:56` — `def read_text(path: Path) -> str | None`
- Tingkat kecocokan: `name-match`

**257. `make_project()`**

- Dipanggil pada: `tests/test_scaffold.py:173`
- Pemanggil terdekat: `test_no_ci_skips_workflows_only()` (perkiraan: `tests/test_scaffold.py:172`)
- Lokasi deklarasi yang cocok:
  - `tests/conftest.py:7` — `@pytest.fixture def make_project(tmp_path)`
- Tingkat kecocokan: `name-match`

**258. `make_project()`**

- Dipanggil pada: `tests/test_scaffold.py:179`
- Pemanggil terdekat: `test_codeowners_uses_owner()` (perkiraan: `tests/test_scaffold.py:178`)
- Lokasi deklarasi yang cocok:
  - `tests/conftest.py:7` — `@pytest.fixture def make_project(tmp_path)`
- Tingkat kecocokan: `name-match`

**259. `read_text()`**

- Dipanggil pada: `tests/test_scaffold.py:179`
- Pemanggil terdekat: `test_codeowners_uses_owner()` (perkiraan: `tests/test_scaffold.py:178`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/fsutil.py:56` — `def read_text(path: Path) -> str | None`
- Tingkat kecocokan: `name-match`

**260. `make_project()`**

- Dipanggil pada: `tests/test_scaffold.py:183`
- Pemanggil terdekat: `test_new_types_render_expected_names()` (perkiraan: `tests/test_scaffold.py:182`)
- Lokasi deklarasi yang cocok:
  - `tests/conftest.py:7` — `@pytest.fixture def make_project(tmp_path)`
- Tingkat kecocokan: `name-match`

**261. `read_text()`**

- Dipanggil pada: `tests/test_scaffold.py:184`
- Pemanggil terdekat: `test_new_types_render_expected_names()` (perkiraan: `tests/test_scaffold.py:182`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/fsutil.py:56` — `def read_text(path: Path) -> str | None`
- Tingkat kecocokan: `name-match`

**262. `make_project()`**

- Dipanggil pada: `tests/test_scaffold.py:186`
- Pemanggil terdekat: `test_new_types_render_expected_names()` (perkiraan: `tests/test_scaffold.py:182`)
- Lokasi deklarasi yang cocok:
  - `tests/conftest.py:7` — `@pytest.fixture def make_project(tmp_path)`
- Tingkat kecocokan: `name-match`

**263. `make_project()`**

- Dipanggil pada: `tests/test_scaffold.py:189`
- Pemanggil terdekat: `test_new_types_render_expected_names()` (perkiraan: `tests/test_scaffold.py:182`)
- Lokasi deklarasi yang cocok:
  - `tests/conftest.py:7` — `@pytest.fixture def make_project(tmp_path)`
- Tingkat kecocokan: `name-match`

**264. `read_text()`**

- Dipanggil pada: `tests/test_scaffold.py:191`
- Pemanggil terdekat: `test_new_types_render_expected_names()` (perkiraan: `tests/test_scaffold.py:182`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/fsutil.py:56` — `def read_text(path: Path) -> str | None`
- Tingkat kecocokan: `name-match`

**265. `create()`**

- Dipanggil pada: `tests/test_scaffold.py:197`
- Pemanggil terdekat: `test_check_flags_codeowners_until_owner_is_real()` (perkiraan: `tests/test_scaffold.py:194`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/scaffold.py:191` — `def create(project: Project, target: Path, *, force: bool = False, dry_run: bool = False, on_progress: Callable[[int, int, str], None] | None = None) -> Result`
- Tingkat kecocokan: `name-match`

**266. `run_checks()`**

- Dipanggil pada: `tests/test_scaffold.py:198`
- Pemanggil terdekat: `test_check_flags_codeowners_until_owner_is_real()` (perkiraan: `tests/test_scaffold.py:194`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/checks.py:57` — `def run_checks(root: Path) -> list[Finding]`
- Tingkat kecocokan: `name-match`

**267. `make_project()`**

- Dipanggil pada: `tests/test_scaffold.py:203`
- Pemanggil terdekat: `test_elixir_description_does_not_interpolate()` (perkiraan: `tests/test_scaffold.py:202`)
- Lokasi deklarasi yang cocok:
  - `tests/conftest.py:7` — `@pytest.fixture def make_project(tmp_path)`
- Tingkat kecocokan: `name-match`

**268. `read_text()`**

- Dipanggil pada: `tests/test_scaffold.py:204`
- Pemanggil terdekat: `test_elixir_description_does_not_interpolate()` (perkiraan: `tests/test_scaffold.py:202`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/fsutil.py:56` — `def read_text(path: Path) -> str | None`
- Tingkat kecocokan: `name-match`

---

### `tests/test_ui.py`

**269. `_keys()`**

- Dipanggil pada: `tests/test_ui.py:29`
- Pemanggil terdekat: `test_choice_moves_with_arrows_and_wraps()` (perkiraan: `tests/test_ui.py:28`)
- Lokasi deklarasi yang cocok:
  - `tests/test_ui.py:15` — `def _keys(monkeypatch, *keys)`
- Tingkat kecocokan: `same-file`

**270. `ask_choice()`**

- Dipanggil pada: `tests/test_ui.py:30`
- Pemanggil terdekat: `test_choice_moves_with_arrows_and_wraps()` (perkiraan: `tests/test_ui.py:28`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/ui.py:327` — `def ask_choice(question: str, options: Sequence[Option], default: str | None = None, *, page: int = 10) -> str`
- Tingkat kecocokan: `name-match`

**271. `_keys()`**

- Dipanggil pada: `tests/test_ui.py:31`
- Pemanggil terdekat: `test_choice_moves_with_arrows_and_wraps()` (perkiraan: `tests/test_ui.py:28`)
- Lokasi deklarasi yang cocok:
  - `tests/test_ui.py:15` — `def _keys(monkeypatch, *keys)`
- Tingkat kecocokan: `same-file`

**272. `ask_choice()`**

- Dipanggil pada: `tests/test_ui.py:32`
- Pemanggil terdekat: `test_choice_moves_with_arrows_and_wraps()` (perkiraan: `tests/test_ui.py:28`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/ui.py:327` — `def ask_choice(question: str, options: Sequence[Option], default: str | None = None, *, page: int = 10) -> str`
- Tingkat kecocokan: `name-match`

**273. `_keys()`**

- Dipanggil pada: `tests/test_ui.py:37`
- Pemanggil terdekat: `test_choice_starts_on_default_and_supports_vim_keys()` (perkiraan: `tests/test_ui.py:36`)
- Lokasi deklarasi yang cocok:
  - `tests/test_ui.py:15` — `def _keys(monkeypatch, *keys)`
- Tingkat kecocokan: `same-file`

**274. `ask_choice()`**

- Dipanggil pada: `tests/test_ui.py:38`
- Pemanggil terdekat: `test_choice_starts_on_default_and_supports_vim_keys()` (perkiraan: `tests/test_ui.py:36`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/ui.py:327` — `def ask_choice(question: str, options: Sequence[Option], default: str | None = None, *, page: int = 10) -> str`
- Tingkat kecocokan: `name-match`

**275. `_keys()`**

- Dipanggil pada: `tests/test_ui.py:39`
- Pemanggil terdekat: `test_choice_starts_on_default_and_supports_vim_keys()` (perkiraan: `tests/test_ui.py:36`)
- Lokasi deklarasi yang cocok:
  - `tests/test_ui.py:15` — `def _keys(monkeypatch, *keys)`
- Tingkat kecocokan: `same-file`

**276. `ask_choice()`**

- Dipanggil pada: `tests/test_ui.py:40`
- Pemanggil terdekat: `test_choice_starts_on_default_and_supports_vim_keys()` (perkiraan: `tests/test_ui.py:36`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/ui.py:327` — `def ask_choice(question: str, options: Sequence[Option], default: str | None = None, *, page: int = 10) -> str`
- Tingkat kecocokan: `name-match`

**277. `_keys()`**

- Dipanggil pada: `tests/test_ui.py:45`
- Pemanggil terdekat: `test_choice_home_end_and_paging()` (perkiraan: `tests/test_ui.py:43`)
- Lokasi deklarasi yang cocok:
  - `tests/test_ui.py:15` — `def _keys(monkeypatch, *keys)`
- Tingkat kecocokan: `same-file`

**278. `ask_choice()`**

- Dipanggil pada: `tests/test_ui.py:46`
- Pemanggil terdekat: `test_choice_home_end_and_paging()` (perkiraan: `tests/test_ui.py:43`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/ui.py:327` — `def ask_choice(question: str, options: Sequence[Option], default: str | None = None, *, page: int = 10) -> str`
- Tingkat kecocokan: `name-match`

**279. `_keys()`**

- Dipanggil pada: `tests/test_ui.py:47`
- Pemanggil terdekat: `test_choice_home_end_and_paging()` (perkiraan: `tests/test_ui.py:43`)
- Lokasi deklarasi yang cocok:
  - `tests/test_ui.py:15` — `def _keys(monkeypatch, *keys)`
- Tingkat kecocokan: `same-file`

**280. `ask_choice()`**

- Dipanggil pada: `tests/test_ui.py:48`
- Pemanggil terdekat: `test_choice_home_end_and_paging()` (perkiraan: `tests/test_ui.py:43`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/ui.py:327` — `def ask_choice(question: str, options: Sequence[Option], default: str | None = None, *, page: int = 10) -> str`
- Tingkat kecocokan: `name-match`

**281. `_keys()`**

- Dipanggil pada: `tests/test_ui.py:49`
- Pemanggil terdekat: `test_choice_home_end_and_paging()` (perkiraan: `tests/test_ui.py:43`)
- Lokasi deklarasi yang cocok:
  - `tests/test_ui.py:15` — `def _keys(monkeypatch, *keys)`
- Tingkat kecocokan: `same-file`

**282. `ask_choice()`**

- Dipanggil pada: `tests/test_ui.py:50`
- Pemanggil terdekat: `test_choice_home_end_and_paging()` (perkiraan: `tests/test_ui.py:43`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/ui.py:327` — `def ask_choice(question: str, options: Sequence[Option], default: str | None = None, *, page: int = 10) -> str`
- Tingkat kecocokan: `name-match`

**283. `_keys()`**

- Dipanggil pada: `tests/test_ui.py:54`
- Pemanggil terdekat: `test_choice_escape_cancels()` (perkiraan: `tests/test_ui.py:53`)
- Lokasi deklarasi yang cocok:
  - `tests/test_ui.py:15` — `def _keys(monkeypatch, *keys)`
- Tingkat kecocokan: `same-file`

**284. `ask_choice()`**

- Dipanggil pada: `tests/test_ui.py:56`
- Pemanggil terdekat: `test_choice_escape_cancels()` (perkiraan: `tests/test_ui.py:53`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/ui.py:327` — `def ask_choice(question: str, options: Sequence[Option], default: str | None = None, *, page: int = 10) -> str`
- Tingkat kecocokan: `name-match`

**285. `_keys()`**

- Dipanggil pada: `tests/test_ui.py:60`
- Pemanggil terdekat: `test_choice_restores_cursor()` (perkiraan: `tests/test_ui.py:59`)
- Lokasi deklarasi yang cocok:
  - `tests/test_ui.py:15` — `def _keys(monkeypatch, *keys)`
- Tingkat kecocokan: `same-file`

**286. `ask_choice()`**

- Dipanggil pada: `tests/test_ui.py:61`
- Pemanggil terdekat: `test_choice_restores_cursor()` (perkiraan: `tests/test_ui.py:59`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/ui.py:327` — `def ask_choice(question: str, options: Sequence[Option], default: str | None = None, *, page: int = 10) -> str`
- Tingkat kecocokan: `name-match`

**287. `_inputs()`**

- Dipanggil pada: `tests/test_ui.py:68`
- Pemanggil terdekat: `test_numbered_fallback_in_plain_mode()` (perkiraan: `tests/test_ui.py:66`)
- Lokasi deklarasi yang cocok:
  - `tests/test_ui.py:20` — `def _inputs(monkeypatch, *answers)`
- Tingkat kecocokan: `same-file`

**288. `ask_choice()`**

- Dipanggil pada: `tests/test_ui.py:69`
- Pemanggil terdekat: `test_numbered_fallback_in_plain_mode()` (perkiraan: `tests/test_ui.py:66`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/ui.py:327` — `def ask_choice(question: str, options: Sequence[Option], default: str | None = None, *, page: int = 10) -> str`
- Tingkat kecocokan: `name-match`

**289. `_inputs()`**

- Dipanggil pada: `tests/test_ui.py:71`
- Pemanggil terdekat: `test_numbered_fallback_in_plain_mode()` (perkiraan: `tests/test_ui.py:66`)
- Lokasi deklarasi yang cocok:
  - `tests/test_ui.py:20` — `def _inputs(monkeypatch, *answers)`
- Tingkat kecocokan: `same-file`

**290. `ask_choice()`**

- Dipanggil pada: `tests/test_ui.py:72`
- Pemanggil terdekat: `test_numbered_fallback_in_plain_mode()` (perkiraan: `tests/test_ui.py:66`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/ui.py:327` — `def ask_choice(question: str, options: Sequence[Option], default: str | None = None, *, page: int = 10) -> str`
- Tingkat kecocokan: `name-match`

**291. `_inputs()`**

- Dipanggil pada: `tests/test_ui.py:73`
- Pemanggil terdekat: `test_numbered_fallback_in_plain_mode()` (perkiraan: `tests/test_ui.py:66`)
- Lokasi deklarasi yang cocok:
  - `tests/test_ui.py:20` — `def _inputs(monkeypatch, *answers)`
- Tingkat kecocokan: `same-file`

**292. `ask_choice()`**

- Dipanggil pada: `tests/test_ui.py:74`
- Pemanggil terdekat: `test_numbered_fallback_in_plain_mode()` (perkiraan: `tests/test_ui.py:66`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/ui.py:327` — `def ask_choice(question: str, options: Sequence[Option], default: str | None = None, *, page: int = 10) -> str`
- Tingkat kecocokan: `name-match`

**293. `_inputs()`**

- Dipanggil pada: `tests/test_ui.py:78`
- Pemanggil terdekat: `test_text_default_and_validation()` (perkiraan: `tests/test_ui.py:77`)
- Lokasi deklarasi yang cocok:
  - `tests/test_ui.py:20` — `def _inputs(monkeypatch, *answers)`
- Tingkat kecocokan: `same-file`

**294. `ask_text()`**

- Dipanggil pada: `tests/test_ui.py:79`
- Pemanggil terdekat: `test_text_default_and_validation()` (perkiraan: `tests/test_ui.py:77`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/ui.py:280` — `def ask_text(question: str, default: str = '', *, hint: str = '', validate: Callable[[str], str | None] | None = None) -> str`
- Tingkat kecocokan: `name-match`

**295. `_inputs()`**

- Dipanggil pada: `tests/test_ui.py:80`
- Pemanggil terdekat: `test_text_default_and_validation()` (perkiraan: `tests/test_ui.py:77`)
- Lokasi deklarasi yang cocok:
  - `tests/test_ui.py:20` — `def _inputs(monkeypatch, *answers)`
- Tingkat kecocokan: `same-file`

**296. `ask_text()`**

- Dipanggil pada: `tests/test_ui.py:81`
- Pemanggil terdekat: `test_text_default_and_validation()` (perkiraan: `tests/test_ui.py:77`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/ui.py:280` — `def ask_text(question: str, default: str = '', *, hint: str = '', validate: Callable[[str], str | None] | None = None) -> str`
- Tingkat kecocokan: `name-match`

**297. `_inputs()`**

- Dipanggil pada: `tests/test_ui.py:87`
- Pemanggil terdekat: `test_confirm()` (perkiraan: `tests/test_ui.py:86`)
- Lokasi deklarasi yang cocok:
  - `tests/test_ui.py:20` — `def _inputs(monkeypatch, *answers)`
- Tingkat kecocokan: `same-file`

**298. `ask_confirm()`**

- Dipanggil pada: `tests/test_ui.py:88`
- Pemanggil terdekat: `test_confirm()` (perkiraan: `tests/test_ui.py:86`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/ui.py:296` — `def ask_confirm(question: str, default: bool = True) -> bool`
- Tingkat kecocokan: `name-match`

**299. `ask_confirm()`**

- Dipanggil pada: `tests/test_ui.py:89`
- Pemanggil terdekat: `test_confirm()` (perkiraan: `tests/test_ui.py:86`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/ui.py:296` — `def ask_confirm(question: str, default: bool = True) -> bool`
- Tingkat kecocokan: `name-match`

**300. `ask_confirm()`**

- Dipanggil pada: `tests/test_ui.py:90`
- Pemanggil terdekat: `test_confirm()` (perkiraan: `tests/test_ui.py:86`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/ui.py:296` — `def ask_confirm(question: str, default: bool = True) -> bool`
- Tingkat kecocokan: `name-match`

**301. `ask_text()`**

- Dipanggil pada: `tests/test_ui.py:96`
- Pemanggil terdekat: `test_prompts_refuse_without_a_terminal()` (perkiraan: `tests/test_ui.py:93`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/ui.py:280` — `def ask_text(question: str, default: str = '', *, hint: str = '', validate: Callable[[str], str | None] | None = None) -> str`
- Tingkat kecocokan: `name-match`

**302. `ask_choice()`**

- Dipanggil pada: `tests/test_ui.py:98`
- Pemanggil terdekat: `test_prompts_refuse_without_a_terminal()` (perkiraan: `tests/test_ui.py:93`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/ui.py:327` — `def ask_choice(question: str, options: Sequence[Option], default: str | None = None, *, page: int = 10) -> str`
- Tingkat kecocokan: `name-match`

**303. `ask_confirm()`**

- Dipanggil pada: `tests/test_ui.py:107`
- Pemanggil terdekat: `test_closed_input_is_a_ui_error()` (perkiraan: `tests/test_ui.py:101`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/ui.py:296` — `def ask_confirm(question: str, default: bool = True) -> bool`
- Tingkat kecocokan: `name-match`

**304. `_decode()`**

- Dipanggil pada: `tests/test_ui.py:112`
- Pemanggil terdekat: `test_key_tokenizer_splits_batched_keys()` (perkiraan: `tests/test_ui.py:110`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/ui.py:216` — `def _decode(token: bytes) -> str`
- Tingkat kecocokan: `name-match`

**305. `_decode()`**

- Dipanggil pada: `tests/test_ui.py:113`
- Pemanggil terdekat: `test_key_tokenizer_splits_batched_keys()` (perkiraan: `tests/test_ui.py:110`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/ui.py:216` — `def _decode(token: bytes) -> str`
- Tingkat kecocokan: `name-match`

**306. `update()`**

- Dipanggil pada: `tests/test_ui.py:141`
- Pemanggil terdekat: `test_progress_bar_renders_counter_and_cleans_up()` (perkiraan: `tests/test_ui.py:138`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/ui.py:145` — `def update(label: str) -> None`
  - `src/reposkel/ui.py:180` — `def update(current: int, detail: str = '') -> None`
- Tingkat kecocokan: `name-match`

**307. `finish()`**

- Dipanggil pada: `tests/test_ui.py:142`
- Pemanggil terdekat: `test_progress_bar_renders_counter_and_cleans_up()` (perkiraan: `tests/test_ui.py:138`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/ui.py:198` — `def finish() -> None`
- Tingkat kecocokan: `name-match`

**308. `update()`**

- Dipanggil pada: `tests/test_ui.py:150`
- Pemanggil terdekat: `test_progress_bar_disabled_writes_nothing()` (perkiraan: `tests/test_ui.py:147`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/ui.py:145` — `def update(label: str) -> None`
  - `src/reposkel/ui.py:180` — `def update(current: int, detail: str = '') -> None`
- Tingkat kecocokan: `name-match`

**309. `finish()`**

- Dipanggil pada: `tests/test_ui.py:151`
- Pemanggil terdekat: `test_progress_bar_disabled_writes_nothing()` (perkiraan: `tests/test_ui.py:147`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/ui.py:198` — `def finish() -> None`
- Tingkat kecocokan: `name-match`

**310. `animated()`**

- Dipanggil pada: `tests/test_ui.py:157`
- Pemanggil terdekat: `test_plain_mode_and_colour_switches()` (perkiraan: `tests/test_ui.py:155`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/ui.py:42` — `def animated(stream: TextIO | None = None) -> bool`
- Tingkat kecocokan: `name-match`

**311. `plain_mode()`**

- Dipanggil pada: `tests/test_ui.py:157`
- Pemanggil terdekat: `test_plain_mode_and_colour_switches()` (perkiraan: `tests/test_ui.py:155`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/ui.py:27` — `def plain_mode() -> bool`
- Tingkat kecocokan: `name-match`

**312. `style()`**

- Dipanggil pada: `tests/test_ui.py:158`
- Pemanggil terdekat: `test_plain_mode_and_colour_switches()` (perkiraan: `tests/test_ui.py:155`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/ui.py:95` — `def style(text: str, *names, stream: TextIO | None = None) -> str`
- Tingkat kecocokan: `name-match`

**313. `plain_mode()`**

- Dipanggil pada: `tests/test_ui.py:161`
- Pemanggil terdekat: `test_plain_mode_and_colour_switches()` (perkiraan: `tests/test_ui.py:155`)
- Lokasi deklarasi yang cocok:
  - `src/reposkel/ui.py:27` — `def plain_mode() -> bool`
- Tingkat kecocokan: `name-match`

---

## Cara membaca hasil

1. **Dipanggil pada** adalah lokasi baris pemanggilan fungsi.
2. **Lokasi deklarasi** adalah lokasi fungsi didefinisikan.
3. Jika ada lebih dari satu kandidat deklarasi, nama fungsi tersebut ditemukan di beberapa lokasi; belum tentu semuanya target yang benar.
4. **Pemanggil terdekat** pada Kotlin/Java/JS/PHP/C hanya perkiraan berdasarkan urutan deklarasi, bukan bukti scope pemanggil.

## Batasan analisis

- Pemanggilan Kotlin/Java/JS/PHP/C adalah kandidat berdasarkan nama, bukan resolusi compiler.
- Overload atau nama fungsi yang sama dapat menghasilkan beberapa target.
- Pemanggilan melalui reflection, dependency injection, function reference, callback, atau dispatch dinamis mungkin tidak terdeteksi.
- Caller pada bahasa non-Python diperkirakan dari deklarasi fungsi terdekat sebelumnya.
- Pemanggilan fungsi yang ditulis melalui reference seperti `::namaFungsi`, reflection, callback, atau dependency injection bisa tidak terdeteksi.
- Untuk kepastian target Kotlin, hasil perlu ditingkatkan dengan analisis simbol dari Kotlin compiler/IDE.
