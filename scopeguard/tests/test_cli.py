from scopeguard.cli import Scope, check_url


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
