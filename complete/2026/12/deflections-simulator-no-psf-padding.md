# SimulatorImaging: optional padded deflections remove PSF edge effects

Shipped 2026-12-20 (cloud Growth mini-shift, digest PyAutoMind#644): https://github.com/PyAutoLabs/PyAutoLens/pull/947, merged by a human-typed /prm.

The fix the prompt prescribed (zero-pad then trim) was a no-op: `padded_before_convolution_from` pads with zeros, the convolver's own boundary. On a 21x21 0.1" grid with a 7x7 PSF, the edge rows still differed from `via_tracer_from` by up to 0.091 against a peak of 27.95. The human chose option (b): `SimulatorImaging.via_deflections_and_galaxies_from` takes an optional `padded_deflections` on the PSF-padded shape `(ny+ky-1, nx+kx-1)`. When it is given, light is evaluated on the padded deflected grid, convolved, then trimmed, exactly as `via_tracer_from` does. Any other shape raises `DatasetException`. The default path is unchanged. Witness: `test_autolens/imaging/test_simulator.py` (new; 3 tests; 2 failed on main with a TypeError). It matches `via_tracer_from` to 1e-6 over the whole image.

Follow-up filed: `draft/bug/autolens/source_image_simulator_zero_pad_noop.md`, since `via_source_image_from` has the same zero-pad no-op.

## Original prompt

# PyAutoLens `via_deflections_galaxies_from` simulates without PSF padding/trim

Type: bug
Target: autolens
Repos:
- PyAutoLens
Themes:
- correctness
Difficulty: small
Autonomy: safe
Priority: low
Status: formalised
Consequence: glance
Lane: any
Witness: A simulation from `SimulatorImaging.via_deflections_galaxies_from` matches `via_tracer_from` for the same lens to within noise at the image edges (padded, convolved, then trimmed), shown by a unit test in `test_autolens/imaging/test_simulator.py`.
Filed: 2026-11-26

Found during PyAutoArray#719 (shift 2026-11-26-pm, review leg 3).
`autolens/imaging/simulator.py:169` (`via_deflections_galaxies_from`) passes
an unpadded image to `via_image_from` and never calls
`trimmed_after_convolution_from`, so the PSF convolution has edge effects at
the image border. `via_tracer_from` and `via_source_image_from` pad by the PSF
shape and trim afterwards. Until PyAutoArray#719 the convolver's
"No blurring_image provided" warning was the only (vague) hint; the simulator
now silences that warning, so this path is quiet.

Fix: pad before convolution and trim after, the way `via_source_image_from` does.
