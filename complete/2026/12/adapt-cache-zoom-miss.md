The adapt-image cache missed on every lookup under `fits_are_zoomed: true`: the writer stored `native_for_fits` (zoomed arrays and a cropped mask), which never equalled `result.mask`. It now always stores full-frame native arrays and the full mask. Cache version 2 marks that layout; any older file is a miss when validated against a result or mask, which also closes the Astra-found collision where a legacy zoomed file could load shifted images after a dataset change.

Shipped: PyAutoGalaxy#850 (issue #849). Tests: zoom-cropped mask hits the cache (fails on old main); legacy zoomed-cache collision is a miss (25/25 pixels shifted without the fix); `test_autogalaxy` 2861 passed. Astra code review: 1 major, fixed. Found while shipping the north-up typed writers (complete/2026/12/north-up-typed-writers.md).

- pending-release: PyAutoGalaxy@https://github.com/PyAutoLabs/PyAutoGalaxy/pull/850

## Original prompt

# Adapt-image cache always misses when fits_are_zoomed is true

Type: bug
Target: PyAutoGalaxy
Repos:
- PyAutoGalaxy
Difficulty: small
Autonomy: safe
Priority: normal
Memory: wiki/methods/concepts/aggregator-performance.md
Status: formalised
Epic: active/north_up_imaging_staged.md (stage 1, follow-up to the phase 1 typed writers)
Consequence: judge
Witness: with `fits_are_zoomed: true` and a mask that the zoom does crop (larger than the masked region, e.g. a
Review-minutes: 9
Unattended: ready
Lane: any
Filed: 2026-12-13
Issued: 2026-12-13
Issue: https://github.com/PyAutoLabs/PyAutoGalaxy/issues/849

With `fits_are_zoomed: true` (the PyAutoGalaxy test config sets it; the library default is false), the adapt-image
cache in `autogalaxy/analysis/adapt_images/adapt_images.py` writes a zoomed mask to the cached FITS. On the next
lookup that mask never equals `result.mask`, so every lookup misses and the adapt images are recomputed each time.
The existing cache tests only pass because their 7x7 mask is unchanged by the zoom.

Found by the worker implementing north-up typed writers (PyAutoArray#742; PRs PyAutoNerves#227, PyAutoArray#743,
PyAutoGalaxy#848, PyAutoLens#923). It is pre-existing and was left untouched there. #848 changes the same cache
(per-entry row-order provenance, conflicting entry = miss), so start this after #848 merges, on top of it.

Fix: compare the cached mask in the same frame as the write (unzoom it, or store the unzoomed mask, or key the
cache on something zoom-independent), and keep the row-order provenance check from #848.

Witness: with `fits_are_zoomed: true` and a mask that the zoom does crop (larger than the masked region, e.g. a
circular mask inside a 15x15 grid), a second call hits the cache (no recomputation) and returns images registered
with the first call; a test that fails on main today.

<!-- formalised by the Intake (Conception) Agent on 2026-12-13 from file:/tmp/claude-1000/-home-jammy-Code-PyAutoLabs/69ec89ff-3106-42bd-ad9b-97db2183fdf3/scratchpad/typed_writers/zoom_raw.md -->
