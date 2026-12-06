Shift-reliability epic phase 4 (ruling R4, "Close superseded"): releases close their own superseded Colab URL bump PRs and never merge them. Merged 2026-12-06 via human /prm (PyAutoHands#349, 5741094cf6; issue PyAutoHands#348 closed).

## What shipped
- **PyAutoHands#349**: new `autohands/supersede_colab_bump_prs.py` (pure selection + `close_superseded` via an injectable `gh` runner); `release.yml`'s Colab-bump step calls it after opening/updating the PR, closing only older-version, bot-authored `release/<version>` → `main` bump PRs with a "Superseded by #N" comment; failures are warnings only. Registered in `bin/autohands`. Heart's `open-pr` rule unchanged.
- Tests: `tests/test_supersede_colab_bump_prs.py` (witness, fake gh, no merge call) and a workflow-shape test. Offline run on PyAutoFit's open PRs selects exactly its 7 bump PRs.

## Follow-ups
- The existing stale bump PRs close on the next real release (none was triggered here).

## Original prompt

# Shift reliability 4: each release closes its own superseded Colab-bump PRs

Type: feature
Target: PyAutoHands
Repos:
- PyAutoHands
- PyAutoHeart
Themes:
- release
- ci-smoke
Difficulty: small
Autonomy: safe
Priority: normal
Status: draft
Consequence: judge
Witness: a Hands/Heart unit test, not a real release — given a fixture repo state with older open `Colab URL bump` PRs from earlier releases, the release step that opens the new bump PR closes each older one (with a "superseded by #N" comment) and merges none of them; a human-authored open PR is left alone
Review-minutes: 10
Unattended: ready
Lane: any
Filed: 2026-12-06
Issued: 2026-12-06
Epic: shift-reliability
Phase: 4

Source: shift 2026-12-06-pm (PyAutoMind#619, record `batches/2026-12-06-pm.md`); epic ledger `draft/feature/pyautobrain/shift_reliability_epic.md` (incident numbers below are the ledger's). Filed 2026-12-06 with human approval ("file as epic and then do them in auto mode"); revised 2026-12-06 after adversarial review and ruling R4. Runs via `--auto` `/start_dev` from a chat session, not via a shift: PyAutoHands and PyAutoHeart are organs a shift never edits (`self_organ_why`).

## Background

Incident 9: Heart stayed RED/YELLOW across launches on 2026-12-06 and needed a
human heart-ack twice. One cause: 7 open release `Colab URL bump` PRs per
library (PyAutoFit#1804–#1819, the same on PyAutoGalaxy/PyAutoLens, the oldest
9 days) raise `open-pr`. Other launch-RED causes (library checkouts behind
origin, a stale push credential, the stale release rehearsal) are out of scope
for this epic.

## Ruling R4 (human, 2026-12-06)

"Close superseded". Each release closes its own previous `Colab URL bump` PRs
and never merges them. The route is decided; the worker does not choose
between Hands and Heart.

## Task

1. The release workflow (Hands), when it opens a new Colab-bump PR, closes
   that repo's earlier open Colab-bump PRs opened by the release bot, with a
   "superseded by #N" comment. Never merge them. Touch no other PR.
2. Heart's `open-pr` rule is unchanged; only add Heart-side test fixtures if
   the witness needs them.
3. Do not close the existing stale bump PRs from this task; the next real
   release does that.
4. Test as in the witness.
