Shipped: the nightly release starts at 02:00 UTC from a Cloudflare timer, with GitHub's schedule as the backup. Merged on the human's "Merge both" and deployed by the human on 2026-12-17.

## Merged
- PyAutoBrain#861 (bd07411e): `nightly_timer/` Worker and guide, `nightly-release-backup.yml` + `nightly_backup.py`, the `trigger` input, the `NIGHTLY_RELEASES` pause covering timer and backup runs, and the standing grant's named starters in `AUTONOMY.md`.
- PyAutoHands#355 (b06aed06): the nightly design doc.
- PyAutoMind: the timer token in `policy/github_tokens.md`.

## Evidence
- Live test 2026-12-17: the Worker, set to 21:00 UTC, started Brain run 50156436305 at 21:00:14. It was marked `timer` and stopped at "already released today"; no release was dispatched. The human then redeployed the 02:00 schedule.
- The first real 02:00 start (2026-12-18) had not happened at close-out.

## Traps
- A workflow `run-name` replaces the `name` in GitHub's runs API, which Heart matches "Nightly Release" on. Automatic runs are marked by the step "Started automatically" instead.
- `wrangler secret put <NAME>` takes the name on the command line and asks for the value. The first token was typed as the name, which Cloudflare shows openly; it was regenerated and the bad entry deleted.

## Original prompt

# Start the nightly release at 02:00 UTC with an external timer

Type: feature
Target: pyautobrain
Repos:
- PyAutoBrain
- PyAutoHands
- PyAutoMind
Autonomy: human-required
Consequence: judge
Filed: 2026-12-17
Issued: 2026-12-17
Issue: https://github.com/PyAutoLabs/PyAutoBrain/issues/860

## Request (verbatim, human 2026-12-17)

> can you fix the start time so it happens at 02:00 and thus undo the drift?
