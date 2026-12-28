- completed: 2026-12-28
- library-pr: https://github.com/PyAutoLabs/PyAutoFit/pull/1905
- shift-issue: https://github.com/PyAutoLabs/PyAutoMind/issues/670 (follow-up)
- pending-release: PyAutoFit@https://github.com/PyAutoLabs/PyAutoFit/pull/1905

Merged on the human's command in chat.

- **What changed:** the child analyses of a graph fit are read from its output folder in the order of the factors (`analysis_2` before `analysis_10`), not that of the file system, so datasets stay with their factors.
- **Existing databases:** one built from such folders can have the wrong order. Delete the file and build it again.

## Original prompt

# Loading a graph fit's output folder can swap the datasets between factors

Type: bug
Target: PyAutoFit
Repos:
- PyAutoFit
Themes:
- database
- graphical
Difficulty: small
Autonomy: supervised
Priority: high
Status: formalised
Consequence: judge
Witness: for a graph fit of 12 factors, factor i of a fit loaded from the output folder holds dataset i, in the database and in the classic aggregator, whatever order the file system lists the folders in.
Review-minutes: 5
Unattended: ready
Lane: any

`SearchOutput.children` (`autofit/aggregator/search_output.py`, line 653 at be3ec24c0) lists the factors with an unsorted `glob("analyses/*")`. The database scraper numbers the children in that order. So factor 0 of a loaded graph fit can hold the dataset of factor 7, without an error.

On `main`, 12 folders `analysis_0` to `analysis_11` came back as 7, 0, 4, 6, 1, 11, 8, 5, 9, 2, 3, 10. The order depends on the file system. A fit written with `session=...` does not have the fault.

Sort by the number, not by the text: `analysis_10` must come after `analysis_9`. Look for other unsorted `glob` or `rglob` calls in the aggregator whose order matters. Databases already loaded from such folders keep the wrong order, so say on the PR that they must be made again.

Source: cloud Growth shift of 2026-12-27 (PyAutoMind#670).

<!-- formalised by the Intake (Conception) Agent on 2026-12-28 from file:/tmp/claude-0/s/430080212897/scratchpad/file2/children_order.md -->
