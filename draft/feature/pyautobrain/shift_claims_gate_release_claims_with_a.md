# Shift claims gate: release claims with a merged PR or no diff, and honour file-level claims

Type: feature
Target: PyAutoBrain
Repos:
- PyAutoBrain
- PyAutoMind
Difficulty: large
Autonomy: supervised
Priority: high
Status: formalised
Filed: 2026-12-10
Consequence: judge
Witness: a planner test replays the 2026-12-10-pm Mind state (active.md at Mind 2a116b15) and shows (a) the `multi-galaxy-hard-pixelized` row's autolens_profiling line (its PR on that repo MERGED, branch 0 commits ahead) reported as a stale claim, and the `nautilus-ring-latent-placement` row reported as "no commits ahead, check its worktree" and still holding and no longer holding the drafts behind them, (b) the `cluster-critical-curve-speed` row still holding every PyAutoGalaxy and PyAutoLens draft when it declares no paths, and (c) a draft whose declared paths are disjoint from a claim's declared paths admitted; the planner writes nothing to active.md in any of the three
Review-minutes: 15
Unattended: never
Lane: any

Source: the review of shifts 2026-12-08-pm and 2026-12-10-pm, section 6 change 1
(`Science/scratch/shift_review_2026-12-10/review.md` on the laptop; shift issues
PyAutoMind#629 and #633). Filed at the human's request, 2026-12-10.

`Unattended: never` because this is the shift's own planner (organ rule).

Related, not a duplicate: `draft/feature/pyautobrain/two_workers_one_library_disjoint_files.md`
covers two workers of one shift on one library. This task covers claim rows in
`active.md` held by other sessions. The two share one open question, how a task's
files are known before it starts, and should share its answer.

## Why

A repo claim in `active.md` holds every backlog draft on that repo, whatever the
claim is doing and however old it is. It was the largest gate in both shifts.

- 2026-12-10-pm: 137 drafts held (134 backlog, 3 maintenance), against 10 workers
  started (`batches/2026-12-10-pm.md:357-358`). The shift started its last task 20
  minutes into an 86-minute window and used 30% of its tokens.
- 2026-12-08-pm: 203 drafts held (`batches/2026-12-08-pm.md:113`). Both named tasks
  were held by one claim on PyAutoFit.
- By claimant on 12-10 (`counters.json` `backlog_gates.origin`):
  - 77 behind `cluster-critical-curve-speed`, issued the same day by an attended
    session, holding all of PyAutoGalaxy and PyAutoLens for one feature;
  - 35 behind `multi-galaxy-hard-pixelized` on autolens_profiling, whose PR on
    that repo (autolens_profiling#548) merged on 12-07. This claim also holds all
    of likelihood-lifecycle phase 6;
  - 13 behind `witt-wynne-b-norm-sky-pa`, awaiting the human's /prm since 12-02;
  - 8 behind `nautilus-ring-latent-placement`, whose own row says "no diff from
    main (last commit 2026-11-25)";
  - 4 behind `pyautolens-ii-case-studies`, open since 11-12.
- Four of those five claimants held drafts in both shifts.
- Attended sessions already work around a shared repo with a human-approved
  `conflict-override:` row naming disjoint files. A shift has no equivalent.

## What

Two parts. The first is the smaller and can ship alone.

1. **Stale claims do not hold.** When the planner reads a claim row, it checks
   each repo line against origin, offline where it can (the PR state the row
   records, and the branch's diff from the default branch in the local clone):
   - the row's PR for that repo is MERGED, or
   - the branch has no diff from the default branch and its last commit is older
     than a set age.
   Such a line does not hold a draft. The brief check and the digest list each one
   as a stale claim, with the number of drafts it was holding and the one-line edit
   that would clear it. The planner never edits another task's `active.md` row.
2. **File-level claims.** A claim row may declare the paths it works on
   (reusing the `conflict-override:` idea, as a `paths:` list or a diff read from
   the pushed branch). A draft that declares its own paths, disjoint from every
   claim on that repo, is admitted. A draft or claim with no declared paths keeps
   today's whole-repo behaviour.

The claim guard for attended work (`start_library`, `start_workspace`) is not
changed by this task.

## Questions for the human before planning

- Which evidence makes a claim stale: a merged PR alone, or also a branch with no
  diff? What age for the second (the nautilus row was 15 days old)?
- Should a stale claim stop holding at once, or only be reported until you clear
  it? The second is safer and still tells you what one edit unlocks.
- How does a draft declare its files: a `Paths:` header written at intake, the
  sizing faculty's estimate, or nothing (start, then park on overlap)?
- Merge order. A shift PR on a repo another session has claimed lands before or
  after that session's PR. Is the existing branch-update rule (S6) enough?

## Out of scope

- Releasing or editing another session's claim row automatically.
- Two workers of one shift on one library (the related draft above).
- The maintenance caps and the readiness pass (filed separately the same day).

<!-- formalised by the Intake (Conception) Agent on 2026-12-10 from file:/tmp/claude-1000/-home-jammy-Code-PyAutoLabs/7318131b-b7d4-4524-b41d-0b74e5a68378/scratchpad/prompts/p1.md -->

## Corrections from the cleanup, 2026-12-10

The two example rows were checked by hand the same evening. Two things in this
prompt changed.

- **`nautilus-ring-latent-placement` is not stale.** Its row says "no diff from
  main", and its branch has no commits ahead, but its worktree holds six
  uncommitted files of real work. "No diff from the default branch" is therefore
  not enough to release a claim: the planner cannot see a worktree on another
  machine. Rule 1's second case should report such a row for the human and keep
  holding. Only the first case (the claim's PR on that repo is merged and the
  branch is 0 commits ahead) is safe to release without asking.
- **A claim hides other gates.** Of the 137 claim-held drafts, 43 were open to a
  shift as glance or notify, 53 were judge tier, and 41 stop at another gate
  (19 `Unattended: never`, 15 `Autonomy: human-required`, 7 with no `Lane:`).
  The `multi-galaxy-hard-pixelized` line was released by hand on 12-10. That
  freed 3 drafts for a scoped brief, not 35, and likelihood-lifecycle phase 6
  stays shut by its own header. The report in part 1 should give, per claim,
  the drafts it holds that would otherwise start, not the raw count.

