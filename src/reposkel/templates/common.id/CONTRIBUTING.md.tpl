# Berkontribusi ke @@name@@

Terima kasih sudah tertarik memperbaiki @@name@@! Panduan ini menjelaskan cara berkontribusi dengan lancar.

## Menyiapkan lingkungan pengembangan

```bash
@@setup_cmd@@
```

## Menjalankan pemeriksaan

Jalankan ini sebelum membuka pull request:

```bash
@@test_cmd@@
@@lint_cmd@@
```

## Alur kerja

1. Buka issue untuk mendiskusikan perubahan besar sebelum mulai.
2. Fork repositori dan buat branch dari `@@branch@@` (misalnya `feat/nama-singkat`).
3. Buat perubahan yang fokus; tambahkan atau perbarui tes dan dokumentasi.
4. Tulis pesan commit dengan gaya [Conventional Commits](https://www.conventionalcommits.org/),
   misalnya `feat: tambah filter tanggal` atau `fix: crash saat rotasi`.
5. Tambahkan satu baris di bawah **Unreleased** pada [CHANGELOG.md](CHANGELOG.md) untuk perubahan yang terlihat pengguna.
6. Buka pull request. CI harus lulus sebelum bisa digabung.

## Melaporkan bug dan meminta fitur

Gunakan template issue. Untuk masalah keamanan, **jangan** buka issue publik; lihat
[SECURITY.md](SECURITY.md).

## Kode Etik

Dengan berpartisipasi, Anda setuju mematuhi [Kode Etik](CODE_OF_CONDUCT.md).
