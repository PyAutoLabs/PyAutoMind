- completed: 2026-12-30
- library-pr: https://github.com/PyAutoLabs/PyAutoFit/pull/1917
- shift-issue: https://github.com/PyAutoLabs/PyAutoMind/issues/675
- pending-release: PyAutoFit@https://github.com/PyAutoLabs/PyAutoFit/pull/1917

Cloud Growth shift of 2026-12-29. Merged on the human's command in chat ("Merge last night prs").

- **What changed:** A Zeus fit leaves the handlers and level of the root logger as they were.

## Original prompt

# A Zeus test fails if its file is run alone

Type: bug
Target: PyAutoFit
Repos:
- PyAutoFit
Themes:
- samplers
Difficulty: small
Autonomy: supervised
Priority: low
Status: formalised
Consequence: judge
Witness: `pytest test_autofit/non_linear/search/test_conformance_backend.py -k falls_back` passes with JAX, alone and with `-n 2`.
Review-minutes: 4
Unattended: ready
Lane: any
Filed: 2026-12-28

`test_samples_from_falls_back_to_paths_samples[FileNotFoundError-Zeus]` fails every time if `-k falls_back` is used, or in some orders with `pytest -n`. It passes in the order of CI. The same on `main` at `f84abdfdc`.

The sampler of Zeus removes all handlers of the root logger when it is made (`zeus/ensemble.py`, `EnsembleSampler.__init__`), and so that of `caplog`. If the Zeus fit of the shared `backend_run` fixture is first made inside this test, the warning which it looks for is not captured.

This is also a fault for users: after a Zeus fit their own handlers of the root logger are gone, and its level is `INFO`. Restoring the handlers and level after the sampler is made (`autofit/non_linear/search/mcmc/zeus`) would fix both.

Source: the test runs of the scraper error for shared rows, 2026-12-28.
