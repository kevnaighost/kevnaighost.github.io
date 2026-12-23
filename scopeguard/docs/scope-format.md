# Universal Scope Format / Format Scope Universal

ScopeGuard works with any website or program because the scope is data, not hard-coded targets. It checks whether a URL matches the written scope you provide. It never grants permission to test a website.

ScopeGuard dapat dipakai untuk website atau program apa pun karena scope adalah data, bukan target yang ditanam di kode. Tools ini memeriksa apakah URL cocok dengan scope tertulis yang kamu berikan. Tools ini tidak pernah memberi izin menguji website.

## Pattern types / Jenis pola

| Pattern | Meaning |
| --- | --- |
| `example.com` | Exact domain and all paths |
| `*.example.com` | Subdomains only, not the root domain |
| `https://app.example.com` | HTTPS only |
| `app.example.com/api/*` | API path prefix |
| `https://api.example.com:8443/v1/*` | Scheme, host, port, and API path |
| `*.example.com/admin/*` | Admin path on any subdomain |

Out-of-scope patterns always win over in-scope patterns.

Pola out-of-scope selalu menang atas pola in-scope.

## Full example

```json
{
  "program": "Any Official Program",
  "in_scope": [
    "*.example.com",
    "https://app.example.com/api/*",
    "mobile-api.example.com/v2/*"
  ],
  "out_of_scope": [
    "admin.example.com",
    "*.example.com/billing/*",
    "payments.example.com"
  ],
  "rules": [
    "Use only your own test accounts and dummy objects.",
    "Keep request rate low and stop at minimal proof."
  ]
}
```

## Important limits

- A matching URL is not permission by itself. The official program, ownership, or written authorization decides permission.
- Redirects can leave scope. The `headers` command checks the final URL again.
- Mobile apps, IP ranges, source code, and cloud assets should be listed in rules or separate scope files until native matchers are added.
