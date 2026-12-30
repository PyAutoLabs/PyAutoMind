- completed: 2026-12-30
- library-pr: https://github.com/PyAutoLabs/PyAutoFit/pull/1919
- shift-issue: https://github.com/PyAutoLabs/PyAutoMind/issues/677
- pending-release: PyAutoFit@https://github.com/PyAutoLabs/PyAutoFit/pull/1919

Cloud Growth shift of 2026-12-29. Merged on the human's command in chat ("Merge last night prs").

- **What changed:** Every test run has its own output folder.

## Original prompt

# A serial test run deletes the output of a parallel one in the same checkout

Type: test
Target: PyAutoFit
Repos:
- PyAutoFit
Difficulty: small
Autonomy: safe
Priority: low
Status: formalised
Consequence: notify
Witness: `pytest -n 2 test_autofit/database` and a serial `pytest test_autofit/database` pass when started together in one checkout.
Review-minutes: 0
Unattended: ready
Lane: any
Filed: 2026-12-29

`test_autofit/conftest.py` (lines 44 to 47) puts the output folders of the xdist workers inside the folder which a serial run cleans. Nine database tests failed on 2026-12-29, most likely for this reason; they pass alone.

Source: cloud Growth shift of 2026-12-29.
