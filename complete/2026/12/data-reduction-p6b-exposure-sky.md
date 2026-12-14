Slice 6b of data-reduction phase 6: measure the sky per exposure.

HST frame products and the frame ePSF subtracted `MDRIZSKY` as if it were the sky. In the cached
inputs that keyword is MAST's, and on WFC3/IR (MDRIZTAB `skymethod='match'`) it holds only the
offsets between exposures: 0.00-0.10 e-/s against a blank sky of 0.44-0.54 e-/s on slacs1430+4105
F160W. Each chip's sky is now measured directly with `autoreduce.sky.measure_chip_sky`: a
sigma-clipped median of DQ-good pixels, sources masked, 15" around the target cut out. It is
subtracted from the frame products, and `MDRIZSKY` is recorded beside it, labelled as the
matching offset. JWST keeps `BKGLEVEL`; the mosaic is unchanged.

Witness: the library's sky is 0.5382 / 0.4566 / 0.4547 / 0.4437 e-/s against the project's
0.5426 / 0.4623 / 0.4601 / 0.4494 (-0.8 to -1.3%). The project's recipe reproduces its own numbers
exactly; source masking and using the whole chip explain the gap. The human ruled "Accept and ship".
Leftover sky in IR frame products: 0.45 -> ~0.007 e-/s (lens light). Frame ePSFs bit-identical.
ACS F814W measured sky is within 1% of MDRIZSKY (MAST uses localmin for ACS). 633 tests pass.

Shipped through Heart STALE (reduce repos not yet monitored; phase 9b) with the human's OK, after
a Heart RED override at the start_dev door (RED not in the reduce repos).

Found along the way: the library's `globalmin+match` drizzles fall back to `globalmin` (stsci.skypac
1.0.12 calls `iter_polygons_flat`, missing from spherical_geometry 1.4.0), filed as
`draft/bug/autoreduce/skymatch_broken_globalmin_match_silently_runs_globalmin.md`. `stdpsf._set_ivm_sky`
uses MAST's MDRIZSKY on IR, filed as `draft/bug/autoreduce/stdpsf_ivm_sky_uses_mast_mdrizsky_on_ir.md`.
Open cost: each ACS chip's sky is measured twice (about 1-2 min per four-exposure run).

- issue: https://github.com/PyAutoLabs/PyAutoReduce/issues/125
- library-pr: https://github.com/PyAutoLabs/PyAutoReduce/pull/126
- workspace-pr: https://github.com/PyAutoLabs/autoreduce_workspace/pull/20

## Original prompt

# Data reduction phase 6b: measure the sky per exposure

Type: feature
Target: PyAutoReduce
Repos:
- PyAutoReduce
- autoreduce_workspace
Themes:
- reduce
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Witness: on the four slacs1430+4105 F160W exposures the library's measured sky matches the project's 0.44-0.54 e-/s within 1% (c3q 0.54); IR frame products' blank-sky median near zero (was ~0.44); mosaic bit-for-bit unchanged; star tests unchanged.
Review-minutes: 20
Lane: wsl-data
Epic: data-reduction
Phase: 6b
Filed: 2026-12-14
Issued: 2026-12-14
Issue: https://github.com/PyAutoLabs/PyAutoReduce/issues/125

Slice 6b of phase 6 (`draft/feature/autoreduce/data_reduction_p6_promote_routes.md`), filed
when the human approved its plan on 2026-12-14. Heart RED at the door (not in the reduce repos);
the human overrode it.

## Plan (approved)

- `autoreduce/sky/exposure.py`: `measure_chip_sky` — sigma-clipped (2.5 sigma, 10 iters) median of
  DQ-good pixels with the target radius and dilated sources masked; level, scatter, pixel count,
  method; too few pixels is an error.
- `package/frames.py` (HST) and `psf/frame_epsf.py` subtract the measured sky; manifest records
  `sky_measured`, `sky_scatter`, `n_sky_pixels`, `mdrizsky` (labelled the matching offset),
  `sky_method`. JWST keeps `BKGLEVEL`.
- `package/provenance.py`, `report/text.py`: measured sky beside `mdrizsky` per chip; fix docstring.
- Workspace: sky passages in `hst_acs/individual.py`, `hst_acs/step_by_step.py`,
  `jwst_nircam/individual.py`, `guides/output_contract.py`.
- Explain why the drizzled mosaic's sky is near zero while `MDRIZSKY` is small.
- Tier + merge mode: effective level: supervised; merge mode: human /prm
