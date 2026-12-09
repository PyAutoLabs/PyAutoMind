Merged 2026-12-09 on the human's /prm: PyAutoBrain#848 (3e9a7929d) and PyAutoMind#632 (512bd7b66). Issue PyAutoBrain#847. Tier judge. Phase 7a of physiology-life; it grants nothing new.

## What shipped
- Rulings live in each shift's Mind record: an `intervention-rulings:` block (`right`, `wrong`, `asked`, optional note) keyed by the digest Interventions table's `row`, written at review beside `review-minutes-actual:`; a dated `attention-regrant:` line written only from the human's words. Both are read from the record's header only, never from the digest.
- `pyauto-brain batch interventions [--json]` (read-only): rows by reflex, action and ruling; unjudged rows named; truncated tables flagged; repeated source keys; each filed draft's state and `Consequence:`; the proposed 7b threshold (10 judged rows, 3 real shifts, 0 wrong, at most 1 asked, all judged, 2 glance-sized drafts) and whether it is met; the revert state.
- The revert condition is enforced: while a `wrong` ruling has no later re-grant, `brief --check` refuses attention on (written or by default) and `brief --new` (all modes) writes `attention: off`.
- New `agents/physiology/_rulings.py`; Mind `scripts/lifecycle.py` validates the fields (bad value, unknown row, malformed re-grant = error; unruled rows on a closed record = warning); AUTONOMY.md clarification dated 2026-12-09; `skills/batch/reference.md` review step; Mind `batches/AGENTS.md`.

## Human answers (2026-12-09)
Threshold as proposed (reported only; 7b rules); rulings entered in the review chat only; re-grant is a dated `attention-regrant:` dictated by the human; 7a before real shifts.

## Witness
Witnesses 1-4 pass (31 Brain tests, 9 Mind tests); composer output byte-identical to main with no rulings. Brain full suite 3809 passed (3 failures local only: a test asserts "evidence" is absent from output that prints the worktree path, whose slug contains it). PR CI green on 3.12 and 3.13.

## Along the way
Heart RED for PyAutoMind ("Spawn Drift startup_failure on main", a 12-07 scheduled run GitHub never started) cleared by a fresh dispatched run; Mind main's `active.md` was missing a blank line before `fixed-stage-problems-2a` (6abc6d042), breaking the registry round-trip test; fixed on main in 6975a964c.

## Next
Run real shifts through `/shift` with attention on and rule every Interventions row at review; `batch interventions` says when the 7b threshold is met. Then file 7b (the human's dated ruling). Follow-up idea: a digest line pointing at `batch interventions` (not done; the digest was held unchanged).

## Original prompt

# Physiology and Autonomic phase 7: mid-shift organ fixes, starting with the evidence they need

Type: feature
Target: PyAutoBrain
Repos:
- PyAutoBrain
- PyAutoMind
Themes:
- autonomy
- orchestration
Difficulty: large
Autonomy: human-required
Priority: high
Filed: 2026-12-09
Issued: 2026-12-09
Issue: https://github.com/PyAutoLabs/PyAutoBrain/issues/847
Epic: physiology-life
Consequence: judge
Witness: (7a) (1) rulings for intervention rows are recorded durably in the shift's Mind record and read back, and a malformed ruling is refused; (2) a window report over fixture shift records counts interventions by reflex, op and ruling (right, wrong, should have asked, unjudged), lists repeated source keys, and says whether the proposed threshold is met and what is missing; (3) after a `wrong` ruling, the next `batch brief --new` (and `--processes`) writes `attention: off` and `brief --check` refuses `attention: on` until a dated re-grant is recorded, and a re-grant restores it; (4) a brief and digest with no rulings behave exactly as today, and every existing `tests/test_physiology_*.py`, `tests/test_orchestrator_*.py`, `tests/test_batch_*.py` and `tests/test_digest*.py` suite passes unchanged
Review-minutes: 30
Unattended: never
Lane: local-dev
Session: suggested Opus 5.5 at high effort, as for phase 6 (human to confirm at launch)

## Request (human, 2026-12-09)

"Write the phase 7 prompt", after phase 6 completed (6a PyAutoBrain#840, 6b #842, 6c #846 +
PyAutoMind#631; record `complete/2026/12/physiology-life-p6c-shift-door.md`). Phase 7 of the
epic (ledger `draft/feature/pyautobrain/physiology_life_epic.md`):

> 7. **Mid-shift organ fixes.** A ruling on the intervention window, then pause, merge,
>    pull, resume for witnessed `glance` fixes. *Consequence:* judge, human-required.

## Where things stand (surveyed 2026-12-09)

The ruling phase 7 needs cannot be made yet, for three reasons:

- **No real intervention has happened.** The only test shift since attention shipped
  (2026-12-08-pm) fired no reflex. The live attention check (PyAutoBrain#838) used injected
  faults in a fake shift; it proves the wiring, not judgement.
- **Rulings are not kept anywhere.** AUTONOMY.md "Autonomic (master orchestrator) and its
  interventions" says the human rules each Interventions row right, wrong or should have
  asked, and that those rulings are the evidence for phase 7. The digest prints the table
  with an empty `ruling` column (`_digest.INTERVENTIONS_COLUMNS`), and nothing reads a
  ruling back. The rows themselves live in `interventions.jsonl` in the slot directory on
  the laptop, not in Mind, so they do not survive a cleaned home or reach another machine.
- **The revert condition is not wired.** "One intervention the human rules harmful returns
  Autonomic to report-only ... until the human re-grants it." Today that only happens if
  the human remembers to write `attention: off` in each later brief by hand
  (`_attention.budget`).

So phase 7 is split, like phase 6:

- **7a, the evidence (this prompt; buildable now).** Keep the rows and rulings in Mind,
  report the window, wire the revert condition.
- **7b, the ruling (human, prose only).** Once the window report says the threshold is
  met, a dated AUTONOMY.md amendment widens what the never-list allows. Filed as its own
  prompt when 7a merges; it cannot be built ahead of the evidence.
- **7c, the widening (build after 7b).** Whatever 7b grants: pause, merge, pull, resume for
  witnessed `glance` organ fixes. Sketched below so 7a records what 7b will need; not
  built here.

## 7a scope

1. **Rows and rulings in Mind.** At review, the shift's intervention rows are copied into
   its Mind record (`batches/<slot>.md`) with a ruling per row: `right`, `wrong` or
   `asked` (should have asked), plus an optional note. They go through the existing
   review path (the step that writes the record's `review:` and `review-minutes-actual:`,
   PyAutoBrain `skills/batch/reference.md`), never a direct commit from the watcher.
   A row with no ruling stays `unjudged`, so a skipped review is visible, not silently
   counted. Phone route, if the human wants one (question 2): a `/rule <row> <ruling>`
   comment on the shift issue, read like the other steering commands.
2. **The window report.** A read-only `pyauto-brain batch interventions` reads every shift
   record in Mind and prints: shifts with any intervention; rows by reflex and by repair
   op or steering command; rulings by kind, with unjudged rows named; source keys
   intervened on in two or more shifts (the overdue fixes the digest already flags); and
   the bug drafts the interventions filed, with their state (draft, active, complete) and
   `Consequence:`, so 7b can see how many organ fixes were `glance`-sized. It ends with
   the proposed threshold (question 1) and whether it is met. The digest's Interventions
   section gains one line pointing at it.
3. **The revert condition.** A `wrong` ruling writes a revert line (date, shift, row) to
   the Autonomic part of the record. While a revert stands without a later re-grant:
   `batch brief --new`, `--maintenance` and `--processes` write `attention: off`,
   `brief --check` refuses `attention: on` and says why, and the window report shows
   it. A re-grant is a dated line the human writes (question 3); the agent never writes
   one. `asked` rulings do not revert; they count against the threshold.
4. **Docs.** AUTONOMY.md's Autonomic section points at where rulings live and at the
   wired revert (a clarification of the existing text, not a new grant); Mind
   `batches/AGENTS.md` documents the record fields; `skills/batch/reference.md`'s review step takes the
   rulings.

Not in 7a: any change to what an attention session may do, any organ merge or PR, any
change to `SELF_ORGANS` / `SELF_PATHS` or the never-list.

## The 7b ruling (for the human, later)

The amendment would answer these, from the window report:

- **The threshold.** Proposed: at least 10 judged interventions over at least 3 real
  shifts, none `wrong`, at most 1 `asked`, every row judged; and at least 2 filed organ
  drafts whose fix was `glance`-sized (otherwise 7c has nothing to merge).
- **Which organ paths.** The organ rule stays: a shift never changes its own watcher,
  writer or release path (`_brief.SELF_PATHS`: Brain `agents/conductors/batch/` and
  `agents/physiology/`, Mind `scripts/` and `.github/workflows/`, all of Hands). 7c would
  cover other organ code only (for example Brain conductors and faculties outside those
  paths, Heart, Mind prose), unless 7b rules otherwise.
- **Who opens the PR.** Amendment A2 says an attention session opens no PR. 7b decides
  whether a session may, or whether the fix is a worker task added to the shift's
  Homeostasis block from the intervention's draft.

## The 7c sketch (not built here)

For a draft whose fix is `glance`, witnessed, and inside the paths 7b allows: **pause**
(hold spawns, as `/pause` does, and let running workers reach PR-open); **merge** through
the existing unattended `glance` close-out and its four-leg gate; **pull** the organ's
canonical checkout fast-forward only, and only when it is clean (a new write to a shared
checkout, so 7b must grant it by name); **resume**, with the watcher re-executing itself
at the next tick if its own repo moved. Any failed step leaves the shift paused and tells
the human on the shift issue. Every step is an event, and the merge is an intervention row
like any other.

## Questions for the human (answer at start_dev)

1. **Threshold.** Is the proposed one right (10 judged rows, 3 real shifts, 0 wrong, at
   most 1 asked, all judged, 2 `glance` organ drafts)? 7a only reports it; 7b rules on it.
2. **Where rulings are entered.** In the review chat only (recommended: the review
   already happens there and writes the record), or also by a `/rule` comment from the
   phone?
3. **The re-grant.** A dated `attention-regrant:` line in the shift's Mind record, written
   by the human (recommended), or a dated line in AUTONOMY.md's calibration log?
4. **Before 7a or alongside it:** run real shifts with attention on through `/shift` to
   start filling the window. 7a is not needed for those shifts to run, but rulings made
   before 7a lands have nowhere to go except chat. Run 7a first (recommended), or start
   shifts now and back-fill the rulings once 7a merges?

## Boundaries

- Runs from a chat, never inside a shift (`_batch.self_organ_why`: it targets PyAutoBrain
  and PyAutoMind). Merge and close stay human.
- 7a grants nothing: it records evidence and makes an existing rule automatic. The
  never-list in AUTONOMY.md stands whole until 7b.
- Search hygiene, as the epic says: never a bare `life` identifier.
