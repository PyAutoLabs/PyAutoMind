# `batch brief --check` judges merge-cap and calibration against the wrong Mind when the brief's drafts are not on main yet

Type: bug
Target: PyAutoBrain
Repos:
- PyAutoBrain
Difficulty: small
Autonomy: supervised
Priority: high
Status: draft
Filed: 2026-12-03
Consequence: judge
Witness: two new tests in the batch conductor's suite fail on today's main and pass after: (a) a maintenance brief naming one resolved judge task and one not-yet-resolved glance task, with merge-cap 5, is not refused by `check`; (b) `check` on a brief written to `<mind-worktree>/batches/<slot>.md` without `--mind` still enforces the previous record's `review-minutes-actual`; the existing suite still passes
Review-minutes: 10
Unattended: never
Lane: any

Source: launching maintenance shift 2026-12-03-pm (PyAutoMind#618) from chat. The human asked for merge-cap 10. (The 2026-11-30-pm shift's forced merge-cap 0 was legitimate: once the Hands tasks were dropped, every remaining task really was judge.)

`unattended: never` because this is the launch gate itself, i.e. the shift's own code (organ rule).

## What happened

The documented launch flow (`skills/batch/reference.md`, "Launching a shift brief"; `agents/conductors/batch/AGENTS.md`, "The maintenance brief") is: `batch brief --new <slot> --maintenance --live --out <mind-worktree>/batches/<slot>.md --mind <mind-worktree> --home …`, then `batch brief --check <record>`, then push. The maintenance writer files new generated drafts into the worktree, uncommitted, and the brief names them.

1. **merge-cap false refusal.** `brief --check <record>` with no `--mind` resolves named tasks against the canonical Mind checkout, where the just-filed drafts do not exist yet. In `agents/conductors/batch/_brief.py` (~lines 600-615) an unresolved task only warns and is left out of `tiers`. The test `cap and tiers and all(t == "judge" for t in tiers) and backlog == "none"` then sees only the resolved judge tasks and refuses: `brief.merge-cap: 10 but every named task is judge and backlog: none — nothing this shift may merge unattended; set 0`. The brief actually named a new **glance** task (`maint_escapes_autogalaxy_workspace_…`), which may merge unattended.
2. **Calibration gate silently skipped.** In the same no-`--mind` run, the `review-minutes-actual` gate (`if path.parent.resolve() == (mind / "batches").resolve()`) did not fire, because the record lives in the worktree, not the canonical checkout. Re-running with `--mind <worktree>` surfaced `review-minutes-actual: missing on the previous record 2026-11-30-pm.md`. So the same brief got REFUSED for one reason or the other depending on `--mind`, and the default run passed a gate it should have held.

## Suggested fix (planner decides)

- When the record sits in a `batches/` directory of a Mind checkout (worktree or canonical), default `mind` to that checkout for `check`, so tasks, tiers and the previous record are all read from the same tree the brief will be pushed from.
- In the merge-cap rule, refuse only when **every** named task resolved and is judge (`len(tiers) == len(tasks)`); with any unresolved task, warn instead of refusing.
- Optionally: have `brief --new --out` run the calibration gate before it creates the shift issue, so a missing `review-minutes-actual` is caught before a GitHub issue exists.
- Update `skills/batch/reference.md` if the check invocation changes.

## Also seen at the same launch (context, not in scope)

After the push the watcher idled with "pushed, but the Mind checkout is behind" until the canonical PyAutoMind checkout was fast-forwarded by hand. This is documented in the launch steps, but it adds a manual step to every chat launch. A separate draft could make `brief`'s launch step do that fast-forward when the checkout is clean.

<!-- filed 2026-12-03 from the 2026-12-03-pm maintenance launch chat, at the human's request -->
