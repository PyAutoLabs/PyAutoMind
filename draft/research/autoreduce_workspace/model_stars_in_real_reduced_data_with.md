# Model stars in real reduced data with PyAutoFit + PyAutoArray + DatasetModel…

Type: research
Target: autoreduce_workspace
Repos:
- autoreduce_workspace
- PyAutoMind
Difficulty: too-large
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Witness: for every validation star in the chosen reductions, the PyAuto fit's flux, position and chi2_nu match PyAutoReduce `fit_star`'s for that star to a tolerance the plan sets, or the README names each mismatch and the side at fault
Review-minutes: 14
Unattended: needs-slicing
Lane: local-dev

PyAutoReduce already fits stars in many ways (`autoreduce/validation/star_tests.py::fit_star`: least-squares `flux * PSF(dx, dy) + bkg`, reporting chi2_nu, core RMS / peak, peak residual; drizzle side with the shipped `psf_full`, exposure side with frame ePSFs or the STScI library PSF; held-out and aliasing tests), and every reduction records those numbers in `reduction.json`'s `validation` block. It does all of this without the PyAuto framework, on purpose (PyAutoReduce never imports autoarray/autofit).

That independence makes it a good sanity check of the PyAuto side. Fit the same stars, in the same real data, with the same PSF and noise, using PyAutoFit for the search, PyAutoArray for the data, mask, grid, PSF convolution and noise, and `DatasetModel` for each star's sub-pixel offset (and, once PyAutoArray#750 lands, the per-exposure linear map / `from_wcs`). Then check that the two routes agree: flux, position and chi-squared per star, to a stated tolerance. Where they disagree, find out which side is wrong.

This is a sanity check for now, not a feature: the point is that every tool we use is self-consistent, and that the result is written up as documented, runnable scripts we can build on (joint inversions across exposures, PSF checks for lens fits).

## Scope
- Real data: a reduction already on disk with a `reduction.json` validation block — e.g. the SDSS J1430+4105 F160W exposures and mosaic (autolens_workspace `dataset/imaging/slacs1430+4105_hst/f160w/`, autoreduce_workspace F160W outputs) and one ACS/F814W reduction.
- Both sides: mosaic (shipped `psf_full`) and at least one exposure (its frame PSF), so `DatasetModel` offsets are exercised across frames.
- Same pixels, mask, noise (including the star's own Poisson term where PyAutoReduce adds it), same PSF array, same free parameters (flux, sub-pixel shift, constant background).
- Written as numbered, documented scripts with a short README of what agreed and what did not.

## Where it lives (human, 2026-12-18)
Filed under autoreduce_workspace only because the new repo is not in repos.yaml yet; slice 1 births it, and later slices target it.

A new `autoreduce_workspace_test` repo. PyAutoReduce never imports PyAuto libraries, and autoreduce_workspace's `config/build/check_imports.py` fails any script that imports autofit, so neither can hold it. The data are read from autoreduce_workspace / autolens_workspace outputs and never edited there.

## Open for the plan
- How a star is rendered on the PyAuto side: PSF kernel shifted by `DatasetModel.grid_offset` versus a point light profile convolved with the PSF.

## Slices
1. **Birth `autoreduce_workspace_test`**: repos.yaml entry (repos_sync), the workspace_test skeleton (config, smoke runner, CI), a `check_imports` that allows autofit + autoarray, Heart registration. *Witness:* the repo is in repos.yaml and its CI is green on a smoke list holding one import-check script.
2. **Mosaic stars**: fit every validation star of one reduction's mosaic (J1430 F160W) with the shipped `psf_full`, PyAutoFit + PyAutoArray, and compare with `fit_star` run on the same stamps. *Witness:* flux, position and chi2_nu agree per star to the plan's tolerance, or the README names each mismatch and the side at fault.
3. **Exposure stars with `DatasetModel`**: the same stars on at least one calibrated exposure with its frame PSF, the star's sub-pixel position carried by `DatasetModel.grid_offset`. *Witness:* as slice 2 on the exposure, and each star's fitted position agrees with its WCS-predicted position to a stated tolerance.
4. **Linear map and write-up** (after PyAutoArray#750 merges): repeat slice 3 with `DatasetModel.from_wcs`, checking it against PyAutoArray's `orientation.py` Jacobian helpers and the PyAutoReduce frames manifest; write the README of what agreed. *Witness:* positions across exposures agree under `from_wcs` to the plan's tolerance, and the README records every comparison.

<!-- formalised by the Intake (Conception) Agent on 2026-12-18 from file:/tmp/claude-1000/-home-jammy-Code-PyAutoLabs/a09d91ed-c40e-4865-8013-f13fca14444e/scratchpad/intake_star.md -->
