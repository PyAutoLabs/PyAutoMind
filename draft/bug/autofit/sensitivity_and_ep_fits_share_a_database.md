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

The error for ordinary fits of another name (PyAutoFit branch `claude/epic-allen-jsb774`) does not cover them: their `search.json` records an empty name and path prefix, and the user cannot give them a `unique_tag`. An error would stop such folders from being added at all, so they should get rows of their own.

- One way: use the name of the cell or step (`paths.for_sub_analysis`) in the identifier of the row, in the scraper only, so that the folders and resumed fits do not change.
- Keep the rows of ordinary fits and grid searches as they are.
