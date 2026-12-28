- completed: 2026-12-28
- library-pr: https://github.com/PyAutoLabs/PyAutoFit/pull/1907
- shift-issue: https://github.com/PyAutoLabs/PyAutoMind/issues/670 (follow-up)
- pending-release: PyAutoFit@https://github.com/PyAutoLabs/PyAutoFit/pull/1907

Merged on the human's command in chat ("prm it once it's green").

- **What changed:** each fit of a sensitivity mapping or of expectation propagation has a database row of its own. Its identifier also depends on the run and the folder of the fit in it. What fits write to disk is the same.
- **New errors:** two runs with the same identifier but other data (use a different `unique_tag`), and a database of an earlier version with a mixed row, if the run is added again (build it again).
- **Any fit which is added again:** the row gets all values of the output added last. It kept the old log likelihood and samples. An unfinished output does not replace a finished fit, and the samples are kept if `samples.csv` was deleted.
- **Older databases:** a row without a path prefix becomes entirely that of the output of the same name added last.
- **Left:** `draft/bug/autofit/adding_a_grid_or_graph_folder_twice.md`. One cell of a mapping with a unique tag, copied without the folder of the mapping, gets new rows.
- **Review:** after every commit, by a separate agent. It found three faults in the revisions, all fixed.

## Original prompt

# Fits of sensitivity mapping and EP share a database row

Type: bug
Target: PyAutoFit
Repos:
- PyAutoFit
Themes:
- database
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Witness: after the output folder of a sensitivity mapping with two cells is added to a database, the base fit of each cell has a row of its own, with its own log likelihood and samples.
Review-minutes: 6
Unattended: ready
Lane: any
Filed: 2026-12-28

The base fits of all cells of a sensitivity mapping have the same settings and model, so the same identifier, but other data. The same is true of the fits of factors with the same model, and of the steps of one factor, in expectation propagation. If the output folder is added to a database (`agg.add_directory`), they become one row, with the maximum log likelihood of the first and the samples of the last. The only sign is the warning "Fit already existed with identifier".

Reproduced on 2026-12-28: a mapping of two cells gives 4 output folders and 3 identifiers, and an EP fit of two equal factors 3 folders and 1 identifier.

The error for ordinary fits of another name (PyAutoLabs/PyAutoFit#1906) does not cover them: their `search.json` records an empty name and path prefix, and the user cannot give them a `unique_tag`. An error would stop such folders from being added at all, so they should get rows of their own.

- One way: use the name of the cell or step (`paths.for_sub_analysis`) in the identifier of the row, in the scraper only, so that the folders and resumed fits do not change.
- Keep the rows of ordinary fits and grid searches as they are.
