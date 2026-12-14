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
