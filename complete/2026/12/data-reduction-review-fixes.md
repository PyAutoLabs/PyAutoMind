Fixes for an independent Astra review (gpt-6.3-astra, 2026-12-13) of data-reduction phases 0-4,
groups A and C on the human's ruling ("Fix A and C first").

Library (PyAutoReduce#112):
- 1 (blocker): shared JWST-safe exposure identity in validation; duplicates are rejected.
- 4: native-frame star selection on up-the-ramp detectors uses DQ saturation.
- 7: Gaia caches must cover the footprint and carry DR3 ra/dec.
- 8: Gaia queries are bounded on a daemon thread.
- 11: star fits always exclude saturated and unusable DQ pixels.
- 12: `chi2_nu` is over the fit region (`core_chi2` kept separately).
- 13: positions are averaged in the tangent plane.
- 14: the NIRC2 xfail now asserts only the final contract.
- 15: the F160W evidence links point at the Cortex ledger.

Workspace (autoreduce_workspace#15):
- 2 (blocker): the Keck tutorial loads detector-native unless the product conforms.
- 3: ACS and NIRCam frame products load native.
- 10: maturity surfaces are built from a fixed inventory, with deletion and duplicate checks.

Library tests went from 479 to 501 passed; every new test fails on the old code.

Not done: carrying confirmed star identities through the exposure WCS (finding 4's second
suggestion). The edited tutorials compile but were not run end to end. Group B (findings 5,
6, 9) awaits the human's ruling. Review and triage:
Science/scratch/data_reduction_astra_review_p0_p4/.

- issue: https://github.com/PyAutoLabs/PyAutoReduce/issues/111
- library-pr: https://github.com/PyAutoLabs/PyAutoReduce/pull/112
- workspace-pr: https://github.com/PyAutoLabs/autoreduce_workspace/pull/15

## Original prompt

# Fix the Astra review findings on data-reduction phases 0-4 (groups A and C)

Type: bug
Target: PyAutoReduce
Repos:
- PyAutoReduce
- autoreduce_workspace
Themes:
- reduce
Difficulty: medium
Autonomy: supervised
Priority: high
Status: formalised
Consequence: judge
Witness: each group A finding (1, 2, 3, 4, 7, 8, 10, 11, 12, 13, 14) has a regression test or a documented check that fails on the pre-fix code and passes after; the four F160W maturity evidence links point at the PyAutoCortex reduce_hst_f160w ledger; the PyAutoReduce suite and the workspace `--check` pass.
Review-minutes: 20
Unattended: ready
Lane: any
Epic: data-reduction
Filed: 2026-12-13
Issued: 2026-12-13
Issue: https://github.com/PyAutoLabs/PyAutoReduce/issues/111

An independent Astra review (gpt-6.3-astra, 2026-12-13) of every data-reduction phase 0-4
merge found 15 problems; the session verified findings 1, 2, 4, 7, 10 and 15 against the code.
The human ruled: "Fix A and C first". Group B (findings 5, 6, 9: method changes) waits for
the human's ruling. The full review and the triage are in
`C:\Users\Jammy\Workspace\Science\scratch\data_reduction_astra_review_p0_p4\` (astra_review.md,
TRIAGE.md).

## Group A (mechanical fixes)

PyAutoReduce:
- 1 (blocker): validation derives exposure identity from the filename before the first
  underscore when ROOTNAME is absent, so JWST exposures in a visit collide (shared PSF models,
  overwritten stamps). Use the identity logic of `package/frames.py:419-428` via a shared
  helper; reject duplicates; two-exposure JWST test.
- 4: `frame_epsf._prepare_frame` still applies the full-well / EXPTIME cut to WFC3/IR rate
  images and the old `find_stars`; apply 4a's up-the-ramp DQ policy.
- 7: Gaia cache hits are not checked for footprint coverage or required columns.
- 8: the Gaia timeout does not bound the worker thread; a hung request can keep the process
  alive at exit.
- 11: star fits inherit AstroDrizzle `final_bits`, which can accept saturated pixels (bit 256);
  use a separate star-fitting DQ policy that always excludes saturation.
- 12 (minor): aliasing reduced chi-squared uses the core pixel count with all fit parameters.
- 13 (minor): exposure-derived positions are averaged as plain RA/Dec (RA wrap).
- 14 (minor): the NIRC2 strict-xfail test asserts current caveats, so a real fix would not
  show as an unexpected pass.

autoreduce_workspace:
- 2 (blocker): the Keck tutorial loads NIRC2 mosaics with `orientation="wcs"` and calls them
  north-up, against the phase 1b contract (NIRC2 pixels are not rotated; bug filed).
- 3: ACS and NIRCam individual-exposure tutorials load detector-frame exposures with
  `orientation="wcs"`, which the FITS guide says refuses them.
- 10: `tools/maturity_surfaces.py --check` builds the README table from the README itself, so
  a deleted instrument row passes; only the first marker block is handled.

## Group C (record)

- 15: PyAutoCortex already has `projects/reduce_hst_f160w.md`; phase 2 wrongly said it did not.
  Repoint the four F160W `evidence:` links in `autoreduce/maturity.yaml` and the two F160W
  decision pages to the Cortex ledger (keep the PyAutoReduce#97 comment as additional
  evidence); retire `draft/maintenance/pyautocortex/register_reduce_hst_f160w_in_cortex.md`.
