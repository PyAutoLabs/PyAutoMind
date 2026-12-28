- completed: 2026-12-28
- library-pr: https://github.com/PyAutoLabs/PyAutoFit/pull/1903
- shift-issue: https://github.com/PyAutoLabs/PyAutoMind/issues/670
- pending-release: PyAutoFit@https://github.com/PyAutoLabs/PyAutoFit/pull/1903

Cloud Growth shift of 2026-12-27. Merged on the human's command in chat ("Prm all").

- **What changed:** a `FactorGraphModel` can be fitted with `session=...`, and its results load from the aggregator. The database schema is unchanged.
- **Decision:** made to work, because the fix is contained.
- **Limits:** a fit written with a session does not store its adapt images. `graph.optimise` with a session, a half-finished graph fit with a session, and PostgreSQL were not tested.
- **Not fixed:** loading the output folder of a graph fit can swap the datasets between factors.

## Original prompt

# Graph fits with a database session crash

Type: bug
Target: PyAutoFit
Repos:
- PyAutoFit
Themes:
- database
- factor-graph
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: formalised
Filed: 2026-12-27
Consequence: judge
Witness: a `FactorGraphModel` of two `AnalysisFactor`s fits with `session=af.db.open_database(...)` and its results load from the aggregator; a single fit with a session is unchanged.
Review-minutes: 10
Unattended: ready
Lane: any

Passing a database `session` to a search works for one analysis but not for a `FactorGraphModel`.

Reproduced on `main` on 2026-12-27 with `DynestyStatic` and two `af.ex.Analysis` factors:

`TypeError: unbound method object.__getstate__() needs an argument`, raised in `from_object` (`autofit/database/model/model.py`) through `_from_object` (`model/instance.py`).

The shift also saw a crash in `for_sub_analysis`, on the code before PyAutoFit#1902 too, so there may be a second fault behind this one.

First decide whether this route is meant to work: results can also be loaded into a database after the fit. If it is not, raise a clear error at the start of the fit instead.

Source: follow-up of the cloud Growth shift of 2026-12-27 (PyAutoMind#669).

<!-- formalised by the Intake (Conception) Agent on 2026-12-27 from file:/tmp/claude-0/s/169261710173/scratchpad/file/graph_fits_with_a_database_session_crash.md -->
