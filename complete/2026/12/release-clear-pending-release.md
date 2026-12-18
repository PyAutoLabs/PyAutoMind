Shipped: PyAutoMind's `pending-release:` lines are cleared automatically after every release. Merged on the human's "Merge all three" on 2026-12-18.

## Merged
- PyAutoMind#640 (e82d11b85): `release_clear.yml` (dispatch with version + dry_run, daily 05:47 UTC backstop against `latest`, rebase-free retry push, Pages dispatch); `REFERENCE.md` "The pending-release chain"; token policy row; spawn rule 9c drops it from the template.
- PyAutoHands#356 (82896d6cb): the release's `clear_pending_release_labels` job dispatches it after a live publish, from a PyAutoMind-only mint with Actions write.
- PyAutoHeart#405 (619810f9e): `/review_release` step 6 checks the automatic clear; manual sweep is the fallback.

## Evidence
- Before: 42 released lines piled up because only the manual step 6 cleared them and nightly releases never run it; cleared by hand in 39e8fabb.
- After merge: release_clear runs 50262358686 (dry run) and 50262493586 (real) against 2026.12.18.1 both succeeded and found 0 lines; nothing pushed.
- Not yet seen: a dispatch from a real release (first chance: the 2026-12-19 02:00 nightly).

## Traps
- Lines below a record's `## Original prompt` heading are ignored by the clear and the dashboard alike; five October lines sat there unseen.
- Every new PyAutoMind workflow needs a spawn rule (scripts/spawn.py + docs/pyautobrain/spawn_spec.md) or the Spawn Drift privacy check fails.

## Original prompt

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
