- completed: 2026-12-28
- library-pr: https://github.com/PyAutoLabs/PyAutoFit/pull/1906
- shift-issue: https://github.com/PyAutoLabs/PyAutoMind/issues/670 (follow-up)
- pending-release: PyAutoFit@https://github.com/PyAutoLabs/PyAutoFit/pull/1906

Decided by the human on 2026-12-28: raise an error. Merged on their command in chat.

- **What changed:** `agg.add_directory` raises an `AggregatorException` if two fits with the same settings, model and unique tag have another `name` or `path_prefix`. All folders are checked before the first is added. The path prefix of every fit is recorded.
- **New refusals:** a grid search cell, or a fit of a sensitivity mapping, with the settings and model of an ordinary fit.
- **Existing databases:** one made from such folders is mixed. Build it again. A row without a path prefix is not refused for that, so the first folder added to an older database can still be mixed with it.
- **Left:** `draft/bug/autofit/sensitivity_and_ep_fits_share_a_database.md`, `draft/bug/autofit/adding_a_grid_or_graph_folder_twice.md`.
- **Review:** twice, nothing blocking. The last commit, which fixes two minor findings, was not reviewed again.

## Original prompt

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
Unattended: ready
Lane: any

# Fits with the same name in different folders are mixed if they are added to a database

Two fits with the same settings, model, `unique_tag` and `name` but another `path_prefix` (e.g. `lens_0/a` and `lens_1/a`) have the same identifier. If their output folders are added to one database (`Scraper`, `agg.add_directory`), they become one row. It has the maximum log likelihood of the first and the samples of the second. The only sign is the warning "Fit already existed with identifier".

A later fit with a `session` and a third prefix is then given this row, without an error. `DatabasePaths.check_name` cannot refuse it, as the scraper only records the path prefix of fits with a custom identifier (`autofit/database/aggregator/scrape.py`, `_fits`).

Reproduced on 2026-12-28 with data whose best log likelihoods are about 10 (`lens_0`), 510 (`lens_1`) and 910 (`lens_2`): after scraping the first two, fits of all three with a session return 494.

**Done in PyAutoLabs/PyAutoFit#1906, not merged yet.** Do not start this again; close it out after the merge.

- Record the path prefix of every scraped fit, so that `check_name` works for them.
- **Decided by the human on 2026-12-28: raise an error** when a second folder would be put in the row of another fit, like the one for a custom identifier (`_check_custom_identity`). It names both folders and says to use a different `unique_tag` for each. It must leave the database as it was before the call.
- Rows of databases which were scraped before have no path prefix. Do not refuse these for that alone.
- Adding the same folder twice must stay possible where it is now.

Witness: scraping `lens_0/a` and `lens_1/a` with different data never gives a row with values of both.

Target: PyAutoFit

<!-- formalised by the Intake (Conception) Agent on 2026-12-28 from file:/home/user/shift/scratch/pr/scr.md -->
