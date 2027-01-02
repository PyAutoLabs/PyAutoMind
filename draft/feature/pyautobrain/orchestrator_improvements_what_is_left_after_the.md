# Orchestrator improvements: what is left after the first batch

Type: feature
Target: PyAutoBrain
Repos:
- PyAutoBrain
- PyAutoMind
Themes:
- autonomy
- orchestration
Difficulty: small
Autonomy: human-required
Priority: high
Status: formalised
Consequence: judge
Witness: `pyauto-brain reflection list` shows the 24 accepted findings as shipped, and the human's answer on the Heart gate is in AUTONOMY.md in their own words
Review-minutes: 9
Unattended: never
Lane: any

The orchestrators were reviewed on 2027-01-01. The human answered: "yes, file all three as
draft prompts and also do the 7 improvements you suggested". The code is on the PyAutoBrain
branch `claude/admiring-wright-rca8qf`. This prompt holds what that branch cannot finish.

## On the branch

1. Cloud shift false alarms: PyAutoBrain#986 had already fixed them. A reviewer started
   without a worktree is now told what `check` will say.
2. A cloud shift's interventions count toward the phase 7b threshold and are labelled
   (AUTONOMY.md, amendment of 2027-01-02).
3. `autonomic end --tokens` and `autonomic reviewed <slot> <minutes>` record what a cloud
   shift cost. Unknown stays unknown.
4. `reflection result` records what became of an accepted finding. Remodelling already worked
   this out (`_remodelling_handoff.py status`), but no command reached it.
5. An Adaptation question recorded under a doubled prefix counts as answered, and a Reflection
   topic just corrected waits behind the others for 90 days.
6. `autonomic open` needs Heart's reasons beside the acknowledgement, and the record keeps them.
7. Digestion is live in a chat and a cloud shift, `pyauto-brain remodelling` exists, and
   ORGANISM.md matches the watcher.

## Left to do, in this order

1. **Merge the branch.** Nothing below may reach the Mind's `main` before it: the older code
   refuses a Reflection ledger line with `results`, and one unreadable line stops every later
   write.
2. **Record the 24 accepted Reflection findings as shipped.** PyAutoMemory#163 carried out
   the 8 on `lensing/mass-sheet-degeneracy`. PyAutoMemory#164 carried out the 16 on
   `lensing/dark-matter-substructure` and `lensing/lens-finding`. Use `reflection result`.
3. **Two approved Remodelling findings were never filed:** PyAutoFit emcee and zeus
   `search.py`, and PyAutoLens `fit_imaging.py` and `fit_interferometer.py`, both approved on
   2026-12-26. For each run `remodelling check`, then `remodelling file`, or ask for a new
   ruling if the files have changed.
4. **Rule on the Heart gate** (below).

## The Heart gate: a question for the human

13 of the 15 shifts since 1 December needed an acknowledgement. The nine laptop shifts
recorded what was acknowledged:

| Reason | Shifts |
|---|---|
| Release validation failed, incomplete or stale | 7 of 9, and the only reason in 4 |
| An open pull request more than a week old | 3 |
| Checkouts behind origin | 2 |
| A script failing in workspace validation | 2 |

Only the last is about software that was broken. The four cloud shifts recorded no reasons.

The ruling of 2026-12-01 already leaves one of these out for a maintenance shift, because its
tasks never touch the release path: "release validation incomplete: no rehearsal for current
source". The question is whether to go further, as no shift releases anything:

- **Proposed:** for every shift, a reason about the release alone, a failed one included, is
  shown and recorded at launch, and needs no acknowledgement. Every other reason still does.
  Release gates do not change.
- **Also:** whether ruling R1 (a report-only reason on a repository the shift does not touch
  needs no acknowledgement) holds for a cloud shift. Today only the laptop applies it.

Change neither without a dated AUTONOMY.md amendment in the human's words. Related:
`draft/feature/pyautobrain/physiology_life_per_pick_stale_exemption.md` and
`draft/feature/pyautobrain/heart_recovery_epic.md`.

## Not in this prompt

A correctness audit belongs to Homeostasis, by the human's ruling of 2026-12-07 that testing is
not a process of its own. It is not filed yet.

<!-- formalised by the Intake (Conception) Agent on 2027-01-02 from a chat of 2027-01-01, at the human's request -->
