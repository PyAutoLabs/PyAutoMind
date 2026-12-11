# Joint inversion: a combined adapt image for the multi-wavelength mesh

Type: feature
Target: PyAutoArray
Repos:
- PyAutoArray
- PyAutoGalaxy
- PyAutoLens
Themes:
- multi-band
- pixelization
Difficulty: medium
Autonomy: supervised
Priority: low
Status: formalised
Consequence: judge
Witness: on the phase 8 multi-wavelength profiling dataset, a joint fit whose mesh is built from the combined adapt image is compared with the reference-band mesh: the log evidence difference, the per-band reconstruction residuals and the number of source pixels placed on light seen in only one band are recorded, and the human decides from that table whether the combined image becomes the default.
Review-minutes: 20
Unattended: needs-slicing
Lane: any
Epic: joint-inversion
Phase: 8d
Filed: 2026-12-11

A follow-up of the `joint-inversion` epic
(`draft/feature/autoarray/joint_inversion_epic.md`), filed at the human's
request when signing off phase 0 (2026-12-11): "we should develop around a
reference band for now but have an issue somewhere for doing a combined
image". Not started until the multi-wavelength likelihood exists (after
phase 6) and its profiling dataset does (phase 8).

## Why

The joint inversion builds one source-plane mesh from the lens model and the
reference dataset only (rule R5, design note D7 at
https://github.com/PyAutoLabs/PyAutoArray/issues/733#issuecomment-7626706949).
In a multi-wavelength fit the mesh is therefore adapted to the reference
band's source. A source whose morphology changes with wavelength (a red bulge
against blue star-forming clumps) can be under-resolved in the other bands.

## Scope

- Build the image-plane mesh from a combined adapt image: the maximum over
  bands of each band's S/N-capped, max-normalised source model image,
  evaluated on the reference grid. It is a model evaluation, so nothing is
  resampled.
- Offer it as an option on the joint Analysis; the reference band stays the
  default until the witness says otherwise.
- Decide, with the same data, whether the regularization of each band should
  keep using its own band's adapt image (design note D9) when the mesh uses
  the combined one.
- Measure it (the witness) and write the result up as setup guidance.

## Out of scope

Rectangular meshes (their own item); per-band meshes (R5 forbids them);
changing the same-wavelength case, where every exposure sees the same source.
