# Shift reliability 4: release Colab-bump PRs stop holding Heart at open-pr

Type: feature
Target: PyAutoHands
Repos:
- PyAutoHands
- PyAutoHeart
Themes:
- release
- ci-smoke
Difficulty: medium
Autonomy: safe
Priority: normal
Status: draft
Consequence: judge
Witness: Heart's readiness run against the live org (`pyauto-heart readiness`) no longer raises `open-pr` for release `Colab URL bump` PRs, shown either by a release run that merges/closes its predecessors (PyAutoFit/PyAutoGalaxy/PyAutoLens left with at most one open bump PR each) or by a Heart unit test where release/* bot PRs are ignored by the open-pr rule while a human-authored open PR still raises it
Review-minutes: 10
Unattended: ready
Lane: any
Filed: 2026-12-06
Epic: shift-reliability
Phase: 4

Source: shift 2026-12-06-pm (PyAutoMind#619, record `batches/2026-12-06-pm.md`); epic ledger `draft/feature/pyautobrain/shift_reliability_epic.md` (incident numbers below are the ledger's). Filed 2026-12-06 with human approval ("file as epic and then do them in auto mode").

## Background

Incident 9: Heart stayed RED/YELLOW across launches on 2026-12-06 and needed a
human heart-ack twice. Causes: 7 open release `Colab URL bump` PRs per library
(PyAutoFit#1804–#1819, the same on PyAutoGalaxy/PyAutoLens, the oldest 9 days)
raise `open-pr`, plus the stale release rehearsal and push-credential reads.

## Task

Pick one route in the dev plan (do not assume either here), and say why:

- **Hands:** the release workflow merges or closes its own previous Colab-bump
  PRs when it opens a new one, so at most one is ever open per repo; or
- **Heart:** the `open-pr` rule ignores release/* bot PRs (by branch prefix
  and author), keeping human PRs in scope.

Also report, without fixing unless trivial, why the release rehearsal and
push-credential reads go stale between launches; file follow-ups under this
epic if they need their own change. Close the existing stale bump PRs only
with the human's OK.
