# Clear PyAutoMind's pending-release lines automatically after each release

Type: feature
Target: pyautomind
Repos:
- PyAutoMind
- PyAutoHands
- PyAutoHeart
Autonomy: human-required
Consequence: judge
Filed: 2026-12-18
Issued: 2026-12-18
Issue: https://github.com/PyAutoLabs/PyAutoMind/issues/639

## Request (verbatim, human 2026-12-18)

> work out why Mind was not updated

then "Plan the fix" and "Approve the plan".

## Approved plan
1. New PyAutoMind workflow `release_clear.yml`: `workflow_dispatch` (version, dry_run) plus a daily backstop against `latest`. Runs `scripts/lifecycle.py clear-released --version <v> --apply`, renders the dashboard with Brain's intake, commits and pushes to main with a rebase-retry loop, the same way `dashboard_refresh.yml` pushes.
2. Hands `release.yml` `clear_pending_release_labels`: after the labels, dispatch the Mind workflow with the version (mint adds `permission-actions: write` on PyAutoMind); fix the summary text.
3. Mind `REFERENCE.md` and Heart `skills/review_release/review_release.md` step 6: the clear is automatic; step 6 checks it ran.

Tests: dry-run and apply against 2026.12.18.1 must both change nothing; workflow lint.
