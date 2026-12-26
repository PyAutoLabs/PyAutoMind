- completed: 2026-12-26
- library-pr: https://github.com/PyAutoLabs/PyAutoArray/pull/792
- shift-issue: https://github.com/PyAutoLabs/PyAutoMind/issues/667

One of six fixes in PyAutoArray#792, merged on 2026-12-26 on the human's `/prm`. Its pending release is tracked in `adapt-fixed-jitter-wrong-at-tiny-coefficients.md`.

- **What changed:** `Zoom2D.extent_from` no longer mixes pixels and arcsec, `mask_2d_from` takes the zoomed origin, and `Grid2D.from_extent` records the centre of the extent as its origin.
- **Witness met:** `tracer.fits`, `source_plane_images.fits` and the "Source Plane (No Zoom)" panel are centred on an off-centre mask. Centred masks are unchanged.
- **Left, not filed:** a zoom that reaches past the frame marks the extra pixels as unmasked, zooming on a single bright pixel gives a view of zero width, and `Grid2D.from_extent` puts pixel centres on the edges of the extent.

## Original prompt

# Zoom2D gives the wrong coordinates, misplacing lens maps for off-centre masks

Type: bug
Target: PyAutoArray
Repos:
- PyAutoArray
- PyAutoLens
Themes:
- visualization
Difficulty: small
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Witness: for a circular mask centred at (2.0, -1.0), `Zoom2D.extent_from` and `mask_2d_from` are centred there to half a pixel, as `array_2d_from` is; and `tracer.fits` and `source_plane_images.fits` hold maps centred there.
Review-minutes: 10
Unattended: ready
Lane: any
Filed: 2026-12-26

Two faults in `autoarray/mask/derive/zoom_2d.py`, reproduced on `main` (181d29c3ab18) with a 100x100, 0.1 arcsec grid and a 2 arcsec mask:

1. **`extent_from`** passes `self.centre`, which is in pixels, as an origin in arcsec. A mask centred at (0, 0) gives an extent of 47.5 to 51.5.
2. **`mask_2d_from`** keeps the full mask's origin. A mask centred at (2, -1) gives a grid centred at (0, 0). `array_2d_from` gives (2, -1) correctly.

What it affects in PyAutoLens:

- The "Source Plane (No Zoom)" panel for sources without a pixelization (`imaging/plot/fit_imaging_plots.py:128`, `interferometer/plot/fit_interferometer_plots.py:117`) stays centred on (0, 0) for an off-centre mask, so it cuts off the source. It is correct for centred masks.
- `tracer.fits` and `source_plane_images.fits` (`lens/plot/tracer_plots.py:396`, `:454`) use `mask_2d_from`. This is from reading; the files were not written in the test.

`mask_2d_from` also drops the mask's `sky_frame`. PyAutoGalaxy's `lens_calc.py` works out the right centre itself, so check it is not corrected twice.

Source: cloud Remodelling shift, 2026-12-26; filed at the human's request.
