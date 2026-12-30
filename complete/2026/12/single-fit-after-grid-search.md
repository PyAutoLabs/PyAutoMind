- completed: 2026-12-30
- library-pr: https://github.com/PyAutoLabs/PyAutoFit/pull/1917
- shift-issue: https://github.com/PyAutoLabs/PyAutoMind/issues/675
- pending-release: PyAutoFit@https://github.com/PyAutoLabs/PyAutoFit/pull/1917

Cloud Growth shift of 2026-12-29. Merged on the human's command in chat ("Merge last night prs").

- **What changed:** A search can fit on its own again after a grid search has used it.

## Original prompt

# A single fit fails after a grid search with the same search…

Type: bug
Target: PyAutoFit
Repos:
- PyAutoFit
Themes:
- database
- grid-search
Difficulty: small
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Witness: `search.fit(model)`, then `af.SearchGridSearch(search).fit(model, ...)`, then `search.fit(model)` again returns the first fit's result, with and without a session.
Review-minutes: 4
Unattended: ready
Lane: any

`search.fit(M)`, then `af.SearchGridSearch(search=search).fit(M, ...)`, then `search.fit(M)` again raises `FileNotFoundError: No samples_summary saved for fit ...`.

`GridSearch.fit` sets `self.paths.search = self` (`autofit/non_linear/grid/grid_search/__init__.py`, line 196) and does not set it back. The later single fit then has the identifier of the grid search and finds its completed output.

Without a session this fails on `main` too. With a session it worked before the fix of `complete/2026/12/a-search-with-a-database-session.md`, only because the database paths kept the row of the first fit.

Source: review of the PyAutoFit database fixes, 2026-12-28 (follow-up of PyAutoMind#670).

<!-- formalised by the Intake (Conception) Agent on 2026-12-28 from file:/tmp/claude-0/s/430080212897/scratchpad/file3/grid_then_single.md -->
