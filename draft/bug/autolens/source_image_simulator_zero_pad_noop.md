# PyAutoLens `via_source_image_from` pads with zeros, so its PSF edges are still wrong

Type: bug
Target: autolens
Repos:
- PyAutoLens
Themes:
- correctness
Difficulty: small
Autonomy: supervised
Priority: low
Status: draft
Consequence: judge
Lane: any
Filed: 2026-12-20

Found while fixing `via_deflections_and_galaxies_from` (PyAutoLens#947, record `complete/2026/12/deflections-simulator-no-psf-padding.md`).
`SimulatorImaging.via_source_image_from` calls `padded_before_convolution_from`, then convolves, then trims. The padding is zeros, which is the convolver's own boundary, so the pad/trim changes nothing. The image edges miss the flux that the PSF would blur in from outside the field. `via_tracer_from` avoids this by evaluating light on a PSF-padded grid.

Decide the fix the way #947 did. One option: ray-trace a PSF-padded grid through the tracer and interpolate `source_image` there, provided the source-plane image covers the padded region. Witness: noise-free `via_source_image_from` matches `via_tracer_from` at the edge rows for a source whose light profile is also given as `source_image`.
