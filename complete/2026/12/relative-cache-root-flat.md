# relative-cache-root-flat

- shipped: 2026-12-16
- issue: https://github.com/PyAutoLabs/PyAutoReduce/issues/132
- PR: PyAutoReduce#133
- epic: data-reduction (phase 6b follow-up)

A relative `cache_root` put a relative path into `jref`/`iref`. AstroDrizzle runs inside a scratch directory, so
drizzlepac could not open the flat, used a constant 1 and only logged a warning. `configure_environment` now writes
absolute paths (HST and JWST), and the science, PSF-star and library-PSF drizzles stop with `MissingFlatFieldError`
if a flat cannot be opened.

Witness (slacs0946+1006 F160W, 0.065", offline): relative and absolute roots give identical data, noise_map, weight,
psf and psf_full. Old code with a relative root: weight median -2.0%, noise median +0.7%, largest image change 1.8% of
peak. Old path handling with the new guard raises, which confirms the cause; so does removing the flat. ACS, WFC3/UVIS
and JWST are covered by unit tests only. 667 tests pass; the 7 new ones fail on the old source.

The committed PyAutoReduce and autoreduce_workspace scripts use absolute cache roots. drizzlepac's warning goes to the
runfile in `work/`, which is removed by default, so saved logs cannot show whether an old run was affected: check its
`cache_root` instead. Heart was STALE at ship (reduce repos not polled); shipped with the human's OK.

## Original prompt

# A relative cache_root silently drizzles without the flat field

Type: bug
Target: PyAutoReduce
Repos:
- PyAutoReduce
Themes:
- reduce
Difficulty: small
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Witness: reduce_target with a relative cache_root logs no "Cannot find flat field file" and produces the same mosaic, weight map and noise map as the same run with an absolute cache_root; a test fails if the CRDS reference paths in the environment are relative.
Epic: data-reduction
Filed: 2026-12-14
Issued: 2026-12-16
Issue: https://github.com/PyAutoLabs/PyAutoReduce/issues/132

Found during PyAutoReduce#129 (worker witness). `crds.configure_environment` puts a relative
`iref`/`jref` path into the environment, and `combine` runs inside `chdir_scratch`, so drizzlepac
logs "Cannot find flat field file ... Treating flatfield as a constant value of '1'" in both the
science and library-PSF drizzles. The science IVM weight map and the noise built from it then
ignore the flat, with no error. Likely fix: make `references_root` absolute in
`configure_environment` (and any other path set before `chdir_scratch`), and fail loudly when
drizzlepac reports a missing reference file. Check whether any shipped reduction used a relative
cache root (the #128 and #129 witnesses used absolute paths; #128's `red_after` matched the flat-on runs).
