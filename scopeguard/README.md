# ScopeGuard

## 🚀 Coba langsung / Try it now — no install, no account

**Demo publik:** https://kevnaighost.github.io/scopeguard/

Paste scope dan URL, hasil in-scope / out-of-scope langsung keluar di
browser. Tidak ada data yang dikirim ke server.

**Download ZIP:** https://github.com/kevnaighost/kevnaighost.github.io/archive/refs/heads/main.zip

**Install satu baris (PC):**

```bash
pip install "git+https://github.com/kevnaighost/kevnaighost.github.io.git#subdirectory=scopeguard" && scopeguard web
```

**Install satu baris (Termux Android):**

```bash
pkg install -y python git && pip install "git+https://github.com/kevnaighost/kevnaighost.github.io.git#subdirectory=scopeguard" && scopeguard web
```

**Stay in scope. Prove impact with minimal evidence.**

ScopeGuard is a small open-source tool for authorized bug bounty work — CLI **and** a local responsive web UI that runs on **PC (Windows, macOS, Linux) and Android (Termux)**, fully offline, no account, no external server. It helps researchers check URLs against a written scope, generate a readable scope guard, run one passive header check, create a report template, and follow a minimal-proof checklist.

**Tetap di dalam scope. Buktikan dampak dengan bukti minimal.**

ScopeGuard adalah tools open source kecil untuk bug bounty resmi — CLI **dan** antarmuka web lokal responsif yang jalan di **PC (Windows, macOS, Linux) dan Android (Termux)**, sepenuhnya offline, tanpa akun, tanpa server eksternal. Tools ini membantu memeriksa URL terhadap scope tertulis, membuat scope guard yang mudah dibaca, menjalankan satu passive header check, membuat template laporan, dan mengikuti checklist bukti minimal.

## Why ScopeGuard?

Many bounty mistakes start before testing: wrong subdomain, forgotten exclusion, redirect leaving scope, or proof that goes too far. ScopeGuard makes the safe path the easy path.

Banyak kesalahan bug bounty dimulai sebelum pengujian: subdomain salah, pengecualian terlupa, redirect keluar scope, atau bukti yang terlalu jauh. ScopeGuard membuat jalur aman menjadi jalur paling mudah.

## Features

- Universal scope format for any website or program.
- Domain, wildcard subdomain, URL, path, API prefix, scheme, and port matching.
- English and Indonesian output.
- Out-of-scope rules always win.
- Scope guard Markdown generation.
- One passive `HEAD` request for in-scope URLs only.
- Final redirect URL checked against scope again.
- Report templates in English and Indonesian.
- Minimal-proof checklist.
- Scope-file validation with friendly errors.
- JSON output for automation and CI.
- No dependencies beyond Python 3.10+.
- Local web UI (`scopeguard web`) — responsive, touch-friendly, PC + Android.
- Install guide: [docs/install.md](docs/install.md)
- **1.0.2 big patch:** public GitHub Pages demo, release ZIP, one-line install.
- **1.0.1 big patch:** Web API v1, presets, import/export, batch check,
  local history. Every patch release is a major upgrade:
  [docs/versioning.md](docs/versioning.md)

## Quick start

Web UI (PC + Android):

```bash
python -m scopeguard web
# open http://127.0.0.1:8765/ in your browser
```

![ScopeGuard demo](docs/demo.svg)

CLI:

```bash
python -m scopeguard init \
  --program "Example Official Bug Bounty" \
  --in-scope "*.example.test" \
  --out-of-scope "admin.example.test" \
  -o scope.json

python -m scopeguard validate scope.json
python -m scopeguard check scope.json https://app.example.test/login --lang id
python -m scopeguard check scope.json https://app.example.test/login --json
python -m scopeguard guard scope.json -o SCOPE-GUARD.md
python -m scopeguard headers scope.json https://app.example.test/
python -m scopeguard report --lang id --title "BOLA pada endpoint summary" -o report.md
python -m scopeguard checklist --lang id

# 1.0.1: presets, import/export, batch, history
python -m scopeguard preset api -o scope.json
python -m scopeguard import scope.txt --program "My Program" -o scope.json
python -m scopeguard export scope.json --format csv
python -m scopeguard check scope.json --file urls.txt --history history.jsonl
python -m scopeguard history --file history.jsonl
```

## Example scope file

```json
{
  "program": "Example Official Bug Bounty",
  "in_scope": ["*.example.test"],
  "out_of_scope": ["admin.example.test"],
  "rules": ["Use only your own test accounts and dummy objects."]
}
```

## Safety

ScopeGuard does not grant permission to test anything. Always read the official program scope and rules first. New assets found during recon are not automatically in scope. Stop at minimal proof and stop if other people's personal data appears.

ScopeGuard tidak memberi izin menguji apa pun. Selalu baca scope dan aturan program resmi terlebih dahulu. Aset baru dari recon tidak otomatis masuk scope. Berhenti pada bukti minimal dan berhenti bila data pribadi orang lain muncul.

## Development

```bash
python -m pytest
```

## License

MIT
