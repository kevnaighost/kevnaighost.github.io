from scopeguard.cli import Scope, check_url, validate_scope_data


def test_wildcard_matches_subdomain_only():
    scope = Scope("demo", ["*.example.test"], [], [])
    assert check_url(scope, "https://app.example.test/login")[0]
    assert not check_url(scope, "https://example.test/login")[0]


def test_out_of_scope_wins():
    scope = Scope("demo", ["*.example.test"], ["admin.example.test"], [])
    assert not check_url(scope, "https://admin.example.test")[0]


def test_exact_host():
    scope = Scope("demo", ["app.example.test"], [], [])
    assert check_url(scope, "app.example.test/path")[0]
    assert not check_url(scope, "https://evilapp.example.test")[0]


def test_api_path_and_billing_exclusion():
    scope = Scope("demo", ["*.example.com"], ["*.example.com/billing/*"], [])
    assert check_url(scope, "https://app.example.com/api/users")[0]
    assert not check_url(scope, "https://app.example.com/billing/invoice")[0]


def test_scheme_and_port():
    scope = Scope("demo", ["https://api.example.com:8443/v1/*"], [], [])
    assert check_url(scope, "https://api.example.com:8443/v1/users")[0]
    assert not check_url(scope, "http://api.example.com:8443/v1/users")[0]
    assert not check_url(scope, "https://api.example.com/v1/users")[0]


def test_validate_scope_data_accepts_universal_scope():
    assert validate_scope_data({"program": "Demo", "in_scope": ["*.example.test"], "out_of_scope": [], "rules": []}) == []


def test_validate_scope_data_reports_friendly_errors():
    errors = validate_scope_data({"program": "", "in_scope": [], "out_of_scope": "admin", "rules": [1]})
    assert len(errors) == 4


def test_validate_scope_data_rejects_overlap():
    errors = validate_scope_data({"program": "Demo", "in_scope": ["app.example.test"], "out_of_scope": ["app.example.test"]})
    assert errors and "same rule" in errors[0]


def test_web_api_check_in_and_out():
    from scopeguard.web import api_check
    scope = '{"program":"Demo","in_scope":["*.example.test"],"out_of_scope":["admin.example.test"]}'
    assert api_check({"scope": scope, "url": "https://app.example.test"})["in_scope"]
    assert not api_check({"scope": scope, "url": "https://admin.example.test"})["in_scope"]
    assert "error" in api_check({"scope": "{bad json", "url": "https://app.example.test"})


def test_presets_import_export_roundtrip():
    from scopeguard.features import export_scope, get_preset, parse_import_text
    preset = get_preset("api")
    assert preset["in_scope"] == ["https://api.example.test/v1/*"]
    imported = parse_import_text("*.example.test\n-admin.example.test\nrule: own accounts only\n")
    assert imported["in_scope"] == ["*.example.test"]
    assert imported["out_of_scope"] == ["admin.example.test"]
    assert "admin.example.test" in export_scope(imported, "csv")
    assert "Scope Guard" in export_scope(imported, "md")
    again = parse_import_text(export_scope(imported, "txt"))
    assert again["in_scope"] == imported["in_scope"]


def test_web_api_v1_batch_validate_import_export():
    from scopeguard.web import api_batch, api_export, api_import, api_presets, api_validate
    scope = {"program": "Demo", "in_scope": ["*.example.test"], "out_of_scope": ["admin.example.test"]}
    assert api_validate({"scope": scope})["valid"]
    batch = api_batch({"scope": scope, "urls": ["https://app.example.test", "https://admin.example.test"]})
    assert batch["count"] == 2 and not batch["all_in_scope"]
    assert "api" in api_presets()["presets"]
    assert api_import({"text": "app.example.test"})["scope"]["in_scope"] == ["app.example.test"]
    assert "in,*.example.test" in api_export({"scope": scope, "format": "csv"})["text"]


def test_history_append_and_read(tmp_path):
    from scopeguard.features import append_history, read_history
    path = str(tmp_path / "history.jsonl")
    append_history(path, [{"url": "https://app.example.test", "in_scope": True, "reason": "matched"}])
    rows = read_history(path)
    assert len(rows) == 1 and rows[0]["in_scope"] is True and "time" in rows[0]


def test_version_is_101():
    import scopeguard
    assert scopeguard.__version__ == "1.0.1"
