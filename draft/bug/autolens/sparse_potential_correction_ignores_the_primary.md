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
