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

**Decided 2026-12-28: raise an error.** Done in PyAutoLabs/PyAutoFit#1905, not merged yet. The scraped rows, which do not record the path prefix, are in `fits_with_the_same_name_in_different.md`.

Source: review of the PyAutoFit database fixes, 2026-12-28 (follow-up of PyAutoMind#670).

<!-- formalised by the Intake (Conception) Agent on 2026-12-28 from file:/tmp/claude-0/s/430080212897/scratchpad/file3/names_share.md -->
