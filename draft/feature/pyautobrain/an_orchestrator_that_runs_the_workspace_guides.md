# An orchestrator that runs the workspace guides and checks what they say

Type: feature
Target: PyAutoBrain
Repos:
- PyAutoBrain
- PyAutoMind
- autolens_workspace
- autogalaxy_workspace
- autofit_workspace
Themes:
- orchestration
- docs
- examples
Difficulty: large
Autonomy: human-required
Priority: normal
Status: formalised
Consequence: judge
Witness: run on the linear light profile guides as they stood before autolens_workspace#782, it reports that the text gives an intensity of about 0.3 and the script prints 28.5
Review-minutes: 14
Unattended: never
Lane: any

The human asked for this on 2027-01-01, after a review of the orchestrators. It would be a new
process, read-only like Remodelling and Digestion. **Its name is the human's to choose**
("Perception (examples orchestrator)" is one idea).

## Why

Users copy the workspace scripts. Smoke tests show that a script runs, not that what it says is
true. These were all found by chance:

- The interferometer linear light profile guide says the source intensity is about 0.3. It
  prints 28.5. The imaging one says 0.75 and prints 2.013
  (`draft/docs/autolens_workspace/linear_light_profile_guides_quote_old_values.md`).
- Three results guides refitted with a model that had lost the external shear, or was the wrong
  one (autolens_workspace#778).
- Two scripts left solved or shear values out of what they show, since fixed
  (`complete/2027/01/two-scripts-leave-out-solved-or-shear-values.md`).

## The first version

One guide at a time, named by the human:

1. Run it as a user would, at full settings, and keep what it prints and plots.
2. List each claim in its text that the run can test: a number, a comparison, which model is
   fitted, what a figure shows.
3. Compare them. Report each claim as true, false, or not testable, with the line and the
   output beside it.
4. Have a second session that did not write the report confirm each `false`.

It changes no script. A confirmed fault becomes an ordinary prompt when the human approves it.

## Limits

- A difference within the run's own random scatter is not a fault. Say how the scatter was
  measured.
- Never change a guide's text to match an output that might itself be wrong. Say which of the
  two looks wrong, and why.
- A guide too slow to run in full is reported as not checked. A run with smoke settings proves
  nothing about its numbers.

## To settle in the plan

- Where it ends and others begin: the Workspace agent writes examples, Hygiene checks the docs'
  form, and Heart runs smoke tests.
- Whether it could start as a job inside Homeostasis instead. By the human's ruling of
  2026-12-07 testing belongs there. This asks a different question, whether the text is true,
  but the plan should say why that needs a process.
- Cost. Try it on the three cases above and on three guides nobody suspects, and count how many
  reports were wrong, before building a planner or a board.

<!-- formalised by the Intake (Conception) Agent on 2027-01-02 from a chat of 2027-01-01, at the human's request -->
