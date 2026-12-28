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
Witness: a test for each of the three cases below fails on main and passes with the fix, or gives a clear error where the case is not supported.
Review-minutes: 8
Unattended: ready
Lane: any

Three failures seen on `main`. Each one raises an error; none gives a wrong result.

1. **A folder fit after a database fit with the same name and output folder** fails with `KeyError: 'session'`. The checkpoint left behind holds a `DatabasePaths` without its session.
2. **Adding the same graph folder to a database twice** raises `IntegrityError: UNIQUE constraint failed: fit.id`. The same happens if the database already holds that fit from a session.
3. **A `FactorGraphModel` inside another `FactorGraphModel`** fails with `AttributeError: Analysis has no attribute analysis`, also without a session.

For the third, a clear error when the graph is made is enough if support is not simple.

Source: cloud Growth shift of 2026-12-27 (PyAutoMind#670).

<!-- formalised by the Intake (Conception) Agent on 2026-12-28 from file:/tmp/claude-0/s/430080212897/scratchpad/file2/db_loud.md -->
