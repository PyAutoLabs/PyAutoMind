- completed: 2026-12-28
- library-pr: https://github.com/PyAutoLabs/PyAutoFit/pull/1905
- shift-issue: https://github.com/PyAutoLabs/PyAutoMind/issues/670 (follow-up)
- pending-release: PyAutoFit@https://github.com/PyAutoLabs/PyAutoFit/pull/1905

Merged on the human's command in chat.

- **What changed:** a search with a database `session` which is used again for another model or analysis tag gets a row of its own. It returned the result of the first fit.
- **Existing databases:** one written by such a search has only the first fit. The later ones must be run again.
- **Known:** `search.fit`, `SearchGridSearch(search).fit`, then `search.fit` of the first model raises `FileNotFoundError` with a session too now: `draft/bug/autofit/a_single_fit_fails_after_a_grid.md`.

## Original prompt

# A search with a database session returns the first fit's result…

Type: bug
Target: PyAutoFit
Repos:
- PyAutoFit
Themes:
- database
Difficulty: medium
Autonomy: supervised
Priority: high
Status: formalised
Consequence: judge
Witness: fitting a second model with the same search object and `session=...` gives the same answer as without a session, for a single fit and for a graph fit.
Review-minutes: 8
Unattended: ready
Lane: any

One search object made with `session=...` and used for a second model returns the result of the **first** fit, without an error.

Reproduced on `main` at be3ec24c0 with `af.DynestyStatic(name="one", session=session, seed=1)` and a 1D Gaussian. The first dataset has a normalization of 3, the second 8:

| | Fit A (truth 3) | Fit B (truth 8) |
|---|---|---|
| No session | 2.63 | 7.87 |
| With a session | 2.63 | **2.63** |

The database holds one row after both fits, so the second fit was taken as the first one, already complete. The identifier of the database paths probably stays that of the first model. PyAutoFit#1903 fixed a related fault, where `result_a.samples` could belong to fit B, but not this one.

Check every way a fit can use a database: `session=...`, a grid search, and `FactorGraphModel`. State on the PR what a user with an affected database should do.

Source: cloud Growth shift of 2026-12-27 (PyAutoMind#670).

<!-- formalised by the Intake (Conception) Agent on 2026-12-28 from file:/tmp/claude-0/s/430080212897/scratchpad/file2/session_reuse.md -->
