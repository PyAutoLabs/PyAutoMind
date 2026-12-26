- completed: 2026-12-26
- workspace-pr: https://github.com/PyAutoLabs/autolens_profiling/pull/595

autolens_profiling#595 merged on 2026-12-26 on the human's word. There was no GitHub issue or prompt: PyAutoArray merges had broken the profiling tests on `main` twice that day.

- **What changed:** the XLA stage map (`xla_attribution.py`) names library functions instead of line numbers. Three places need one statement inside a function, which is looked up in the installed source. An edit that only moves code no longer breaks it. A rename or a removed statement does, and `missing_library_names()` and a test say which.
- **Result:** on five compiled likelihoods the labels are the same except three instructions in each, which the old ranges had put in `pdip_solve` instead of `nnls_jacobi_preconditioning`.
- **Also fixed:** `test_factor_reuse_equals_the_library_fnnls`, which PyAutoArray#795 broke on `main`. It now compares the number of steps with #795's new step off.
- **Lesson:** run the autolens_profiling tests against a PyAutoArray change before proposing it. #794 and #795 each broke them, and PyAutoArray's own CI does not show it.
