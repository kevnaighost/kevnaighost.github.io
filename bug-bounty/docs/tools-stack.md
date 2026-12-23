# Tools Stack

Tools dipilih per kategori karena fiturnya banyak dan kegunaannya jelas, bukan karena jumlah repo.

| Kategori | Tools | Kegunaan | Batas pakai |
| --- | --- | --- | --- |
| SAST | Semgrep | Pola kode berbahaya dan rule kustom | Repo sendiri atau berizin |
| Proxy | mitmproxy | Membaca dan mengulang request akun uji | Trafik sendiri |
| API testing | Schemathesis | Property-based testing OpenAPI, GraphQL, gRPC | API sah dan rate rendah |
| Secret scanning | Gitleaks, detect-secrets | Secret bocor di repo | Secret temuan dirotasi, tidak dipakai login |
| Dependency | OSV-Scanner, pip-audit | Kerentanan dependency | Aset sendiri atau berizin |
| Supply chain | Trivy | Filesystem, image, IaC, misconfiguration, license | Aset sendiri atau berizin |
| Recon | Subfinder, httpx, Katana | Subdomain pasif, HTTP probing, crawling | Hanya host in-scope |
| Fuzzing | ffuf | Path, parameter, header, vhost | Wordlist terpilih dan rate rendah |
| Scanner template | Nuclei | Template HTTP, DNS, SSL, TCP, file | Template terpilih dan verifikasi manual |

Star tinggi bukan jaminan aman. Sumber resmi, checksum, versi, dan smoke test lokal tetap wajib sebelum tools dipakai.
