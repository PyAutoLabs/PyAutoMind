# The sparse potential correction uses the primary beam

Shipped 2026-12-31, merged on the human's `/prm`. From the cloud shift 2026-12-30-pm; reviewed independently until no blockers remained. PyAutoLabs/PyAutoLens#1001. No issue.

- **Which route was right.** The dense one: with the dpsi response set to 0 it equals `FitInterferometer` (-947.4552678). The sparse route gave -1107.678 and now gives the same.
- **Fix.** Both sparse fits multiply the response of the source and of dpsi by the beam. A reviewer confirmed the curvature matrix and data vector against an independent Fourier sum.
- **Old results.** Sparse potential corrections of data with a primary beam were wrong. The search identifier is unchanged, so delete the old output folder before running again.
- **Smaller items.** The interferometer analyses take an optional `dpsi_mask` (the imaging analyses have none, contrary to the prompt). The imaging fits refuse lens galaxies which need more than one lens plane. The docs page lists two classes it left out.

**Known gaps:** a mass profile of zero strength at another redshift is refused; the one-shot fit lets a pixelized galaxy behind the mass through.

**Found and filed:** the fits fix the source at redshift 1, `draft/bug/autolens/potential_correction_fits_place_the_source_at.md` (ruled "Always behind").

**Not checked:** a real ALMA dataset.

- pending-release: PyAutoLens@https://github.com/PyAutoLabs/PyAutoLens/pull/1001

## Original prompt

# Sparse potential correction ignores the primary beam

Type: bug
Target: PyAutoLens
Repos:
- PyAutoLens
Themes:
- potential-correction
- interferometer
Difficulty: small
Autonomy: supervised
Priority: high
Status: formalised
Consequence: judge
Witness: for an `Interferometer` with a `primary_beam`, the dense and the sparse potential correction fits have the same evidence to 1e-6, or the sparse one is refused with a clear error.
Review-minutes: 5
Unattended: ready
Lane: any

For a dataset with a `primary_beam`, the sparse (w-tilde) route of the potential correction fits leaves the beam out, without a message. A reviewer measured an evidence of -452157 on one route and -72757 on the other, for the same model without lens light. The fault is on `main` and older than the shift that found it.

Check first which of the two is right, against `FitInterferometer` with `dpsi` fixed to 0. Then use the beam, or refuse the dataset.

In the same files, smaller:

- The interferometer analyses have no `dpsi_mask`, which the imaging ones have.
- The imaging fits treat lens galaxies at different redshifts as one plane, without a message. The interferometer fits raise a `ValueError`.
- `docs/api/potential_correction.rst` leaves out two classes.

Source: review of PyAutoLabs/PyAutoLens#996, cloud Growth shift of 2026-12-29.

<!-- formalised by the Intake (Conception) Agent on 2026-12-29 from file:/home/user/shift/mind/b.md -->
