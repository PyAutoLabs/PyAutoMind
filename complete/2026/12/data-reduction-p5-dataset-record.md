Phase 5 of the data-reduction epic: the per-dataset record.

Every reduced dataset folder now holds `reduction.png` (one QA sheet) and `reduction.md` (maturity
status first, then one section per stage, settings against defaults, warnings, frame facts and
software versions), both generated from `reduction.json`. `autoreduce.report(path)` regenerates
them for older datasets. Human review of the witness sheets added `weight.fits` as a mosaic product,
legend-only route cues, and an asinh S/N stretch (linear within ±3, up to the 99.5th percentile).
`work/` is deleted after success unless `TargetSpec.keep_work=True`; matplotlib is a base
dependency, loaded only when a report is made. The workspace output guide is rewritten around the pair.

Witness: fresh ACS F814W and WFC3/IR F160W reductions of slacs0946 answer every witness question
from the two files; older SLACS reductions regenerate and say what their records lack.
531 library tests pass.

Open threads: the witness runs were offline (stars from the locus, not Gaia); the IR held-out
bright-half reduced chi-squared is 43 against a median of 1.14 (undersampling; phase 6/7).

- issue: https://github.com/PyAutoLabs/PyAutoReduce/issues/115
- library-pr: https://github.com/PyAutoLabs/PyAutoReduce/pull/116
- workspace-pr: https://github.com/PyAutoLabs/autoreduce_workspace/pull/16

## Original prompt

# Data reduction phase 5: the per-dataset record (reduction.png and reduction.md)

Type: feature
Target: PyAutoReduce
Repos:
- PyAutoReduce
- autoreduce_workspace
Themes:
- reduce
- visualization
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Witness: for one ACS and one WFC3/IR reduction, a reader given only `reduction.png` and `reduction.md` can answer which exposures, what scale / pixfrac / kernel, which noise calibration and its k, which PSF route, how good the PSF is on stars (number and picture), what was non-default and what warnings fired; `autoreduce.report` regenerates the pair for a dataset reduced before this phase.
Review-minutes: 20
Unattended: ready
Lane: wsl-data
Epic: data-reduction
Phase: 5
Filed: 2026-12-12
Issued: 2026-12-13
Issue: https://github.com/PyAutoLabs/PyAutoReduce/issues/115

Phase 5 of the `data-reduction` epic (ledger:
`draft/feature/autoreduce/data_reduction_epic.md`). Library first:
PyAutoReduce, then autoreduce_workspace.

## Why

The human, 2026-12-12: "I should be able to open at most 2 files (one image,
one text based) to understand how its data was reduced, how good the PSF fit
to stars was, other steps and choices."

The epic's rule R6: each reduced dataset folder holds `reduction.json`
(machine record, exists) plus two human files generated from it:
`reduction.png` and `reduction.md`. A dataset comes from one call and one
record; composites assembled from several folders are what this replaces.

Today `reduction.json` (`autoreduce/package/provenance.py`) already records
software, the full TargetSpec, acquire (exposures, exposure_facts), align,
drizzle, calibration, noise, psf, bad_pixel_policy, package, frames. The
library writes no image and no human-readable report (no matplotlib
anywhere). The F160W 1430 modelling dataset needs five sources to
reconstruct (a `provenance.json`, a `reduction.json`, a `stdpsf.json`, a
journal, a build script). No QA image is in any dataset folder. `work/`
drizzle intermediates stay inside the dataset folder (inferred from
`pipeline.py:945`).

## Scope

- `reduction.png`: one sheet with data, noise map, signal-to-noise, weight /
  coverage, exposure footprint, PSF (linear and log), star stamps with model
  and residual and the phase-4 numbers, and the blank-sky histogram against
  the noise map. Fit-type cues go in legends only (the human's figure rule).
- `reduction.md`: the maturity status of this instrument x filter x product
  first; then one section per stage (acquire, align, drizzle, noise, PSF,
  package, frames) giving what was done, each dial against its default, the
  measured quality, and warnings; then software versions with the git
  commit. Written for a reader who opens only this file. Follow Brain
  `skills/WRITING_STYLE.md`.
- Both are generated from `reduction.json`, written by the package stage and
  re-creatable with `autoreduce.report(path)` so existing datasets (the SLACS
  reductions in both projects) can be regenerated without re-reducing.
  matplotlib becomes a base dependency; say so in the PR.
- Frame products get the same pair inside `frames/`.
- Stop leaving `work/` intermediates in the dataset folder, or document them
  in `reduction.md`.
- `guides/output_contract.py` (autoreduce_workspace) is rewritten around the
  pair.
- Show the frame facts recorded by phase 1b in `reduction.md`.

## Out of scope

- The star tests themselves (phase 4) and new PSF routes (phase 6).
- Ruling maturity rows; `reduction.md` reads the record (phase 2), it does
  not set it.

## Dependencies

Needs phase 4 (the star numbers and stamps the sheet shows). Reads the
maturity record from phase 2 and the frame facts from phase 1b where they
exist. Phase 7 needs this phase. Rulings D1-D3 do not affect it.

## Evidence

- `autoreduce/package/provenance.py` (current `reduction.json`).
- The SLACS reductions in `Science/complete/reduce_hst_f814w` and
  `Science/development/reduce_hst_f160w` (regeneration targets), including
  the F160W 1430 modelling dataset and its five provenance sources.
- PyAutoReduce `pipeline.py:945` (`work/` intermediates).
