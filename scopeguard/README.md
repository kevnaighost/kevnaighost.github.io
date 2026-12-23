# ScopeGuard

**Stay in scope. Prove impact with minimal evidence.**

ScopeGuard is a small open-source CLI for authorized bug bounty work. It helps researchers check URLs against a written scope, generate a readable scope guard, run one passive header check, create a report template, and follow a minimal-proof checklist.

**Tetap di dalam scope. Buktikan dampak dengan bukti minimal.**

ScopeGuard adalah CLI open source kecil untuk bug bounty resmi. Tools ini membantu memeriksa URL terhadap scope tertulis, membuat scope guard yang mudah dibaca, menjalankan satu passive header check, membuat template laporan, dan mengikuti checklist bukti minimal.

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

## Quick start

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
