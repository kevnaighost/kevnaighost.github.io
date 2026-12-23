# Research Summary

Riset awal memeriksa 300 repo unik berbau hacking dan bug bounty dari metadata GitHub: owner, stars, forks, bahasa, lisensi, archived, dan update terakhir.

Klasifikasi hasil riset:

- 26 aman belajar
- 53 defensive
- 2 defensive atau dual-use
- 198 dual-use
- 21 dual-use keras

Pelajaran utamanya bukan menginstall semua repo. Tools yang dipilih adalah yang penting, fiturnya banyak, sumbernya resmi, dan bisa diverifikasi lokal.

Pola hunter terkenal yang dipelajari dari disclosed reports:

- Frans Rosén: rantai kepercayaan, OAuth, postMessage, signed URL.
- James Kettle: cache, HTTP layer, parser differential.
- Orange Tsai: SSRF dan vulnerability chaining.
- Sam Curry: identifier bukan izin, BOLA pada portal pendukung.
- NahamSec: recon menjadi hipotesis, aset terlupakan, JavaScript analysis.
- zseano: dalami satu program dan uji pola sama pada endpoint lain.
- Jason Haddix: recon berfase.
- tomnomnom: pipeline kecil dan terukur.

Semua pola diterjemahkan menjadi latihan lab lokal, pencegahan, detection, dan laporan resmi. Tidak ada data target atau temuan belum valid di portofolio ini.
