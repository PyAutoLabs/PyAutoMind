# SimulatorImaging.via_source_image_from evaluates on the PSF-padded grid

Shipped 2026-12-20: https://github.com/PyAutoLabs/PyAutoLens/pull/948, merged by a human-typed /prm. Follow-up of PyAutoLens#947 (record `complete/2026/12/deflections-simulator-no-psf-padding.md`).

The method zero-padded the lensed image before convolving, which matches the convolver's own boundary, so the pad/trim was a no-op and the edge pixels missed the flux the PSF blurs in. It now evaluates on `grid.padded_grid_from(psf kernel shape)`, convolves and trims, as `via_tracer_from` does. The signature is unchanged and interior pixels are unchanged.

Decision taken: pad inside the method rather than adding an argument as #947 did, since this method has the tracer.

Witness: new `test__via_source_image_from__matches_via_tracer_from_at_edges`, a smooth n=1 source also given as a 201x201 source image. The edge difference against `via_tracer_from` was 0.189 on main (peak 3.109) and is 0.00034 now, below the interior interpolation error.

Not checked: workspace scripts calling it. Their simulated edges gain a little flux, and saved datasets are not regenerated.

## Original prompt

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
