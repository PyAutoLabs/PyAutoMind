## adaptation-verdict-review-fixes
- completed: 2026-12-20
- issue: https://github.com/PyAutoLabs/PyAutoBrain/issues/880
- epic: autonomous-orchestrators (phase 15 follow-up)
- PRs: PyAutoLabs/PyAutoBrain#881 (6017275483), PyAutoLabs/PyAutoPulse#112 (1541ecc0db), PyAutoLabs/PyAutoInsight#54 (972f749cba)
- approved: human 2026-12-20 in chat, "fix all" (after asking for a Fable review of 15e and the brief composer); merged on the human's "Run /prm"
- review: Fable 5.2, 2 high / 4 medium / 5 low, write-up `Science/scratch/adaptation_first_campaign/fable_review_15e_composer.md`

What shipped (one line per finding):
1. `adaptation rule` and new `adaptation withdraw` refuse when `PYAUTO_SHIFT_WORKER` or `PYAUTO_SHIFT_LEDGER_DIR` is set; no in-shift queue path; `bin/shift_worker_guard.py` denies both. Comment-URL sources are fetched in the human's session and must contain the ruling verbatim; future dates refused. Also fixed: the review-comment URL form (`#discussion_rN`).
2. Composer and Cortex lookup find the boards beside a linked Mind worktree's main checkout (`git rev-parse --git-common-dir`).
3. `--status` required (CLI and API), shown beside the ruling in the verdict PR; `awaiting-compute-go` dropped; `propose` names an earlier verdict and points to `--proposal-id`.
4. `_open_pr` reuses the branch's open PR; re-runs reuse written files; a failed cross-link still returns the row op and `resume` waits for it; `withdraw` handles closed-unmerged proposal and verdict PRs; docs say the human's session applies the printed Mind op.
5. Mid-shift the tick checks the brief without campaign eligibility (`_brief.check(..., campaign_eligibility=False)`): a parked campaign removes only Adaptation's picks; Go-time `brief --check` still refuses it. No new network call in the tick.
6. Digest and ineligibility reasons look at a ruled row first.
7. Comment rulings dated the comment's UTC day; `--day` on the CLI.
8. Duplicates compared as resolved (organ, id) pairs in the composer and `brief --check`.
9. `--slug` kebab-validated; reasoning lines that look like proposal fields refused.
10. Behavioural tick test (every decision function raises), worker-refusal test, composer regression over `_main_process_brief` output.
11. `organ_check` also runs the organ's `campaigns.load`; docs match.

Witness: new `tests/test_adaptation_verdict_review_fixes.py`; 23 key code paths reverted by hand each fail their test; full Brain suite 4240 passed, 2 skipped; CI green; main-vs-branch brief replays identical; tenant firewall and skill line budget OK.

Not applied: the worker's suggested AUTONOMY.md line ("A shift worker never runs `adaptation rule` or `adaptation withdraw` … a comment-URL ruling … must contain the recorded words verbatim"); left for the human.

## Original prompt

# Adaptation verdict and composer: Fable review fixes

Type: bug
Target: PyAutoBrain
Repos:
- PyAutoBrain
- PyAutoPulse
- PyAutoInsight
Difficulty: medium
Autonomy: supervised
Priority: high
Status: active
Filed: 2026-12-20
Issued: 2026-12-20
Issue: https://github.com/PyAutoLabs/PyAutoBrain/issues/880
Epic: autonomous-orchestrators
Phase: 15
Consequence: judge
Witness: a shift-worker session cannot run `adaptation rule` (refused in code and by the guard); a fabricated or future-dated source is refused and a comment-URL ruling must appear verbatim in the fetched comment; `batch brief --new … adaptation=K --campaigns <id>` composed from a linked Mind worktree finds the boards; a parked campaign no longer stops a Growth+Adaptation brief mid-shift; each of the eleven findings has a test that fails without its fix.
Review-minutes: 30
Unattended: never
Lane: any

## Why

The human asked for an independent Fable 5.2 review of phase 15e (PyAutoLabs/PyAutoBrain#876, PyAutoLabs/PyAutoPulse#111, PyAutoLabs/PyAutoInsight#53) and the brief composer (PyAutoLabs/PyAutoBrain#879), then said "fix all" (chat 2026-12-20). Write-up: `Science/scratch/adaptation_first_campaign/fable_review_15e_composer.md`.

## Findings to fix

1. HIGH `rule()` runs in a shift worker and its source is forgeable: refuse when `PYAUTO_SHIFT_WORKER` or `PYAUTO_SHIFT_LEDGER_DIR` is set and drop the in-shift queue path; add `adaptation rule` to `bin/shift_worker_guard.py`; for a comment-URL source fetch the comment and require `--ruling` verbatim in it; refuse a chat date in the future.
2. HIGH composer resolves boards beside `--mind`, so `/shift`'s temporary Mind worktree refuses every campaign: resolve boards from the worktree's main checkout (`git rev-parse --git-common-dir`) or the workspace root; test with a real linked worktree.
3. MEDIUM `--status` defaults to `active`: make it required, show it beside the ruling in the verdict PR body, drop `awaiting-compute-go` from the allowed set, and have `propose` name an existing verdict instead of "already exists".
4. MEDIUM partial failures strand a campaign: restore or make `propose`/`rule` re-runs idempotent after `_open_pr` failure (reuse files, find the open PR by branch); build the row op once the verdict PR exists even if a cross-link PR fails; add a withdraw path for a closed-unmerged proposal or verdict PR; document who applies the Mind op outside a shift.
5. MEDIUM a parked campaign stops a whole Growth+Adaptation brief mid-shift: campaign eligibility is a Go-time check; mid-shift a parked campaign only gates Adaptation's picks.
6. MEDIUM digest after ruling still asks for a ruling: key on the row (a `verdict:` row says the verdict PR waits for /prm).
7. LOW comment-URL ruling dated the run day: add `--day`, default a URL ruling to the comment's date.
8. LOW `--campaigns tools,pulse:tools` accepted: compare resolved (organ, id) pairs, in `brief --check` too.
9. LOW `--slug` unvalidated; a reasoning line starting `Verdict:` blocks ruling: validate the slug with `_ID`; refuse field-looking lines in reasoning.
10. LOW weak tests: worker-refusal test; a behavioural "tick never proposes or rules" test; regression over `_main_process_brief`'s write path and printed lines.
11. LOW docs overstate validation: run the edited `campaigns.yaml` through the organ's `campaigns` loader in `organ_check`, or correct the docs (Brain CLI help, worker template, Pulse and Insight `proposals/README.md`).
