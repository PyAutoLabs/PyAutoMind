# Search guides: an argument that Zeus ignores, old text, and a page to render again

Type: maintenance
Target: workspaces
Repos:
- autofit_workspace
- autogalaxy_workspace
- autolens_workspace
Difficulty: small
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: glance
Witness: `guides/modeling/searches.py` of both workspaces logs no warning on an unknown argument, and `search_grid_search.py` names the search which it runs.
Review-minutes: 5
Unattended: ready
Lane: any
Filed: 2027-01-01

- `guides/modeling/searches.py` of autolens_workspace and autogalaxy_workspace passes `auto_correlations_settings` to `af.Zeus`, which ignores it with a warning. Use the argument that Zeus reads, or remove it.
- autofit_workspace `scripts/features/search_grid_search.py`, near line 175: the text says Dynesty, the code runs Nautilus.
- autofit_workspace `scripts/features/search_chaining.py` did not finish within 6 minutes on a loaded machine with the old Dynesty default. Measure it alone, and with 30 walk steps (PyAutoFit#1925).
- autogalaxy_workspace `scripts/ellipse/modeling.py:221` says that 200 live points are the default; it is 50.
- After the next release, render `markdown/overview/overview_1_the_basics.md` of autofit_workspace again: it shows a run with 5 walk steps.

Source: cloud shift 2027-01-01-pm, autolens_workspace#783, autogalaxy_workspace#304 and autofit_workspace#191.
