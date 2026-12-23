# Contributing

Thank you for helping ScopeGuard stay useful and safe.

## Good contributions

- Scope matching fixes with tests.
- Indonesian or English documentation improvements.
- New examples using reserved domains such as `example.com` or `example.test`.
- Safer passive checks with clear rate limits.
- Report templates and checklists.

## Not accepted

- Exploit payloads, credential attacks, bypasses, or target-specific attack automation.
- Real target data, secrets, personal data, or un-disclosed findings.
- Fake stars, spam, or growth manipulation.
- Features that imply permission to test without official scope or authorization.

## Pull request process

1. Open an issue first for larger changes.
2. Add or update tests for behavior changes.
3. Run the test suite locally.
4. Explain the safety impact in the PR template.
5. Maintainer reviews scope logic, tests, documentation, and safety wording before merge.

## Review checklist

- Does out-of-scope still win?
- Can a redirect leave scope unnoticed?
- Are examples free of real targets and personal data?
- Is Indonesian and English wording clear?
- Does the change avoid granting or implying testing permission?
