- completed: 2027-01-02
- library-pr: https://github.com/PyAutoLabs/PyAutoFit/pull/1925
- workspace-pr: https://github.com/PyAutoLabs/autofit_workspace/pull/191
- pending-release: PyAutoFit@https://github.com/PyAutoLabs/PyAutoFit/pull/1925

Built by cloud shift 2027-01-01-pm, no issue. Reviewed by a separate agent. Merged on the human's command ("Yes to all fix and prm").

`profiling.parallel_profile` is the one setting left. The workspace config no longer has the other.

## Original prompt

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
