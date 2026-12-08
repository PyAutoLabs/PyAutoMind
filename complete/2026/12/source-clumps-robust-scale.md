Merged 2026-12-08 as PyAutoArray#727 (9c1217abf) via human /prm; issue PyAutoArray#726 closed.

What shipped: `Inversion.source_clumps_from(..., scale="max", scale_percentile=99.0)`. `scale="max"` keeps today's behaviour; `scale="percentile"` thresholds against the reconstruction's 99th percentile, so the clump finder works on adaptive-mesh reconstructions whose maximum is an isolated spike (the max-scaled finder returned `[]` on four Euclid DR1 tiles, euclid_strong_lens_modeling_pipeline#78). An unknown `scale` raises.

Gates at PR-open: PyAutoArray 91 passed; witness spike mesh [] at max, 10-px clump at p99; targeted smoke 1/1; independent Opus review CLEAN; Heart GREEN dev-ship. No change made to the PR before merge.

- pending-release: PyAutoArray@https://github.com/PyAutoLabs/PyAutoArray/pull/727

## Original prompt

# `Inversion.source_clumps_from` needs a robust scale — thresholding against the raw maximum finds nothing on real adaptive-mesh reconstructions

Type: feature
Target: autoarray
Repos:
- PyAutoArray
Themes:
- source-reconstruction
Difficulty: small
Autonomy: supervised
Priority: medium
Status: formalised
Consequence: glance
Witness: `source_clumps_from(scale="max")` returns the same clumps as today on the existing tests (the default is unchanged), a unit test on a hand-built `Neighbors` mesh with an isolated spike plus a broad faint source returns `[]` at `scale="max"` and one clump of 3 or more pixels at `scale="percentile", scale_percentile=99.0`, and `visualize/general.yaml` `inversion:` carries the two new keys.
Review-minutes: 3
Unattended: ready
Verified: 2026-12-08 8d0e5bf1 (PyAutoArray)
Lane: any
Filed: 2026-09-16
Updated: 2026-09-16

## Origin

euclid_strong_lens_modeling_pipeline issue #78 (2026-09-16). `Inversion.source_clumps_from`
(`autoarray/inversion/inversion/abstract.py:1328`) keeps mesh pixels above
`threshold * max(reconstruction)`. On four real Euclid DR1 Hilbert/Delaunay reconstructions
(530 mesh pixels) the brightest pixel is an isolated spike 5-33x its brightest neighbour, so at
the default threshold 0.5 / min_pixels 3 the finder returns `[]` on 4/4 tiles. `subplot_mappings`
inherits the same blindness.

## Measured

On those same tiles, thresholding against the reconstruction's 99th percentile (`0.5 * p99`,
min 3 pixels) finds a compact 3-7 pixel clump on the source, 0.03-0.23" from the independent
MGE centre, on all four. Alternatives tried and rejected: neighbour-median smoothing annihilates
a compact 3-pixel source (one tile drops to no clump at all); neighbour-mean smoothing drifts the
peak onto a second knot; p95 swells the clump out to the whole bright region.

## Ask

Add a `scale` option to `source_clumps_from`, threaded through `mappings_from` and the
`visualize/general.yaml` `inversion:` block:

- `scale="max"` — today's behaviour, the default for back-compatibility.
- `scale="percentile"` with `scale_percentile=99.0`.

Consider making percentile the default after checking what it does to the autolens_workspace
`subplot_mappings` figures.

Unit test with an isolated spike plus a broad faint source on a hand-built `Neighbors` mesh; the
pipeline's `tests/test_wcs_dict.py` has one to mirror.

The pipeline currently implements this itself via the `pix_indexes=` bypass; once this is
released, switch the pipeline over to the library option.
