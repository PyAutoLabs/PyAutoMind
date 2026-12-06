# docs: print and draw every model in cluster/mass_parameterizations*

Completed: 2026-12-06
Issue: https://github.com/PyAutoLabs/autolens_workspace/issues/732
PR: https://github.com/PyAutoLabs/autolens_workspace/pull/734 (merged 8349853, 2026-12-06, unattended close-out of shift 2026-12-06-pm)
Consequence: notify

## What shipped

`scripts/cluster/mass_parameterizations.py` promised a `print(model.info)` for every
model but printed only Model 1's; `mass_parameterizations_pyautolens.py` promised the
same and printed none. Every composed model now has `print(model.info)` and
`af.ModelPlotter(model).figure()` beside it: Models 1-4 in the first script, and
`model_lenstool` and `model_pyautolens` in the second. The first figure in each script
carries the two canonical paragraphs from `cluster/modeling.py`. Each later figure gets a
short factual note: its free-parameter count and what is tied. Both notebook twins
were regenerated. The `without_members` collections in the Model 3/4 checks only
count parameters, so they are not printed.

## Witness (close-out session, independent)

On PR head b83ce59: composed-model count equals the print count and the figure count
(4/4/4 and 2/2/2). Both scripts exit 0 headless (MPLBACKEND=Agg). Regenerating
`generate.py autolens` from the PR head reproduces every committed notebook byte for
byte, and `check_navigator.py --banners=fail` passes. The new notes' parameter counts
and ties match the printed `model.info`.

Gate: witness pass / review clean / public-names CLEAN / heart green / ci GREEN (8/8).
