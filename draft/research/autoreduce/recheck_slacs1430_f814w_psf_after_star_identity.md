# Re-check the slacs1430 F814W "broad, focus-like PSF" reading against the corrected star list

Type: research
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
Witness: the 1430 F814W PSF findings (A6/A7, held-out chi-squared 13.6, "1430 misfit") are re-measured on the star list from PyAutoReduce#109 and each is restated as confirmed, changed or withdrawn in the reduce_hst_f814w Cortex ledger and the epic ledger.
Review-minutes: 15
Unattended: ready
Lane: wsl-data
Epic: data-reduction
Filed: 2026-12-13

Found in data-reduction phase 4a (PyAutoReduce#109, 2026-12-13): with the Gaia prior,
anchored locus and ring-aware crowding, route A on ACS slacs1430 F814W uses 69 stars
instead of 114, and its PSF FWHM drops from 0.1285" to 0.1015". The old star list was
galaxy-dominated (field locus 0.128" against the anchored 0.094"). The reduce_hst_f814w
project's reading of a broad, focus-like PSF on 1430, and the 1430 misfit (held-out
chi-squared 13.6, present in single exposures too), were measured on the old list or with
the STScI library PSF. The human ruled (2026-12-13) to keep the change and re-check this.

## Scope

- Re-run route A and the held-out-star test on 1430 F814W with the PyAutoReduce#109 selection.
- Say which 1430 findings stand: the misfit with the STScI PSF may be real (it is in single
  exposures), while the "broad route A PSF" part may have been galaxy contamination.
- Update the maturity decision page `docs/maturity/hst_acs_F814W_mosaic.md` if a note changes.

Best done after phase 4b ships the held-out-star test into the library.
