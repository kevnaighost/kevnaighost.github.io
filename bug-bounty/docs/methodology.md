# Methodology

1. Tentukan dasar izin: lab lokal, website sendiri, izin tertulis, atau program bug bounty resmi.
2. Baca scope, aturan, metode terlarang, batas rate, safe harbor, dan jalur laporan.
3. Buat scope guard sebelum recon. Aset baru tidak otomatis masuk scope.
4. Passive check ringan: halaman publik, dokumentasi, robots, security.txt, sitemap, header, JavaScript publik.
5. Petakan fitur dan peran: anonim, pengguna, admin, support, API, mobile, upload, export, webhook, pembayaran, reset password.
6. Buat threat model dan hipotesis berdampak: BOLA, BFLA, BOPLA, auth, OAuth, JWT, XSS, SSRF, upload, business logic, cache, parser differential.
7. Gunakan dua akun uji sendiri dan objek dummy untuk pengujian akses.
8. Otomasi hanya untuk hipotesis, target, template, wordlist, dan rate yang dibatasi.
9. Bukti minimal. Berhenti sebelum data asli, enumerasi massal, ekspor, atau perubahan data produksi.
10. Verifikasi manual dan pisahkan temuan valid, dugaan, false positive, dan hardening rendah.
11. Laporan berisi scope, prasyarat, langkah reproduksi, bukti minimal, dampak, akar masalah, rekomendasi, detection, prevention, dan batas pengujian.
12. Submit hanya lewat jalur resmi setelah pemilik akun memeriksa laporan.
