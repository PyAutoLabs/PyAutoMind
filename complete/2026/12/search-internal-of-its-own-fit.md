- completed: 2026-12-28
- library-pr: https://github.com/PyAutoLabs/PyAutoFit/pull/1903
- shift-issue: https://github.com/PyAutoLabs/PyAutoMind/issues/670
- pending-release: PyAutoFit@https://github.com/PyAutoLabs/PyAutoFit/pull/1903

Cloud Growth shift of 2026-12-27. Merged on the human's command in chat ("Prm all").

- **What changed:** `result_a.search_internal` and `result_a.samples` belong to fit A, or are `None`, after the same search object has fitted model B. They could be those of B.
- **Not fixed:** with a database `session`, the second fit still returns the result of the first.

## Original prompt

# search_internal of a result can return another fit's sampler

Type: bug
Target: PyAutoFit
Repos:
- PyAutoFit
Themes:
- results
Difficulty: small
Autonomy: supervised
Priority: normal
Status: formalised
Filed: 2026-12-27
Consequence: judge
Witness: with one search object that resumes fit A and then runs fit B, `result_a.search_internal` returns the sampler of A or `None`, never that of B; the same holds for `result_a.samples`.
Review-minutes: 8
Unattended: ready
Lane: any

`Result.search_internal` loads from `self.paths` when the sampler is not in memory. `paths` belongs to the search, so once the search has run a second fit it points at the folder of that fit.

Reproduced on `main` on 2026-12-27, with `DynestyStatic` and the `search_internal` output switched on:

1. Fit A finishes.
2. A new search with the same name resumes A and gives `result_a`. The same search object then fits model B.
3. `result_a.search_internal` returns the sampler of B: its best log likelihood is that of B, not of A.

`result_a.samples` was right in this test, because the samples were in memory. `Result.samples` has the same fallback to `self.paths.samples`, so it is exposed whenever they are not. No case of that was found.

PyAutoFit#1902 fixed the same fault for cached images with `Result.cache_files`, which remembers the folder of the fit. The same idea should work here.

Source: follow-up of the cloud Growth shift of 2026-12-27 (PyAutoMind#669).

<!-- formalised by the Intake (Conception) Agent on 2026-12-27 from file:/tmp/claude-0/s/169261710173/scratchpad/file/search_internal_of_a_resumed_result_can_be_another_fits.md -->
