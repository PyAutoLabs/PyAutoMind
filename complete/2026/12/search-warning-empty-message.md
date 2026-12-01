## search-warning-empty-message
- issue: https://github.com/PyAutoLabs/PyAutoFit/issues/1816
- completed: 2026-12-01
- library-pr: https://github.com/PyAutoLabs/PyAutoFit/pull/1817
- pending-release: PyAutoFit@https://github.com/PyAutoLabs/PyAutoFit/pull/1817
- summary: `warn_if_threads_unpinned` (autofit/non_linear/search/runtime.py) no longer raises the empty `SearchWarning("")` it used to raise beside the logged multiprocessing hint. The hint is unchanged. The two tests that caught `SearchWarning` now check the log (`caplog`), and a new test asserts that no empty-message warning is raised (it fails on base). `af.exc.SearchWarning` stays as a class, although nothing raises it any more.
- decision: the human ruled on 2026-12-01 to drop the empty warning rather than move the hint into the warning. The hint stays covered by Brain's noise_expected.yaml (log.WARNING entry), so no Brain change was needed.
- traps: `pytest -n 4` over test_autofit races on test_aggregate_fits.py (two workers writing one FITS file). Run the suite serially for a clean verdict.
- found-by: PyAutoBrain#792 witness (noise source), complete/2026/12/noise-expected-messages.md

## Original prompt

# SearchWarning raised with an empty message beside the multiprocessing hint

Type: bug
Target: PyAutoFit
Repos:
- PyAutoFit
Difficulty: small
Autonomy: safe
Priority: low
Status: formalised
Issued: 2026-12-01
Consequence: judge
Witness: `warn_if_threads_unpinned` with unpinned thread variables logs the multiprocessing hint and raises no `SearchWarning`; Heart's next noise board lists no `SearchWarning:autofit.non_linear.search.runtime:` key. A test fails on base.
Review-minutes: 5
Unattended: never
Lane: local-dev

## What happened

`autofit/non_linear/search/runtime.py` `warn_if_threads_unpinned` runs `warnings.warn(exc.SearchWarning(""))` immediately before it logs the real multiprocessing hint ("The non-linear search is using multiprocessing (number_of_cores>1), but the following environment variables are not all set to 1: …"). Users see a bare `SearchWarning:` with no text, and Heart's CLI-noise board files it as its own key, `noise:<repo>:SearchWarning:autofit.non_linear.search.runtime:`. It appears in PyAutoGalaxy (unit), autogalaxy_workspace, autolens_workspace and autolens_workspace_test (smoke). It was found while PyAutoBrain#792 added the expected-message list.

## What it should do

The human ruled on 2026-12-01: drop the empty `warnings.warn` and keep the `logger.warning` hint. The hint is already on Brain's expected-message list, so no Brain change is needed. Tests that caught `SearchWarning` check the log instead. The `SearchWarning` class stays.

Request (verbatim): "Fix it"
