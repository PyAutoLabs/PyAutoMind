- issue: https://github.com/PyAutoLabs/autolens_profiling/issues/578
- completed: 2026-12-23
- workspace-pr: https://github.com/PyAutoLabs/autolens_profiling/pull/580
- summary: `config/general.yaml` reads FITS rows as stored, so the committed `hst` and `source_complex` imaging datasets load with the current library. A test loads both.
- checked: the numba Delaunay and rectangular cells reproduce their saved October rows on the October libraries, and neither changes across the orientation switch (PyAutoArray#746).
- follow-up: draft/maintenance/autolens_profiling/saved_pixelized_evidences_out_of_date.md

## Original prompt

# autolens_profiling: every hst imaging cell fails to load its committed dataset

Type: bug
Target: autolens_profiling
Repos:
- autolens_profiling
Themes:
- profiling
- datasets
Difficulty: small
Autonomy: safe
Priority: high
Status: formalised
Filed: 2026-12-22
Issued: 2026-12-23

Issue: https://github.com/PyAutoLabs/autolens_profiling/issues/578

`dataset/imaging/hst/{data,noise_map,psf}.fits` is committed and predates PyAutoArray's `PYROWS = 'NATIVE'` card. Since the north-up default (released 2026.12.14.1) a load without a WCS or that card raises `OrientationException`, so the hst imaging cells cannot run on a current library.

Reproduced 2026-12-22 on library main: `scripts/imaging/delaunay/likelihood_runtime_numba.py --instrument hst --standard-size` exits 1 in `Array2D.from_fits`. `dataset/imaging/source_complex` has no card either (not run). The committed interferometer files have none, and were not checked: they are not images.

Options: set `fits: default_orientation: native` in the repo's `config/general.yaml` (one line, covers every script which reads it), or stamp the card on the committed files. PyAutoArray simulated these files with row 0 at +y, so `native` is correct for them. Check that the values of a committed hst row are reproduced.

Found while building the joint-inversion 8b cell (PyAutoLabs/autolens_profiling#572), which passes `orientation="native"` itself.
