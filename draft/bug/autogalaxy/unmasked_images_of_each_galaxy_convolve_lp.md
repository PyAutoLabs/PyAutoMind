# Unmasked images of each galaxy convolve lp_operated profiles with the PSF

Type: bug
Target: PyAutoGalaxy
Repos:
- PyAutoGalaxy
Difficulty: small
Autonomy: supervised
Priority: low
Status: formalised
Consequence: judge
Witness: `unmasked_blurred_image_2d_list_from` sums to `unmasked_blurred_image_2d_from` for a galaxy with a `lp_operated` profile.
Review-minutes: 5
Unattended: ready
Lane: any

`unmasked_blurred_image_2d_list_from` (`operate/image.py`) convolves the whole image of each galaxy, `lp_operated` light included. A `lp_operated.Gaussian` which peaks at 0.10 peaks at 0.042 there. `unmasked_blurred_image_2d_from` is right.

`unmasked_blurred_image_of_galaxies_list` of `FitImaging` in PyAutoGalaxy and PyAutoLens uses it, so the images of single galaxies are wrong. Likelihoods are not affected.

Source: review of PyAutoLabs/PyAutoLens#987, 2026-12-30.

<!-- formalised by the Intake (Conception) Agent on 2026-12-30 from file:/tmp/claude-0/s/601563151859/scratchpad/bugs/unm.md -->
