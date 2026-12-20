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
