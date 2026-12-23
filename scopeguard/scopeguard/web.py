"""Local responsive web UI for ScopeGuard (PC + Android, no external server).

Run: python -m scopeguard web [--host 127.0.0.1] [--port 8765]
Then open the printed URL in any browser on the same device.
On Android/Termux this works exactly the same way.
"""
from __future__ import annotations

import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

from . import __version__
from .cli import Scope, check_url, validate_scope_data
from .features import export_scope, get_preset, parse_import_text, preset_names

PAGE = """<!doctype html>
<html lang="id"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>ScopeGuard — Tetap di dalam scope</title>
<style>
:root{--bg:#0b1020;--card:#151b33;--text:#eef1ff;--muted:#aab3d6;--accent:#ffd60a;--ok:#2ee66b;--bad:#ff5d5d}
*{box-sizing:border-box}body{margin:0;font-family:system-ui,-apple-system,Segoe UI,Roboto,sans-serif;background:var(--bg);color:var(--text)}
.wrap{max-width:880px;margin:0 auto;padding:20px 16px 48px}
h1{font-size:clamp(28px,6vw,44px);margin:8px 0 4px}h1 span{color:var(--accent)}
.sub{color:var(--muted);margin:0 0 20px;line-height:1.5}
.card{background:var(--card);border:1px solid #26305a;border-radius:16px;padding:18px;margin:14px 0}
label{display:block;font-weight:600;margin:12px 0 6px}
textarea,input,select{width:100%;padding:12px;border-radius:10px;border:1px solid #33407a;background:#0e1430;color:var(--text);font-size:16px}
textarea{min-height:150px;font-family:ui-monospace,Consolas,monospace;font-size:14px}
button{background:var(--accent);color:#111;border:0;border-radius:12px;padding:14px 20px;font-size:16px;font-weight:700;cursor:pointer;width:100%;margin-top:16px}
button:active{transform:scale(.99)}
#result{white-space:pre-wrap;word-break:break-word;background:#0e1430;border-radius:12px;padding:14px;margin-top:14px;display:none;line-height:1.55}
.ok{color:var(--ok);font-weight:700}.bad{color:var(--bad);font-weight:700}
.small{color:var(--muted);font-size:14px;line-height:1.55}
@media(min-width:700px){button{width:auto}}
</style></head><body><div class="wrap">
<h1>Scope<span>Guard</span></h1>
<p class="sub">Tetap di dalam scope. Buktikan dampak dengan bukti minimal.<br>
Stay in scope. Prove impact with minimal evidence. Works on PC and Android, fully local.</p>
<div class="card">
<label for="scope">Scope JSON (dari aturan program resmi / from official program rules)</label>
<textarea id="scope">{
  "program": "Example Official Bug Bounty",
  "in_scope": ["*.example.test"],
  "out_of_scope": ["admin.example.test"],
  "rules": ["Use only your own test accounts and dummy objects."]
}</textarea>
<label for="preset">Preset template (contoh, bukan izin / template only, not permission)</label>
<select id="preset"><option value="">— pilih preset / choose preset —</option></select>
<label for="url">URL yang mau dicek / URL to check</label>
<input id="url" value="https://app.example.test/login" inputmode="url">
<label for="lang">Bahasa / Language</label>
<select id="lang"><option value="id">Bahasa Indonesia</option><option value="en">English</option></select>
<button id="go">Cek scope / Check scope</button>
<button id="exportmd" type="button">Export scope guard (.md)</button>
<button id="historybtn" type="button">Riwayat lokal / Local history</button>
<div id="result"></div>
</div>
<div class="card"><p class="small">ScopeGuard tidak memberi izin menguji apa pun. Selalu baca scope dan aturan
program resmi terlebih dahulu. Aset baru dari recon tidak otomatis masuk scope.
Berhenti pada bukti minimal dan berhenti bila data pribadi orang lain muncul.<br><br>
ScopeGuard does not grant permission to test anything. Always read the official
program scope and rules first.</p></div>
</div>
<script>
const $=id=>document.getElementById(id);
$("go").onclick=async()=>{
  const box=$("result");box.style.display="block";box.textContent="...";
  try{
    const r=await fetch("/api/check",{method:"POST",headers:{"Content-Type":"application/json"},
      body:JSON.stringify({scope:$("scope").value,url:$("url").value,lang:$("lang").value})});
    const d=await r.json();
    if(d.error){box.innerHTML='<span class="bad">ERROR</span>\\n'+d.error;return;}
    const id=$("lang").value==="id";
    box.innerHTML=(d.in_scope?'<span class="ok">'+(id?"DALAM SCOPE":"IN SCOPE")+'</span>'
      :'<span class="bad">'+(id?"DI LUAR SCOPE":"OUT OF SCOPE")+'</span>')
      +"\\n"+d.url+"\\n"+(id?"Aturan yang cocok: ":"Matched rule: ")+(d.matched_rule||"-")
      +"\\n"+(id?"Alasan: ":"Reason: ")+d.reason+"\\nProgram: "+d.program;
  }catch(e){box.textContent="Error: "+e;}
};
fetch("/api/v1/presets").then(r=>r.json()).then(d=>{
  window._presets=d.presets;
  for(const n of Object.keys(d.presets)){const o=document.createElement("option");o.value=n;o.textContent=n;$("preset").appendChild(o);}
}).catch(()=>{});
$("preset").onchange=()=>{const n=$("preset").value;if(n&&window._presets)$("scope").value=JSON.stringify(window._presets[n],null,2);};
$("exportmd").onclick=async()=>{
  const r=await fetch("/api/v1/export",{method:"POST",headers:{"Content-Type":"application/json"},
    body:JSON.stringify({scope:$("scope").value,format:"md"})});
  const d=await r.json();const box=$("result");box.style.display="block";
  box.textContent=d.error?("ERROR\n"+d.error):d.text;
};
const _oldGo=$("go").onclick;
$("go").onclick=async()=>{await _oldGo();
  try{const h=JSON.parse(localStorage.getItem("scopeguard-history")||"[]");
  h.push({time:new Date().toISOString(),url:$("url").value});localStorage.setItem("scopeguard-history",JSON.stringify(h.slice(-50)));}catch(e){}
};
$("historybtn").onclick=()=>{const box=$("result");box.style.display="block";
  try{const h=JSON.parse(localStorage.getItem("scopeguard-history")||"[]");
  box.textContent=h.length?h.map(x=>x.time+"  "+x.url).join("\n"):"Belum ada riwayat / No history yet";}catch(e){box.textContent="Error: "+e;}
};
</script></body></html>
"""


def api_check(payload: dict) -> dict:
    """Pure logic behind POST /api/check (unit-testable without a server)."""
    raw_scope = payload.get("scope", "")
    url = str(payload.get("url", "")).strip()
    try:
        data = json.loads(raw_scope) if isinstance(raw_scope, str) else raw_scope
    except json.JSONDecodeError as error:
        return {"error": f"invalid scope JSON: line {error.lineno}, column {error.colno}"}
    errors = validate_scope_data(data)
    if errors:
        return {"error": "invalid scope file: " + "; ".join(errors)}
    if not url:
        return {"error": "url is required"}
    scope = Scope(
        program=data["program"].strip(),
        in_scope=[x.strip().lower() for x in data.get("in_scope", [])],
        out_of_scope=[x.strip().lower() for x in data.get("out_of_scope", [])],
        rules=[x.strip() for x in data.get("rules", [])],
    )
    ok, pattern, reason = check_url(scope, url)
    return {"program": scope.program, "url": url, "in_scope": ok,
            "matched_rule": pattern, "reason": reason}


def _scope_from_payload(payload: dict):
    raw = payload.get("scope", "")
    try:
        data = json.loads(raw) if isinstance(raw, str) else raw
    except json.JSONDecodeError as error:
        return None, {"error": f"invalid scope JSON: line {error.lineno}, column {error.colno}"}
    errors = validate_scope_data(data)
    if errors:
        return None, {"error": "invalid scope file: " + "; ".join(errors)}
    scope = Scope(program=data["program"].strip(),
                  in_scope=[x.strip().lower() for x in data.get("in_scope", [])],
                  out_of_scope=[x.strip().lower() for x in data.get("out_of_scope", [])],
                  rules=[x.strip() for x in data.get("rules", [])])
    return (scope, data), None


def api_validate(payload: dict) -> dict:
    parsed, error = _scope_from_payload(payload)
    if error:
        return error
    scope, _ = parsed
    return {"valid": True, "program": scope.program, "in_scope": len(scope.in_scope),
            "out_of_scope": len(scope.out_of_scope), "rules": len(scope.rules)}


def api_batch(payload: dict) -> dict:
    parsed, error = _scope_from_payload(payload)
    if error:
        return error
    scope, _ = parsed
    urls = payload.get("urls") or []
    if isinstance(urls, str):
        urls = [ln.strip() for ln in urls.splitlines() if ln.strip()]
    results = []
    for url in urls[:500]:
        ok, pattern, reason = check_url(scope, str(url))
        results.append({"url": str(url), "in_scope": ok, "matched_rule": pattern, "reason": reason})
    return {"program": scope.program, "count": len(results),
            "all_in_scope": all(r["in_scope"] for r in results), "results": results}


def api_import(payload: dict) -> dict:
    try:
        data = parse_import_text(str(payload.get("text", "")),
                                 program=str(payload.get("program") or "Imported Scope"))
    except (ValueError, json.JSONDecodeError) as error:
        return {"error": f"import failed: {error}"}
    errors = validate_scope_data(data)
    return {"error": "invalid imported scope: " + "; ".join(errors)} if errors else {"scope": data}


def api_export(payload: dict) -> dict:
    parsed, error = _scope_from_payload(payload)
    if error:
        return error
    _, data = parsed
    try:
        return {"format": payload.get("format", "md"),
                "text": export_scope(data, str(payload.get("format", "md")))}
    except ValueError as error:
        return {"error": str(error)}


def api_presets() -> dict:
    return {"presets": {name: get_preset(name) for name in preset_names()}}


def api_guard(payload: dict) -> dict:
    return api_export({**payload, "format": "md"})


class Handler(BaseHTTPRequestHandler):
    def log_message(self, *args):  # keep terminal clean
        pass

    def _send(self, code: int, body: bytes, content_type: str) -> None:
        self.send_response(code)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self) -> None:
        if self.path in ("/", "/index.html"):
            self._send(200, PAGE.encode("utf-8"), "text/html; charset=utf-8")
        elif self.path == "/health":
            self._send(200, json.dumps({"ok": True, "version": __version__}).encode(), "application/json")
        elif self.path in ("/api/v1/presets", "/api/presets"):
            self._send(200, json.dumps(api_presets()).encode(), "application/json")
        elif self.path in ("/api/v1/version", "/api/version"):
            self._send(200, json.dumps({"name": "scopeguard", "version": __version__}).encode(), "application/json")
        else:
            self._send(404, b"not found", "text/plain")

    def do_POST(self) -> None:
        routes = {"/api/check": api_check, "/api/v1/check": api_check,
                  "/api/v1/batch": api_batch, "/api/batch": api_batch,
                  "/api/v1/validate": api_validate, "/api/validate": api_validate,
                  "/api/v1/import": api_import, "/api/import": api_import,
                  "/api/v1/export": api_export, "/api/export": api_export,
                  "/api/v1/guard": api_guard, "/api/guard": api_guard}
        handler = routes.get(self.path)
        if handler is None:
            self._send(404, b"not found", "text/plain")
            return
        length = min(int(self.headers.get("Content-Length") or 0), 1_000_000)
        try:
            payload = json.loads(self.rfile.read(length) or b"{}")
        except json.JSONDecodeError:
            payload = {}
        result = handler(payload if isinstance(payload, dict) else {})
        self._send(200, json.dumps(result).encode("utf-8"), "application/json")


def serve(host: str = "127.0.0.1", port: int = 8765) -> int:
    server = ThreadingHTTPServer((host, port), Handler)
    print(f"ScopeGuard web UI: http://{host}:{port}/  (Ctrl+C to stop)")
    print("Buka alamat itu di browser PC atau Android kamu.")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    return 0
