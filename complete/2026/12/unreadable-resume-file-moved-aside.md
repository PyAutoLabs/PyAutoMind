- completed: 2026-12-27
- library-pr: https://github.com/PyAutoLabs/PyAutoFit/pull/1902
- shift-issue: https://github.com/PyAutoLabs/PyAutoMind/issues/669
- pending-release: PyAutoFit@https://github.com/PyAutoLabs/PyAutoFit/pull/1902

Cloud Growth shift of 2026-12-27. Merged on the human's approval in chat ("Yes do it all prm I approve").

- **What changed:** a damaged resume file is moved aside and the fit starts fresh (e53b4aa3b, 1e32cc03c, 3660937a1, f05d93b68). Any other error is raised and the file stays. Intact files still resume.
- **For users:** a resume file that refers to a renamed or moved class now raises. Dynesty and Nautilus also raise on a locked file.
- **Known limits:** about 2 in 1,900 damaged files give an error that is not recognised as damage. On a full disk each rerun can add a `search_internal.failed_<utc>/` folder.

## Original prompt

# Emcee, Zeus and BFGS fail on every rerun when their resume file is unreadable

Type: bug
Target: PyAutoFit
Repos:
- PyAutoFit
Themes:
- sampler
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Witness: for Emcee, Zeus and BFGS, truncating the resume file of an interrupted run makes the rerun warn, move `search_internal/` aside and finish; an intact file still resumes.
Review-minutes: 10
Unattended: ready
Lane: any
Filed: 2026-12-26

e98d4ccd8 made Dynesty and Nautilus move an unreadable resume file aside (`resume_state_usable`, `quarantine_search_internal` in `autofit/non_linear/checkpoint.py`) and start fresh. The other searches do not, so the fit fails on every rerun until someone deletes the file by hand.

Reproduced on `main` (d73d2c41a): each run was interrupted, its state file cut to half length, and the fit rerun twice. Both reruns raised.

| Search | File | Error |
|---|---|---|
| Emcee | `search_internal.hdf` | `OSError` (truncated file) |
| Zeus | `search_internal.dill` | `UnpicklingError` |
| BFGS (`LBFGS`) | `search_internal.dill` | `UnpicklingError` |

By reading only, NSS has the same gap: `FitContext.resume` checks that `nss_checkpoint.pkl` exists, not that it loads. Check `MultiStartGradient` too.

The dill files and the NSS checkpoint are written atomically, so a killed job should not truncate them. Emcee's HDF file is written in place, so it is the most exposed.

Zeus and BFGS declare no `resume_state`, although both resume, so the existing probe cannot be used on them as it stands. PyAutoFit#1901 edits the resume code of Emcee and Zeus; start from `main` after it merges.

Source: cloud Remodelling shift, 2026-12-26, left out when its bugs were filed; filed at the human's request after a review of the shift.
