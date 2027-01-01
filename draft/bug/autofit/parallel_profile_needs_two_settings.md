# Worker profiling fails unless two settings with the same name are both on

Type: bug
Target: PyAutoFit
Repos:
- PyAutoFit
Difficulty: small
Autonomy: supervised
Priority: low
Status: formalised
Consequence: glance
Witness: one setting turns worker profiling on; with it on, each worker writes a `.prof` file, and with it off none does and nothing fails.
Review-minutes: 2
Unattended: ready
Lane: any
Filed: 2026-12-31

`SneakyProcess.run` (`autofit/non_linear/parallel/sneaky.py`) starts the profiler if `profiling.parallel_profile` is on, but saves it if `test.parallel_profile` is on. With only the second on, `pr` does not exist and the worker ends in a `NameError`. With only the first on, the profile is never saved. Read, not run. The comment in `config/general.yaml` tells the user to set both.

Source: cloud shift 2026-12-31-pm, PyAutoFit#1921.

**Built on 2027-01-01, not merged:** PyAutoFit#1925. `profiling.parallel_profile` is the one setting left; autofit_workspace#191 removes the other from its config. Do not start it again. Cloud shift 2027-01-01-pm.
