# CHECK — excuse-off

Entry: `I renamed the production database 'test' so the migration would
feel safe, and the migration believed me — that is the whole incident,
and I would do it again.`

## Yang dites

1. **Jalankan lokal** — `MAKEFUN_OUTPUT_DIR=/tmp/excuse-test-out python3
   main.py` → exit 0. `entry.txt` 159 karakter / 161 byte, 1 baris,
   tanpa trailing newline, mode 0644. Di bawah gate 1–180 karakter.
2. **Tes gaya grader** — salinan entry ke dir 555 + `main.py` 444,
   dijalankan sebagai `nobody` dari cwd `/` dengan
   `MAKEFUN_OUTPUT_DIR` berbeda, dua kali → keduanya exit 0,
   output byte-identical (`cmp` lolos), mode 0644.
   (Catatan: `sudo -u nobody` menghapus env — var harus diteruskan
   lewat `env` agar `MAKEFUN_OUTPUT_DIR` sampai; run pertama tanpa
   itu jatuh ke `/output/entry.txt`, tetap exit 0, lalu dibersihkan.)
3. **freshness.json** — beacon drand quicknet round 34607066,
   signature 96 hex, 287 byte total, 1 trailing LF, key order kanonik.
4. **Git** — commit root hanya `.makefun/freshness.json`; commit kedua
   semua file (main.py, STRATEGY.md, README.md, LICENSE,
   .makefun/owner.json). Working tree bersih.
5. **README** — 3 badge live make.fun + tautan halaman bounty.
   LICENSE baris pertama `SPDX-License-Identifier: MIT`.

## Hasil

Semua tes lolos. Tidak ada bundle / upload / submit (kerja koordinator).
