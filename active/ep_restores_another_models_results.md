# EP returns another model's results from a shared output folder

Type: bug
Target: PyAutoFit
Repos:
- PyAutoFit
- autofit_workspace_test
Themes:
- graphical-ep
Difficulty: medium
Autonomy: supervised
Priority: high
Status: active
Consequence: judge
Witness: a unit test runs `factor_graph.optimise` twice with the same `paths` and a different shared prior, and the second result matches a run in an empty folder.
Review-minutes: 10
Unattended: needs-slicing
Lane: any
Epic: graphical-ep
Filed: 2026-12-17
Issued: 2026-12-17
Parent: PyAutoFit#1868 (EP conformance suite)

## What happens

Run EP, change a prior, and run it again with the same output name: the second run returns the first run's posterior, with no warning. Each factor search finds a completed fit in its folder and loads it.

`factor_graph.optimise(af.DynestyStatic(...), paths=af.DirectoryPaths(name="ep_fit"), max_steps=2)`, run in separate processes:

| Run | Shared parameter |
|---|---|
| Uniform prior, empty folder | 1.538 +/- 0.179 |
| then Gaussian prior, same folder | 1.538 +/- 0.178 |
| Gaussian prior, empty folder | 1.480 +/- 0.169 |
| then Uniform prior with both data sets moved by -0.8, same folder | 1.538 +/- 0.179 |
| the same, empty folder | 0.747 +/- 0.188 |

An ordinary fit would not do this for a changed prior: the model is part of its identifier, so it gets a new folder.

## Cause

`SearchFactorOptimiser.optimise` writes to `<parent>/<factor name>/optimization_<n>`. Nothing in that path depends on the factor's model or the cavity, and the parent's identifier does not change with the priors. With `paths=None` the parent is `Identifier(factor_graph)`, which came out the same for every search, prior and number of factors tried, so there a changed search is not noticed either. With `paths` given, a changed search does get its own folder.

## To decide in the plan

- Put the graph's model in the parent identifier, or check the stored model against the cavity before loading a completed step. The cavity check would also catch a factor whose neighbours changed.
- Whether changed data should be caught. An ordinary fit does not, unless `analysis_tag` is set.
- Existing EP output folders will not be found under a new identifier.
