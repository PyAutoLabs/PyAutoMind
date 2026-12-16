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
