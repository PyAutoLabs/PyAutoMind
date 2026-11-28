## Outcome (2026-11-28, merged by human /prm)

- Status: complete (merged)
- PR: https://github.com/PyAutoLabs/PyAutoBrain/pull/754 (merge a6cf09c93860123989ae4850223faa519539fda5, head e342cad513)
- Issue: https://github.com/PyAutoLabs/PyAutoBrain/issues/753 (closed)
- Ruling recorded: `AUTONOMY.md` "Same-model adversary kept — 2026-11-28". Stage-2 row autolens_workspace#714 stays `merged-after-substantive-change`, but the human ruled the fresh Opus 5.5 close-out remains the adversary leg ("opus 5.5 close out same model is ok"). The revert condition is waived for that row only; a later `reverted` row still demotes `glance`, and a further amended row needs a fresh ruling. Stage 2: 12 rows, 11 clean.
- Cause fixed: `closeout_template.md` step 2 checks how changed docstring or markdown text renders in the generated notebook; `HYGIENE_ACTION["escapes"]` in `_maintain.py` makes docstrings raw (`r"""`) and gives the notebook reason. Test pinned in `tests/test_maintain_sources.py`.
- Mind: the stage-2 note in `autonomy_log.md` now reads "kept by ruling" and no longer gates merge-cap.
- Validation: Brain suite 2897 passed locally (4 `test_prompt_budget` cases deselected: old local Node, pre-existing on main); CI green on the PR; Heart dev-ship GREEN (PyAutoBrain).
- Superseded scope (dropped by the human): a watcher that switches the close-out to a different model while a stage-2 row is amended.

## Original prompt

# Same-model close-out kept by ruling after the #714 amendment; fix the #714 miss at its cause

Type: feature
Target: PyAutoBrain
Repos:
- PyAutoBrain
Difficulty: small
Autonomy: supervised
Priority: high
Status: active
Filed: 2026-11-28
Issued: 2026-11-28
Epic: autonomous-orchestrators
Consequence: judge
Witness: (1) AUTONOMY.md carries a dated section "Same-model adversary kept — 2026-11-28" citing autolens_workspace#714 and the human's ruling; (2) `closeout_template.md` step 2 names the notebook-rendering check for docstring/markdown text; (3) the generated escapes action text prefers `r"""` for docstrings and gives the notebook reason, with a unit test pinning it; the full Brain test suite passes
Review-minutes: 10
Lane: any
Unattended: never

On 2026-11-28 the human amended stage-2 row autolens_workspace#714 (shift 2026-11-28-pm2) to `merged-after-substantive-change`: the `$\\chi^2$` docstring fix breaks the regenerated notebook (the converter copies docstring source verbatim), and the same-model close-out found it only after the merge. Under "Stage-2 adversary amendment — 2026-11-04" that amendment restores the different-model requirement "by dated doctrine edit citing the row".

The human then ruled (chat, 2026-11-28): "opus 5.5 close out same model is ok" — Fable as the default reviewer wastes tokens. So the requirement is **not** restored: the fresh Opus close-out stays the leg. The miss was a checklist gap (nobody checked how the text renders in the notebook), not a shared-model blind spot, so the fix goes where the gap is.

Scope (approved plan):
1. `AUTONOMY.md`: dated section "Same-model adversary kept — 2026-11-28" — row #714 amended, revert condition waived by the human for this row, same-model fresh close-out stays the leg, why; the amended row is not clean for the M3 stage-2 decision rule (11 of 12 clean).
2. `agents/conductors/batch/closeout_template.md` step 2: for a docstring or markdown change copied into generated notebooks, check how it renders there (`r"""` vs doubled backslashes).
3. `agents/conductors/batch/_maintain.py` (about line 127): the `escapes` action prefers `r"""` for docstrings, with the notebook reason; doubled backslashes only for non-docstring strings. Unit test.
4. At close-out (Mind): the stage-2 note in `autonomy_log.md` changes from "restored" to "kept by ruling" and drops the merge-cap caveat.

No change to the watcher's code, models or stage-2 row format.

Superseded scope (dropped by the human): a watcher that switches the close-out to a different model (Fable, Sonnet or Codex-only) while a stage-2 row is amended.
