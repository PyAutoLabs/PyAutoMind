- issue: https://github.com/PyAutoLabs/PyAutoFit/issues/1870 (closed)
- completed: 2026-12-17
- library-pr: https://github.com/PyAutoLabs/PyAutoFit/pull/1871 — MERGED 2b68c81a1c on the human's word
- workspace-pr: https://github.com/PyAutoLabs/autofit_workspace_test/pull/122 — MERGED 4120698b69 (first, per the approved plan)
- pending-release: PyAutoFit@https://github.com/PyAutoLabs/PyAutoFit/pull/1871

### What shipped

- `ep_identity_from` (`expectation_propagation/identity.py`): an EP run's folder is named after each factor's model, which priors are shared, each factor's optimiser, the updater and whether prior factors are included. The same holds without `paths`, where every run used to share one folder.
- `max_steps` and the stopping tolerances are left out, so a run can be extended.
- `NonLinearSearch.check_completed_fit`: the first time EP reloads a factor's finished search, its best likelihood is recomputed, and a change raises `SearchException`. One likelihood per factor; switch `check_likelihood_function`.
- Analysis tags reach the EP folder.

### Traps

- Existing EP output is not reloaded, because every folder name changed.
- A custom updater with settings must override `ApproxUpdater.identity_from`, or its settings do not enter the name.
- The graph orders prior factors by prior id, which varies between runs of one script. The identity numbers priors by first appearance instead.

### Not done

- A completed fit outside EP is still reloaded without a data check.
- `test_script_mode_spawns_viewer_subprocess` fails when run alone, on `main` too: it patches `subprocess.Popen`, which breaks IPython's first import.

## Original prompt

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
