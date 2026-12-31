# Unmasked images of each galaxy no longer convolve operated light

Shipped 2026-12-31, merged on the human's `/prm`. From the cloud shift 2026-12-30-pm; reviewed independently until no blockers remained. PyAutoLabs/PyAutoGalaxy#938. No issue.

`unmasked_blurred_image_2d_list_from` now convolves only light which is not operated, so its images sum to `unmasked_blurred_image_2d_from`. An `lp_operated.Gaussian` which peaks at 0.10 peaked at 0.041 there. PyAutoLens calls the same function, so its images of single planes are fixed too. Likelihoods never depended on it.

The pending release of PyAutoGalaxy#938 is on the record `light-profile-gradient-on-a-pixel-centre`.

## Original prompt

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
