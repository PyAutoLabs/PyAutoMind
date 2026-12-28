- completed: 2026-12-28
- library-pr: https://github.com/PyAutoLabs/PyAutoFit/pull/1905
- shift-issue: https://github.com/PyAutoLabs/PyAutoMind/issues/670 (follow-up)
- pending-release: PyAutoFit@https://github.com/PyAutoLabs/PyAutoFit/pull/1905

Decided by the human on 2026-12-28: raise an error. Merged on their command in chat.

- **What changed:** `FitNameMismatch` if the database row of a fit was made with another `name` or `path_prefix`. It is raised before anything is written, and says to use another `unique_tag`. A grid search checks all of its cells before the first is fitted.
- **Still found:** other spellings of the same folder, and rows of releases until 2024, which have the unique tag in the path prefix.
- **New refusal:** a grid search with a cell that has the model of another fit in the database, also with the same name.
- **Left:** rows scraped from output folders do not record the path prefix: `complete/2026/12/scraped-fits-with-the-same-name.md`.
- **Review:** the last commit, which fixes four findings of the review, was not reviewed again.

## Original prompt

# Two searches with different names share one result in a database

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
Witness: `af.Drawer(name='a', session=session)` and `af.Drawer(name='b', session=session)` with the same settings and model but different data give the same answers as without a session.
Review-minutes: 8
Unattended: ready
Lane: any

Two searches made with the same `session=...` that differ only in `name` (or `path_prefix`) share one row, so the second returns the result of the **first**, without an error. The name is not part of the identifier, and the database looks a fit up by its identifier alone.

Reproduced on 2026-12-28, on `main` and on the branch which fixes the reuse of one search object:

| | name `a` | name `b`, other data |
|---|---|---|
| No session | 10.0 | 110.0 |
| With a session | 10.0 | **10.0** |

Without a session the name gives each fit its own folder. Users are told to set `unique_tag` for different datasets, which avoids this, but nothing warns if they do not.

Decide between an error or a warning when the row found has another name or path prefix, and making them part of the row's id. The second would mean that fits in existing databases are not found again.

**Decided 2026-12-28: raise an error.** Done in PyAutoLabs/PyAutoFit#1905, not merged yet. The scraped rows, which do not record the path prefix, are in `complete/2026/12/scraped-fits-with-the-same-name.md`.

Source: review of the PyAutoFit database fixes, 2026-12-28 (follow-up of PyAutoMind#670).

<!-- formalised by the Intake (Conception) Agent on 2026-12-28 from file:/tmp/claude-0/s/430080212897/scratchpad/file3/names_share.md -->
