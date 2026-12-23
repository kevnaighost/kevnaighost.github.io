# Changelog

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
