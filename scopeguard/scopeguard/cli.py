from __future__ import annotations

import argparse
import fnmatch
import json
import ssl
import sys
import urllib.error
import urllib.request
from dataclasses import dataclass
from pathlib import Path
from urllib.parse import urlparse

TEXT = {
    "en": {
        "in": "IN SCOPE",
        "out": "OUT OF SCOPE",
        "matched": "matched rule",
        "no_match": "no scope rule matched",
        "blocked": "blocked by out-of-scope rule",
        "checklist": "Minimal-proof checklist",
    },
    "id": {
        "in": "DALAM SCOPE",
        "out": "DI LUAR SCOPE",
        "matched": "aturan yang cocok",
        "no_match": "tidak ada aturan scope yang cocok",
        "blocked": "diblokir aturan out-of-scope",
        "checklist": "Checklist bukti minimal",
    },
}


@dataclass
class Scope:
    program: str
    in_scope: list[str]
    out_of_scope: list[str]
    rules: list[str]


class ScopeError(ValueError):
    """Friendly scope-file error shown without a traceback."""


def validate_scope_data(data: object) -> list[str]:
    errors: list[str] = []
    if not isinstance(data, dict):
        return ["scope file must contain a JSON object"]
    if not isinstance(data.get("program", ""), str) or not data.get("program", "").strip():
        errors.append("program must be a non-empty string")
    for field in ("in_scope", "out_of_scope", "rules"):
        value = data.get(field, [])
        if not isinstance(value, list) or not all(isinstance(x, str) and x.strip() for x in value):
            errors.append(f"{field} must be a list of non-empty strings")
    if isinstance(data.get("in_scope"), list) and not data["in_scope"]:
        errors.append("in_scope must contain at least one rule")
    overlap = set(data.get("in_scope", [])) & set(data.get("out_of_scope", [])) if isinstance(data.get("in_scope"), list) and isinstance(data.get("out_of_scope"), list) else set()
    if overlap:
        errors.append("same rule appears in in_scope and out_of_scope: " + ", ".join(sorted(overlap)))
    return errors


def load_scope(path: str) -> Scope:
    try:
        data = json.loads(Path(path).read_text(encoding="utf-8"))
    except FileNotFoundError as error:
        raise ScopeError(f"scope file not found: {path}") from error
    except json.JSONDecodeError as error:
        raise ScopeError(f"invalid JSON in {path}: line {error.lineno}, column {error.colno}") from error
    errors = validate_scope_data(data)
    if errors:
        raise ScopeError("invalid scope file: " + "; ".join(errors))
    return Scope(
        program=data["program"].strip(),
        in_scope=[x.strip().lower() for x in data.get("in_scope", [])],
        out_of_scope=[x.strip().lower() for x in data.get("out_of_scope", [])],
        rules=[x.strip() for x in data.get("rules", [])],
    )


def parse_value(value: str):
    return urlparse(value if "://" in value else f"https://{value}")


def host_of(value: str) -> str:
    return (parse_value(value).hostname or "").lower().rstrip(".")


def host_matches(host: str, pattern: str) -> bool:
    pattern = pattern.lower().strip().rstrip(".")
    if pattern.startswith("*."):
        suffix = pattern[1:]
        return host.endswith(suffix) and host != pattern[2:]
    return fnmatch.fnmatchcase(host, pattern)


def matches(value: str, pattern: str) -> bool:
    """Match domain, wildcard, URL, path, API prefix, scheme, and port patterns.

    Examples:
    - example.com
    - *.example.com
    - https://app.example.com
    - app.example.com/api/*
    - https://api.example.com:8443/v1/*
    """
    target = parse_value(value)
    host = (target.hostname or "").lower().rstrip(".")
    if not host:
        return False
    raw = pattern.strip()
    if "://" in raw:
        rule = parse_value(raw)
        if target.scheme.lower() != rule.scheme.lower():
            return False
        rule_host = (rule.hostname or "").lower().rstrip(".")
        # urlparse removes a leading wildcard host in some cases; recover it.
        if raw.split("://", 1)[1].startswith("*."):
            rule_host = "*." + rule_host
        if not host_matches(host, rule_host):
            return False
        if rule.port and target.port != rule.port:
            return False
        rule_path = rule.path or "/*"
    else:
        first, _, rest = raw.partition("/")
        rule_host = first.split(":", 1)[0]
        if not host_matches(host, rule_host):
            return False
        if ":" in first:
            try:
                if target.port != int(first.rsplit(":", 1)[1]):
                    return False
            except ValueError:
                return False
        rule_path = "/" + rest if rest else "/*"
    path = target.path or "/"
    if rule_path.endswith("/*"):
        prefix = rule_path[:-1]
        return path == prefix.rstrip("/") or path.startswith(prefix)
    return fnmatch.fnmatchcase(path, rule_path)


def check_url(scope: Scope, value: str) -> tuple[bool, str | None, str]:
    if not host_of(value):
        return False, None, "invalid host"
    for pattern in scope.out_of_scope:
        if matches(value, pattern):
            return False, pattern, "blocked"
    for pattern in scope.in_scope:
        if matches(value, pattern):
            return True, pattern, "matched"
    return False, None, "no_match"


def cmd_init(args: argparse.Namespace) -> int:
    data = {
        "program": args.program,
        "in_scope": args.in_scope,
        "out_of_scope": args.out_of_scope,
        "rules": [
            "Use only your own test accounts and dummy objects.",
            "Keep request rate low and stop at minimal proof.",
            "Stop if other people's personal data appears.",
            "Do not publish before disclosure permission.",
        ],
    }
    Path(args.output).write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
    print(args.output)
    return 0


def cmd_validate(args: argparse.Namespace) -> int:
    scope = load_scope(args.scope)
    result = {"valid": True, "program": scope.program, "in_scope": len(scope.in_scope), "out_of_scope": len(scope.out_of_scope), "rules": len(scope.rules)}
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print(f"VALID: {scope.program} ({result['in_scope']} in-scope, {result['out_of_scope']} out-of-scope, {result['rules']} rules)")
    return 0


def cmd_check(args: argparse.Namespace) -> int:
    scope = load_scope(args.scope)
    text = TEXT[args.lang]
    results = []
    all_ok = True
    for value in args.urls:
        ok, pattern, reason = check_url(scope, value)
        all_ok = all_ok and ok
        results.append({"url": value, "in_scope": ok, "matched_rule": pattern, "reason": reason})
        if not args.json:
            label = text["in"] if ok else text["out"]
            detail = f"{text['matched']}: {pattern}" if pattern else text[reason]
            if reason == "blocked":
                detail = f"{text['blocked']}: {pattern}"
            print(f"{label}: {value} ({detail})")
    if args.json:
        print(json.dumps({"program": scope.program, "all_in_scope": all_ok, "results": results}, indent=2))
    return 0 if all_ok else 2


def cmd_guard(args: argparse.Namespace) -> int:
    scope = load_scope(args.scope)
    lines = [f"# Scope Guard: {scope.program}", "", "## In scope"]
    lines += [f"- `{x}`" for x in scope.in_scope] or ["- None"]
    lines += ["", "## Out of scope"]
    lines += [f"- `{x}`" for x in scope.out_of_scope] or ["- None"]
    lines += ["", "## Rules"]
    lines += [f"- {x}" for x in scope.rules] or ["- None"]
    lines += [
        "",
        "New assets found during recon are not automatically in scope.",
        "Aset baru dari recon tidak otomatis masuk scope.",
    ]
    output = "\n".join(lines) + "\n"
    if args.output:
        Path(args.output).write_text(output, encoding="utf-8")
        print(args.output)
    else:
        print(output, end="")
    return 0


def cmd_headers(args: argparse.Namespace) -> int:
    scope = load_scope(args.scope)
    ok, pattern, _ = check_url(scope, args.url)
    if not ok:
        print(f"OUT OF SCOPE: {args.url}", file=sys.stderr)
        return 2
    request = urllib.request.Request(args.url, method="HEAD", headers={"User-Agent": "ScopeGuard/1.0 passive-header-check"})
    context = ssl.create_default_context()
    try:
        with urllib.request.urlopen(request, timeout=args.timeout, context=context) as response:
            status = response.status
            headers = response.headers
            final_url = response.geturl()
    except urllib.error.HTTPError as error:
        status = error.code
        headers = error.headers
        final_url = error.geturl()
    final_ok, _, _ = check_url(scope, final_url)
    print(f"Scope rule: {pattern}")
    print(f"Final URL: {final_url}")
    print(f"Final URL in scope: {str(final_ok).lower()}")
    print(f"Status: {status}")
    for name in [
        "Strict-Transport-Security",
        "Content-Security-Policy",
        "X-Content-Type-Options",
        "Referrer-Policy",
        "Permissions-Policy",
        "X-Frame-Options",
    ]:
        print(f"{name}: {headers.get(name, 'missing')}")
    print("Note: one HEAD request only. Missing headers alone may not be a valid bounty finding.")
    return 0 if final_ok else 2


def cmd_report(args: argparse.Namespace) -> int:
    title = args.title or "Finding title"
    if args.lang == "id":
        body = f"""# {title}

## Scope
- Program:
- Aset in-scope:
- Akun uji sendiri:

## Ringkasan
Jelaskan celah dan dampaknya dalam 2 sampai 4 kalimat.

## Langkah reproduksi
1.
2.
3.

## Bukti minimal
Lampirkan hanya bukti dengan data dummy. Berhenti sebelum data orang lain.

## Dampak

## Akar masalah

## Rekomendasi perbaikan

## Detection dan prevention

## Batas pengujian
Jelaskan hal yang sengaja tidak diuji.
"""
    else:
        body = f"""# {title}

## Scope
- Program:
- In-scope asset:
- Own test account:

## Summary
Explain the flaw and impact in 2 to 4 sentences.

## Steps to reproduce
1.
2.
3.

## Minimal proof
Attach dummy-data proof only. Stop before other people's data.

## Impact

## Root cause

## Recommended fix

## Detection and prevention

## Testing limits
Explain what was intentionally not tested.
"""
    if args.output:
        Path(args.output).write_text(body, encoding="utf-8")
        print(args.output)
    else:
        print(body, end="")
    return 0


def cmd_checklist(args: argparse.Namespace) -> int:
    items = {
        "en": [
            "Written scope checked before recon",
            "Own test accounts and dummy objects only",
            "Low request rate with logs",
            "Stopped at minimal proof",
            "No other people's personal data copied",
            "Manual verification completed",
            "Impact, root cause, fix, detection, and limits documented",
            "Account owner reviewed before submission",
        ],
        "id": [
            "Scope tertulis dicek sebelum recon",
            "Hanya akun uji sendiri dan objek dummy",
            "Rate request rendah dan log lengkap",
            "Berhenti pada bukti minimal",
            "Tidak menyalin data pribadi orang lain",
            "Verifikasi manual selesai",
            "Dampak, akar masalah, perbaikan, detection, dan batas pengujian terdokumentasi",
            "Pemilik akun memeriksa sebelum submit",
        ],
    }[args.lang]
    print(f"# {TEXT[args.lang]['checklist']}")
    for item in items:
        print(f"- [ ] {item}")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="scopeguard", description="Scope safety for authorized bug bounty work / Keamanan scope bug bounty resmi")
    sub = parser.add_subparsers(dest="command", required=True)

    p = sub.add_parser("init", help="Create a scope file")
    p.add_argument("--program", required=True)
    p.add_argument("--in-scope", action="append", required=True, help="Host or wildcard, repeatable")
    p.add_argument("--out-of-scope", action="append", default=[])
    p.add_argument("-o", "--output", default="scope.json")
    p.set_defaults(func=cmd_init)

    p = sub.add_parser("check", help="Check URLs against a scope file")
    p.add_argument("scope")
    p.add_argument("urls", nargs="+")
    p.add_argument("--lang", choices=["en", "id"], default="en")
    p.add_argument("--json", action="store_true", help="Machine-readable JSON output")
    p.set_defaults(func=cmd_check)

    p = sub.add_parser("validate", help="Validate a scope file with friendly errors")
    p.add_argument("scope")
    p.add_argument("--json", action="store_true", help="Machine-readable JSON output")
    p.set_defaults(func=cmd_validate)

    p = sub.add_parser("guard", help="Generate a readable scope guard")
    p.add_argument("scope")
    p.add_argument("-o", "--output")
    p.set_defaults(func=cmd_guard)

    p = sub.add_parser("headers", help="One passive HEAD request for an in-scope URL")
    p.add_argument("scope")
    p.add_argument("url")
    p.add_argument("--timeout", type=float, default=10)
    p.set_defaults(func=cmd_headers)

    p = sub.add_parser("report", help="Generate a report template")
    p.add_argument("--title")
    p.add_argument("--lang", choices=["en", "id"], default="en")
    p.add_argument("-o", "--output")
    p.set_defaults(func=cmd_report)

    p = sub.add_parser("web", help="Local responsive web UI for PC and Android (Termux)")
    p.add_argument("--host", default="127.0.0.1")
    p.add_argument("--port", type=int, default=8765)
    p.set_defaults(func=lambda a: __import__("scopeguard.web", fromlist=["serve"]).serve(a.host, a.port))

    p = sub.add_parser("checklist", help="Print a minimal-proof checklist")
    p.add_argument("--lang", choices=["en", "id"], default="en")
    p.set_defaults(func=cmd_checklist)
    return parser


def main() -> int:
    args = build_parser().parse_args()
    try:
        return args.func(args)
    except ScopeError as error:
        print(f"ERROR: {error}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
