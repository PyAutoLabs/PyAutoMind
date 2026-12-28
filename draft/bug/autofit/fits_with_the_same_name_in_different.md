# Fits with the same name in different folders are mixed in a database

Type: bug
Target: PyAutoFit
Repos:
- PyAutoFit
Difficulty: medium
Autonomy: supervised
Priority: high
Status: formalised
Consequence: judge
Witness: scraping `lens_0/a` and `lens_1/a` with different data never gives a row with values of both.
Review-minutes: 6
Unattended: needs-decision
Lane: any

# Fits with the same name in different folders are mixed if they are added to a database

Two fits with the same settings, model, `unique_tag` and `name` but another `path_prefix` (e.g. `lens_0/a` and `lens_1/a`) have the same identifier. If their output folders are added to one database (`Scraper`, `agg.add_directory`), they become one row. It has the maximum log likelihood of the first and the samples of the second. The only sign is the warning "Fit already existed with identifier".

A later fit with a `session` and a third prefix is then given this row, without an error. `DatabasePaths.check_name` cannot refuse it, as the scraper only records the path prefix of fits with a custom identifier (`autofit/database/aggregator/scrape.py`, `_fits`).

Reproduced on 2026-12-28 with data whose best log likelihoods are about 10 (`lens_0`), 510 (`lens_1`) and 910 (`lens_2`): after scraping the first two, fits of all three with a session return 494.

- Record the path prefix of every scraped fit, so that `check_name` works for them.
- Decide what the scraper does with the second folder: an error like the one for a custom identifier (`_check_custom_identity`), or a warning which names both folders and skips the second. An error stops people who add such folders now, whose databases are wrong.
- Adding the same folder twice must stay possible where it is now.

Witness: scraping `lens_0/a` and `lens_1/a` with different data never gives a row with values of both.

Target: PyAutoFit

<!-- formalised by the Intake (Conception) Agent on 2026-12-28 from file:/home/user/shift/scratch/pr/scr.md -->
