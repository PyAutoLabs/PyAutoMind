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
