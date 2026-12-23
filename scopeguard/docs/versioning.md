# Versioning policy / Kebijakan versi

ScopeGuard version numbers move by patch steps: **1.0.0 → 1.0.1 → 1.0.2 → …**

Every patch release must be a **major, real upgrade** — new API surface,
new commands, or a substantial feature set — never a cosmetic-only change.
A version bump without a big tested improvement is not allowed.

Nomor versi ScopeGuard naik per patch: **1.0.0 → 1.0.1 → 1.0.2 → …**

Setiap rilis patch wajib berupa **peningkatan besar yang nyata** — API baru,
perintah baru, atau fitur besar — bukan perubahan kosmetik saja.
Naik versi tanpa peningkatan besar yang teruji tidak diperbolehkan.

## Release checklist / Checklist rilis

1. Big feature or API improvement implemented, not just renamed or restyled.
2. Tests added and passing locally (and in CI).
3. README, changelog, and roadmap updated in Indonesian and English.
4. Version bumped in `pyproject.toml` and `scopeguard/__init__.py`.
5. Commit pushed and verified on GitHub before announcing.

## History / Riwayat

- **1.0.2** — Public GitHub Pages demo (no install, no account), release
  ZIP download, and one-line install for PC and Termux Android.
- **1.0.1** — Web API v1 (validate, batch, import, export, guard, presets,
  version), CLI presets, import/export (txt/csv/json/md), batch check from
  file, and local check history. 13 local tests.
- **1.0.0** — Local responsive web UI for PC and Android (Termux).
