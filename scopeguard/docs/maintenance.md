# Maintenance plan / Rencana perawatan

ScopeGuard grows through real use, bug reports, and reviewed pull requests. No fake stars, followers, commits, or activity.

## Rhythm

- Weekly: review new issues and pull requests; reproduce bugs before fixing.
- Every fix: add a regression test, update docs, and add a changelog entry.
- Monthly: review examples, scope-format edge cases, and dependency risk.
- Release only when behavior changes are tested and documented.
- Versions move by patch (1.0.1, 1.0.2, ...); every patch is a major
  API/feature upgrade, never cosmetic only (docs/versioning.md).

## Pull request review

1. Confirm the change keeps users inside written scope.
2. Reject exploit payloads, attack automation, and permission claims.
3. Require tests for matching, validation, or output changes.
4. Check English and Indonesian documentation stays aligned.
5. Merge only after CI passes.

## Repository focus

The main public home is `restuwew987.github.io/scopeguard`. Other repositories are improved only when they contain a real project or a clear reusable purpose; empty and duplicate repositories are documented, not spammed or deleted without the owner's decision.
