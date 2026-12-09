# Physiology and Autonomic phase 7b: the human's ruling on the intervention window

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
Priority: medium
Filed: 2026-12-09
Epic: physiology-life
Consequence: judge
Lane: any
Unattended: never
Witness: `pyauto-brain batch interventions` reports the threshold met, and the human's ruling is recorded as a dated AUTONOMY.md amendment in their own words

## Not ready until the evidence is in

7a (PyAutoBrain#847, #848 + PyAutoMind#632; record
`complete/2026/12/physiology-life-p7a-intervention-evidence.md`) keeps the evidence. This
prompt waits for it: real shifts run through `/shift` with attention on, every Interventions
row ruled at review, until `pyauto-brain batch interventions` says the proposed threshold is
met (10 judged rows over 3 real shifts, none `wrong`, at most 1 `asked`, every row judged,
2 glance-sized organ drafts). Do not start it before then.

## What the ruling decides (prose only, no code)

A dated amendment to AUTONOMY.md "Autonomic (master orchestrator) and its interventions",
in the human's words, on the 7b questions in the 7a record ("The 7b ruling"): the threshold
itself, which organ paths a mid-shift fix may touch (the organ rule on
`_brief.SELF_PATHS` stays unless ruled otherwise), and who opens the fix PR (amendment A2
says an attention session opens none). The ruling may also be "not yet" or "no".

Then 7c, the widening (pause, merge, pull, resume for witnessed `glance` organ fixes;
sketch in the 7a record), is filed from the ruling.
