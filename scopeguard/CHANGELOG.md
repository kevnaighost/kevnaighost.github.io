# Changelog

## 1.0.1

Big patch release (see docs/versioning.md: every patch is a major upgrade).

- Web API v1: `/api/v1/check`, `/api/v1/batch`, `/api/v1/validate`,
  `/api/v1/import`, `/api/v1/export`, `/api/v1/guard`, `/api/v1/presets`,
  `/api/v1/version`; `/health` now reports the version.
- CLI presets: `scopeguard preset [web-app|wildcard|api|government]`,
  and `scopeguard init --preset NAME`. Presets are templates only and
  never grant permission to test a real website.
- Import/export: `scopeguard import` (txt, csv, json) and
  `scopeguard export --format json|txt|csv|md`, with round-trip support.
- Batch check: `scopeguard check scope.json --file urls.txt`.
- Local check history: `--history file.jsonl` plus `scopeguard history`
  (show, `--json`, `--clear`); web UI keeps a local browser history.
- Web UI: preset picker and scope-guard export button.
- `--version` flag. 13 local tests pass.

## 1.0.0

- Local responsive web UI (`scopeguard web`) for PC and Android browsers,
  fully offline, no external server, Indonesian and English.
- Install guide for Windows, macOS, Linux, and Android Termux
  (`docs/install.md`). No APK claim: Termux + local web is the Android path.
- Demo image, README rewrite for PC + Android.
- 9 local tests pass, including web API check.

## 0.3.0

- Added `validate` command with friendly scope-file errors.
- Added `--json` output to `validate` and `check` for automation and CI.
- Invalid scope files now fail cleanly without a traceback.
- Added validation tests; 8 local tests pass.

## 0.2.0

- Universal scope patterns for domains, wildcard subdomains, URLs, paths, API prefixes, schemes, and ports.
- Scope format documentation in English and Indonesian.
- Universal example scope file.
- CI workflow, issue templates, PR template, contributing guide, and roadmap.

## 0.1.0

- Initial CLI: init, check, guard, headers, report, checklist.
- English and Indonesian output.
- MIT license and local tests.
