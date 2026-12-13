# Rerun the 6a stdpsf witness with Gaia online and a real STScI download

Type: research
Target: PyAutoReduce
Repos:
- PyAutoReduce
Themes:
- reduce
- psf
Difficulty: small
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Witness: the 6a witness table (F160W and F814W, three SLACS lenses each) rerun with Gaia DR3 reachable and the STDPSF/STDPBF files fetched by autoreduce from STScI into an empty library dir; numbers compared with the 2026-12-13 run.
Lane: wsl-data
Epic: data-reduction
Filed: 2026-12-13

Follow-up from data-reduction phase 6a (PyAutoReduce#117). The 6a witness ran with Gaia down
(HTTP 503), so both routes used the anchored-locus star list and the ACS focus fit used those
build stars; and the library files came from the projects' copies, so the real download path was
only HEAD-checked. The human ruled stdpsf the HST default on that evidence and asked for this rerun.

## Scope
- Same driver as the 6a witness (session scratchpad `p6a/run.py`, re-create from the 6a PR if gone).
- Empty `AUTOREDUCE_STDPSF_DIR`: confirm the download, checksums and the record.
- Compare against the 6a table, especially the 0946 F814W focus levels (6a sat ~0.8 level above the
  project's on three exposures) and the held-out bright-half chi2.
- Report whether the default ruling still holds; a WFC3/UVIS witness if a UVIS dataset is cached.
