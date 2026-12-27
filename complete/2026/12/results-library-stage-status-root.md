- completed: 2026-12-27
- library-pr: https://github.com/PyAutoLabs/PyAutoFit/pull/1902
- shift-issue: https://github.com/PyAutoLabs/PyAutoMind/issues/669
- pending-release: PyAutoFit@https://github.com/PyAutoLabs/PyAutoFit/pull/1902

Cloud Growth shift of 2026-12-27. Merged on the human's approval in chat ("Yes do it all prm I approve").

- **What changed:** the results library reads a stage's own `status_root` (50044f7f7, d8c7dacc5). Stages without one are unchanged.

## Original prompt

# The results library reports finished fits as missing when a stage has its own status_root

Type: bug
Target: PyAutoFit
Repos:
- PyAutoFit
Difficulty: small
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Witness: for a campaign stage with `status_root: output_sed` and its zip under `output_sed/`, `ResultsLibrary.from_campaign(...).check()` reports `done`, as the collector's `check_success` does; a stage without one is unchanged.
Review-minutes: 5
Unattended: ready
Lane: any
Filed: 2026-12-26

`ResultsLibrary.from_campaign` (`autofit/results/library.py:301`) indexes only the campaign's `status_root`. A stage may set its own since bcccca21a, and the collector reads it through `Campaign.stage_status_root`, but the library was not updated.

Reproduced on `main` (d73d2c41a) with one finished `sed` result:

| `sed` stage | Collector | Library |
|---|---|---|
| no `status_root` | passes | done 1 |
| `status_root: output_sed` | passes | missing 1 (`no_result`) |

The likely fix is to index the campaign's root and the root of each expected stage when `roots` is not given. Update the docstring, which says the default is the campaign's `status_root`.

`publish_settings` (`autofit/campaign/spec.py:339`) also defaults to the campaign's root only. That default is documented, so ask before changing it.

Source: cloud Remodelling shift, 2026-12-26, left out when its bugs were filed; filed at the human's request after a review of the shift.
