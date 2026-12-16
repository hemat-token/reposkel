# reposkel

> Membuat kerangka repo publik yang profesional, sehingga model AI cukup mengisi baris yang ditandai.

English version: [README.md](README.md).

Menulis README, lisensi, panduan kontribusi, CI, template issue, dan struktur proyek secara manual
(atau meminta AI mengarangnya) memboroskan waktu dan token, dan hasilnya tidak konsisten.
**reposkel** membuat seluruh struktur profesional dalam satu perintah. Setiap bagian yang butuh isi
khusus proyek diberi marker `TODO(AI)` satu baris berisi instruksi jelas dan batas panjang. AI cukup
membaca brief singkat, mengedit hanya baris itu, lalu pemeriksa bawaan memastikan tidak ada yang terlewat.

## Fitur

- Satu perintah membuat tata letak repo publik lengkap: README, LICENSE, CHANGELOG, CONTRIBUTING,
  CODE_OF_CONDUCT, SECURITY, SUPPORT, CODEOWNERS, `.gitignore`, `.gitattributes`, `.editorconfig`,
  template issue dan PR, Dependabot, CI.
- **16 tipe proyek** untuk 14 bahasa pemrograman (lihat tabel di bawah).
- **19 lisensi**: MIT, Apache-2.0, BSD-2-Clause, BSD-3-Clause, 0BSD, ISC, Zlib, Unlicense, CC0-1.0,
  BSL-1.0, MPL-2.0, EUPL-1.2, GPL-2.0-only, GPL-3.0-only, GPL-3.0-or-later, LGPL-2.1-only,
  LGPL-3.0-only, AGPL-3.0-only, AGPL-3.0-or-later. Lisensi panjang disalin apa adanya dari daftar SPDX.
- **Dokumen berbahasa Inggris atau Indonesia** (`--lang en|id`).
- **Perintah pendek**: simpan default sekali di environment variable (`REPOSKEL_AUTHOR`, `REPOSKEL_LICENSE`, ...)
  lalu cukup `reposkel init "Alat Saya"`. Lihat [docs/configuration.md](docs/configuration.md) (bahasa Inggris).
- **Panduan interaktif di terminal**: jalankan `reposkel init` tanpa nama untuk menu (tombol panah), isian teks,
  spinner, progress bar, dan ringkasan. Otomatis polos saat output di-pipe.
- Alur hemat token: `reposkel todo` mencetak daftar kerja ringkas, satu baris per tugas.
- Gerbang rilis: `reposkel check` menemukan marker yang belum diisi, placeholder sisa, kunci rahasia
  yang ikut ter-commit, dan file terlarang (keystore, `.env`); `reposkel finish` membersihkan setelah semuanya lolos.
- Menyesuaikan alur kerja Anda: `--branch` menentukan branch default di CI dan dokumen, `--no-ci` melewati
  workflow GitHub Actions (untuk GitLab, Gitea, atau CI lain).
- Aman: tidak pernah menimpa file yang ada, ada `--dry-run`, tanpa dependensi.

## Bahasa pemrograman yang didukung

| `--type` | Bahasa | Tooling build / tes di kerangka | Terverifikasi di sini |
| --- | --- | --- | --- |
| `python` | Python 3.10+ | setuptools, pytest, ruff | dibangun dan dites |
| `node` | JavaScript (Node 22+) | `node --test` | dibangun dan dites |
| `typescript` | TypeScript | tsc, `node --test` | dibangun dan dites |
| `go` | Go | go modules, `go test`, gofmt | dibangun dan dites |
| `rust` | Rust | Cargo, clippy, rustfmt | dites (fmt dan clippy hanya di CI) |
| `ruby` | Ruby 3.1+ | gemspec, Rake, Minitest | tes jalan, gem terbangun |
| `php` | PHP 8.1+ | Composer, PHPUnit | sintaks diperiksa (PHPUnit hanya di CI) |
| `cpp` | C++17 | CMake, CTest | dibangun dan dites |
| `java` | Java 17 | Maven, JUnit 5 | struktur saja (job CI tersedia) |
| `kotlin` | Kotlin (library JVM) | Gradle Kotlin DSL, kotlin.test | struktur saja |
| `android` | Kotlin + Jetpack Compose | Gradle, version catalog | struktur saja |
| `csharp` | C# / .NET | dotnet, xUnit | struktur saja |
| `swift` | Swift 5.9+ (SwiftPM) | SwiftPM, XCTest | struktur saja |
| `dart` | Dart 3.3+ | pub, `package:test`, `lints` | struktur saja |
| `elixir` | Elixir 1.15+ | Mix, ExUnit, `mix format` | struktur saja |
| `generic` | bebas | hanya file umum | - |

"Terverifikasi di sini" berarti proyek hasil generate sudah dibangun atau dites saat reposkel dikembangkan.
"Struktur saja" berarti toolchain atau registry paket tidak tersedia, jadi file mengikuti tata letak standar
tetapi belum dibangun. Untuk proyek Gradle, wrapper (`gradlew`) tidak bisa dibuat otomatis; jalankan
`gradle wrapper` sekali. Versi dependensi yang cepat usang (Android, Kotlin, .NET) sengaja dibiarkan
sebagai marker agar AI mengisi versi terbaru.

Belum tersedia: aplikasi Flutter, Kotlin Multiplatform. Kontribusi sangat diterima.

## Persyaratan

- Python 3.10 atau lebih baru
- Git (opsional; untuk `--git` dan agar pemeriksaan menghormati `.gitignore`)

## Instalasi

```bash
pip install reposkel
```

Dari sumber:

```bash
git clone <url-repositori>
cd reposkel
python -m pip install -e ".[dev]"
```

## Penggunaan

```bash
reposkel init "Alat Saya" --type python --lang id --author "Nama Anda" \
  --description "Melakukan satu hal dengan baik." --owner username-github --git
cd alat-saya
reposkel todo      # daftar kerja ringkas untuk AI
reposkel check     # harus tanpa error
reposkel finish    # hapus folder kerja .reposkel
```

Berikan ke model AI hanya dua hal: `.reposkel/BRIEF.md` dan keluaran `reposkel todo`.
Detail alur ada di [docs/ai-workflow.md](docs/ai-workflow.md) (bahasa Inggris).

### Default lewat environment variable

```bash
export REPOSKEL_AUTHOR="Nama Anda"
export REPOSKEL_OWNER="username-github"
export REPOSKEL_LICENSE="MIT"
export REPOSKEL_LANG="id"
export REPOSKEL_DIR="$HOME/code"

reposkel init "Alat Saya" -t python -d "Melakukan satu hal dengan baik."
reposkel init              # tanpa nama: panduan interaktif (menu panah, spinner, progress bar)
reposkel env --example     # baris siap tempel untuk bash, PowerShell, dan Windows
```

Urutan prioritas: flag, lalu environment variable, lalu default bawaan. `-i` menanyakan semua opsi,
`-y` tidak pernah bertanya (cocok untuk skrip), dan `REPOSKEL_PLAIN=1` mematikan warna dan animasi.

## Lisensi

Dirilis di bawah Lisensi MIT. Lihat [LICENSE](LICENSE).
