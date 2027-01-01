# Warn when a completed fit is rerun with other data under the same name

Type: bug
Target: autofit
Repos:
- PyAutoFit
Difficulty: small
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Witness: rerunning a completed fit under the same name with other data logs a warning that names the output folder and both likelihoods, and returns the old result as today; with the original data there is no warning.
Review-minutes: 4
Unattended: ready
Lane: any
Filed: 2026-12-31

The identifier of a fit does not include its data. A completed folder fit which is rerun with other data under the same name therefore returns the result of the first data, without a message. This is so on `main`, and PyAutoFit#1921 does not change it. That PR makes *stopped* fits refuse other data, for one or two likelihood calls when they resume.

**Decided by the human, 2026-12-31:** warn. The fit still loads the old result, and does not raise an error.

- The check costs a likelihood call each time a finished fit is rerun, and with JAX a compilation. Keep it to one call, measure it for a pipeline of finished fits, and state it in the PR.
- `check_likelihood_function: false` and test mode skip it, as they skip the check of #1921.
- Say in the warning what to do: give the fit another name or `unique_tag`, or delete the folder.
- Find out whether a completed fit with a database does the same, and cover it if so.

Source: cloud shift 2026-12-31-pm, work on PyAutoFit#1921.

**Built on 2026-12-31, in PyAutoFit#1923, waiting for CI and `/prm`:** branch `claude/quirky-mayer-ohrtpo`, head 53f998f40. Do not start it again. Independently reviewed, clean. It covers fits with and without a database, and grid cells. The PR must say:
- One likelihood call for each completed fit loaded. Three finished lens fits (20-Gaussian MGE, JAX) took 0.54/0.16/0.16 s to load on main and 3.25/0.59/0.78 s with the check, one run each on a busy machine.
- Loading a completed JAX fit now starts JAX, so a later `Sensitivity(number_of_cores=4)` in the same process uses one core. `AnalysisImaging` did this before.
- A grid search or sensitivity map gives one warning for each cell. A simulator without a noise seed triggers it on every rerun.
- The error for an EP factor with changed data gave advice which led to the old posterior without an error. It now names the folder of the whole EP run.
