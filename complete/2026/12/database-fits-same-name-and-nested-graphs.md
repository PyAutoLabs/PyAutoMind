- completed: 2026-12-29
- library-pr: https://github.com/PyAutoLabs/PyAutoFit/pull/1918
- pending-release: PyAutoFit@https://github.com/PyAutoLabs/PyAutoFit/pull/1918

Follow-up of the cloud Growth shift PyAutoMind#670. Merged on the human's command in chat ("Prm").

- **What changed:** Dynesty on one core with a database `session` no longer stops with `KeyError: 'session'` when it is restored from its checkpoint, and nor does a fit without a database which follows it. A `FactorGraphModel` inside another one is refused before the fit starts, with a message which says what to do instead.
- **Earlier:** case 2 of the prompt was fixed by PyAutoFit#1908.
- **Still open:** a stopped `DynestyStatic` fit with a database starts again, and a damaged `DynestyDynamic` checkpoint stops every later run: `draft/bug/autofit/a_stopped_dynesty_fit_with_a_database.md`.

## Original prompt

# Database fits fail when a name, a folder or a graph…

Type: bug
Target: PyAutoFit
Repos:
- PyAutoFit
Themes:
- database
- graphical
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Witness: a test for each of the two open cases below (1 and 3) fails on main and passes with the fix, or gives a clear error where the case is not supported.
Review-minutes: 8
Unattended: ready
Lane: any

Failures seen on `main`, of which two are open. Each one raises an error; none gives a wrong result.

1. **A folder fit after a database fit with the same name and output folder** fails with `KeyError: 'session'`. The checkpoint left behind holds a `DatabasePaths` without its session.
2. Fixed by PyAutoFit#1908 (`complete/2026/12/database-folders-added-twice.md`): adding the same graph folder to a database twice.
3. **A `FactorGraphModel` inside another `FactorGraphModel`** fails with `AttributeError: Analysis has no attribute analysis`, also without a session.

For the third, a clear error when the graph is made is enough if support is not simple.

Source: cloud Growth shift of 2026-12-27 (PyAutoMind#670).

<!-- formalised by the Intake (Conception) Agent on 2026-12-28 from file:/tmp/claude-0/s/430080212897/scratchpad/file2/db_loud.md -->
