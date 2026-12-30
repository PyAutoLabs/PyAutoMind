- completed: 2026-12-30
- library-pr: https://github.com/PyAutoLabs/PyAutoFit/pull/1919
- shift-issue: https://github.com/PyAutoLabs/PyAutoMind/issues/677
- pending-release: PyAutoFit@https://github.com/PyAutoLabs/PyAutoFit/pull/1919

Cloud Growth shift of 2026-12-29. Merged on the human's command in chat ("Merge last night prs").

- **What changed:** A stopped `DynestyStatic` fit with a database resumes, and a damaged checkpoint is moved aside.
- **Note:** A database fit whose likelihood has changed raises an error and keeps its checkpoint (human, 2026-12-30: "error"). Left over: `draft/bug/autofit/stopped_nss_and_multistart_fits_with_a.md`.

## Original prompt

# A stopped Dynesty fit with a database starts again or cannot be…

Type: bug
Target: PyAutoFit
Repos:
- PyAutoFit
Themes:
- database
- dynesty
Difficulty: small
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Witness: a stopped `DynestyStatic` fit with a database `session` makes fewer likelihood calls when it is run again than a new fit; and a `DynestyDynamic` fit with a `session` whose `savestate.save` is cut in half starts again instead of raising `UnpicklingError`.
Review-minutes: 5
Unattended: ready
Lane: any

Two faults of a Dynesty fit with a database `session` on one core, both on `main` and both without a wrong result:

1. A stopped `DynestyStatic` fit starts again from the beginning, although its checkpoint is there. `DatabasePaths.stores_search_internal` is False, so the search has no resume state (`ctx.resume` is None, `autofit/non_linear/checkpoint.py` line 80). Run again it made about 3000 calls, as a new fit does, against about 2250 for a fit which resumes in a folder. `DynestyDynamic` does resume, because it looks for the file itself.
2. If the checkpoint of a `DynestyDynamic` fit is damaged (e.g. the job was killed while it was written), every later run raises `UnpicklingError: pickle data was truncated`. Without a database the damaged checkpoint is recognised and the fit starts again.

Look at whether the other searches resume with a database too before choosing the fix: `stores_search_internal` is also used for what is kept after a fit, so the two questions may need separate flags.

Until then: run long Dynesty fits without a `session` and add the output folder to a database afterwards.

Source: review of PyAutoFit#1918, 2026-12-29.

<!-- formalised by the Intake (Conception) Agent on 2026-12-29 from file:/tmp/claude-0/s/430080212897/scratchpad/wk/dynesty_resume.md -->
