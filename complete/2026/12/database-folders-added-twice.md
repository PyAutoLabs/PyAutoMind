- completed: 2026-12-28
- library-pr: https://github.com/PyAutoLabs/PyAutoFit/pull/1908
- shift-issue: https://github.com/PyAutoLabs/PyAutoMind/issues/670 (follow-up)
- pending-release: PyAutoFit@https://github.com/PyAutoLabs/PyAutoFit/pull/1908

Merged on the human's command in chat ("fix it and prm once it's green"). A CI job was red by chance (`draft/test/autofit/the_smc_test_of_ep_conformance_fails.md`), and was run again on the human's word.

- **What changed:** the folder of a grid search, sensitivity mapping or finished graph fit can be added to a database again. Rows which are there are used again. A grid search is found by its cells, so different ones with the same `unique_tag`, or none, have a row each.
- **Unfinished copies** do not replace a finished grid search. One which is being made again is marked as not finished, without its old result.
- **Without cells on disk**, a grid search is skipped with a warning if its identifier is in the database.
- **New error:** a child analysis whose identifier is the custom identifier of another fit is refused before anything is added.
- **Left, very rare:** two copies of one grid search with other data, one of them unfinished, which are added in one call can be mixed.
- **Review:** by a separate agent. It found that a grid search in the folder of another was merged into it, and cases which were mixed. These are fixed, except for the one above.

## Original prompt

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
