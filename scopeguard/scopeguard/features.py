"""ScopeGuard 1.0.1 major features: presets, import/export, batch, history.

All local and offline. Presets are templates only; they never grant
permission to test any real website. Always copy the official program scope.
"""
from __future__ import annotations

import csv
import io
import json
from datetime import datetime, timezone
from pathlib import Path

PRESETS: dict[str, dict] = {
    "web-app": {
        "program": "Example Web App Bug Bounty",
        "in_scope": ["app.example.test", "www.example.test"],
        "out_of_scope": ["admin.example.test", "*.example.test/billing/*"],
        "rules": ["Use only your own test accounts and dummy objects.",
                  "Keep request rate low and stop at minimal proof."],
    },
    "wildcard": {
        "program": "Example Wildcard Bug Bounty",
        "in_scope": ["*.example.test"],
        "out_of_scope": ["admin.example.test", "mail.example.test"],
        "rules": ["New subdomains from recon are not automatically in scope.",
                  "Stop if other people's personal data appears."],
    },
    "api": {
        "program": "Example API Bug Bounty",
        "in_scope": ["https://api.example.test/v1/*"],
        "out_of_scope": ["https://api.example.test/v1/admin/*"],
        "rules": ["Use two tester-owned accounts for BOLA checks.",
                  "Do not export or enumerate other people's data."],
    },
    "government": {
        "program": "Example Government Bug Bounty",
        "in_scope": ["*.example.go.id"],
        "out_of_scope": ["sso.example.go.id", "payment.example.go.id"],
        "rules": ["Read the official program page before any testing.",
                  "Do not publish before disclosure permission."],
    },
}


def preset_names() -> list[str]:
    return sorted(PRESETS)


def get_preset(name: str) -> dict:
    if name not in PRESETS:
        raise ValueError(f"unknown preset '{name}'; choose: {', '.join(preset_names())}")
    return json.loads(json.dumps(PRESETS[name]))  # deep copy


def parse_import_text(text: str, program: str = "Imported Scope") -> dict:
    """Import scope from plain lines, CSV, or JSON text.

    Plain lines: one rule per line; prefix with '-' or '!' for out-of-scope;
    '#' starts a comment. CSV: columns type,rule where type is in/out/rule.
    """
    text = text.strip()
    if not text:
        raise ValueError("import text is empty")
    if text.startswith("{"):
        data = json.loads(text)
        if not isinstance(data, dict):
            raise ValueError("JSON import must be an object")
        return data
    in_scope: list[str] = []
    out_scope: list[str] = []
    rules: list[str] = []
    lines = [ln.strip() for ln in text.splitlines() if ln.strip() and not ln.strip().startswith("#")]
    if lines and "," in lines[0] and lines[0].lower().startswith(("type", "kind", "scope")):
        for row in csv.DictReader(io.StringIO(text)):
            kind = (row.get("type") or row.get("kind") or row.get("scope") or "").strip().lower()
            rule = (row.get("rule") or row.get("value") or "").strip()
            if not rule:
                continue
            if kind in ("out", "out_of_scope", "exclude"):
                out_scope.append(rule)
            elif kind in ("rule", "rules", "note"):
                rules.append(rule)
            else:
                in_scope.append(rule)
    else:
        for line in lines:
            if line.startswith(("-", "!")):
                out_scope.append(line[1:].strip())
            elif line.lower().startswith("rule:"):
                rules.append(line[5:].strip())
            else:
                in_scope.append(line)
    if not in_scope:
        raise ValueError("import contains no in-scope rules")
    return {"program": program, "in_scope": in_scope,
            "out_of_scope": out_scope, "rules": rules}


def export_scope(data: dict, fmt: str) -> str:
    fmt = fmt.lower()
    if fmt == "json":
        return json.dumps(data, indent=2) + "\n"
    if fmt == "txt":
        lines = [f"# {data.get('program','Scope')}"]
        lines += list(data.get("in_scope", []))
        lines += ["-" + x for x in data.get("out_of_scope", [])]
        lines += ["rule: " + x for x in data.get("rules", [])]
        return "\n".join(lines) + "\n"
    if fmt == "csv":
        out = io.StringIO()
        writer = csv.writer(out)
        writer.writerow(["type", "rule"])
        for x in data.get("in_scope", []):
            writer.writerow(["in", x])
        for x in data.get("out_of_scope", []):
            writer.writerow(["out", x])
        for x in data.get("rules", []):
            writer.writerow(["rule", x])
        return out.getvalue()
    if fmt in ("md", "markdown"):
        lines = [f"# Scope Guard: {data.get('program','Scope')}", "", "## In scope"]
        lines += [f"- `{x}`" for x in data.get("in_scope", [])] or ["- None"]
        lines += ["", "## Out of scope"]
        lines += [f"- `{x}`" for x in data.get("out_of_scope", [])] or ["- None"]
        lines += ["", "## Rules"]
        lines += [f"- {x}" for x in data.get("rules", [])] or ["- None"]
        return "\n".join(lines) + "\n"
    raise ValueError("format must be json, txt, csv, or md")


def append_history(path: str, entries: list[dict]) -> None:
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now(timezone.utc).isoformat()
    with target.open("a", encoding="utf-8") as handle:
        for entry in entries:
            handle.write(json.dumps({"time": stamp, **entry}) + "\n")


def read_history(path: str, limit: int = 50) -> list[dict]:
    target = Path(path)
    if not target.exists():
        return []
    rows = []
    for line in target.read_text(encoding="utf-8").splitlines():
        if line.strip():
            try:
                rows.append(json.loads(line))
            except json.JSONDecodeError:
                continue
    return rows[-limit:]
