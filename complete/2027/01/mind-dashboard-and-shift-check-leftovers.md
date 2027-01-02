- completed: 2027-01-02
- library-pr: https://github.com/PyAutoLabs/PyAutoBrain/pull/986

Built by cloud shift 2027-01-01-pm, no issue. Reviewed by a separate agent. Merged on the human's command ("Yes to all fix and prm").

The leftovers are fixed, with a third dashboard fault found in the same shift.

## Original prompt

# Mind dashboard and cloud shift check: small faults left after PyAutoBrain#985

Type: maintenance
Target: PyAutoBrain
Repos:
- PyAutoBrain
Difficulty: small
Autonomy: supervised
Priority: low
Status: formalised
Consequence: glance
Witness: each point below is fixed with a test, or closed with a reason.
Review-minutes: 4
Unattended: ready
Lane: any
Filed: 2026-12-31

**Dashboard**, seen while working on PyAutoBrain#985:

- A draft that also stands under "Looks shipped" still has an unmarked button that copies a start-dev prompt.
- Without JavaScript, Recent shows ten rows and a "more" that does nothing.

**`autonomic check`**, false alarms in this cloud shift:

- `autonomic start --path` keeps only the last path, so a worker in two repositories reads as silent.
- A reviewer's worktree of a repository counts as a second writer.
- A shallow clone of one branch has no tracking ref, so its pushed commits read as not pushed.

**`intake formalise draft`** stops with `KeyError: 'review-minutes'` in `_intake.py`, when a prompt lacks that header. Run in this shift.

Source: cloud shift 2026-12-31-pm, PyAutoBrain#985 and the shift's health checks.
