# Adding a grid search or graph fit folder twice fails

Type: bug
Target: PyAutoFit
Repos:
- PyAutoFit
Themes:
- database
Difficulty: small
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Witness: an output folder with a grid search, and one with a graph fit, can each be added to a database twice, and the rows are those of the first time.
Review-minutes: 4
Unattended: ready
Lane: any
Filed: 2026-12-28

Adding the output folder of an ordinary fit to a database twice works. With a grid search, or a fit which has an `analyses/` folder (a graph of analyses), the second time raises an `IntegrityError` of SQLAlchemy.

`Scraper._grid_searches` always makes a new row for the grid search, and `Scraper._fits` always makes new rows for the child analyses (`autofit/database/aggregator/scrape.py`), also if they are there. So a user cannot add new fits to a database by adding the whole output folder again.

Two grid searches with the same `unique_tag` (or both without one) but different cells fail in the same way, as the row of a grid search has its `unique_tag` as identifier (`GridSearchOutput.id`).

Nothing is written when this happens. All three were reproduced on `main` at `f84abdfdc`.

- Use the row which is there, as for ordinary fits.
- Two different grid searches need different identifiers, or a clear error.

The same is true of a sensitivity mapping, whose folder is marked as that of a grid search. Two mappings without a `unique_tag` also have the same rows for their cells (`_row_id_of`), so the row of the mapping must not be used for another one without the check of `Scraper._check_sub_fit`. Since PyAutoFit#1907 an unfinished output of a finished fit is skipped, so only a finished graph fit still fails.

Source: review of the scraper error for shared rows, 2026-12-28.
