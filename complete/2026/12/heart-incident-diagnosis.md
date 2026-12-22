A first-pass, read-only diagnosis of each Heart incident: what failed, what changed since the last pass, who should look first and what to do next. Phase 4 of the `heart-recovery` epic. Merged on the human's "merge it when green", 2026-12-22.

- library-pr: https://github.com/PyAutoLabs/PyAutoBrain/pull/931
- issue: https://github.com/PyAutoLabs/PyAutoBrain/issues/926

## What shipped
- `agents/conductors/batch/_diagnose_gather.py` (all network reads, bounded) and `_diagnose.py` (pure).
- `batch incidents --diagnose [--json] [--reading FILE]`, which writes nothing. No live shift calls it.
- `established` needs a printed proof and is the only status that moves an incident. `probable` is for a package alone.

## Decision
- A PR is never called a probable cause, only a ranked suspect: that label blamed an innocent PR on a real past run. Flagged in the PR; accepted by the merge.

## Verification
- CI green (3 of 3). Full suite 5,960 passed; the one failure objects to "heart" in the worktree's folder name.
- Six independent review passes, ending CLEAN, with about 25 real past runs. A real failure and its later pass verify end to end.

## For the next phases
- Most real answers are `unknown` with tied suspects: phase 5 needs an owner and a next step without a cause.
- The live command had only met a GREEN Heart.
- Library unit-test logs name no passed test, so those incidents cannot be verified until CI publishes a results file (phase 6).
- A reverted fix counts as contained unless a merged PR says `Reverts #N`.

## Original prompt

# Heart incidents: first-pass diagnosis in code

Type: feature
Target: pyautobrain
Repos:
- PyAutoBrain
Autonomy: supervised
Consequence: judge
Unattended: never
Priority: high
Difficulty: medium
Epic: heart-recovery
Phase: 4
Issued: 2026-12-22
Witness: on the replay fixtures the known culprit PR is on the suspect list, or the result says unknown; no wrong cause is ever marked established

Phase 4 of the Homeostasis Recovery epic. Read "Approved plan (2026-12-22)" in `draft/feature/pyautobrain/heart_recovery_epic.md` first. The human merges.

Read-only. Fetch the failing run's report and artifact (Heart's saved report drops the failure class and the `verify_install` check letter), find the last passing run, list the PRs merged between them, and look for an existing task, issue or PR. Mark causes established, probable or unknown. Reuse `_sweep.py`, `stage_failure_summary.py` and the Hands failure classes.

Section 7 of the plan (autonomy policy) is not approved: change no permission, acknowledgement rule, RED override or release gate.
