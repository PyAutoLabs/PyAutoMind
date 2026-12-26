- completed: 2026-12-26
- library-pr: https://github.com/PyAutoLabs/PyAutoArray/pull/792
- shift-issue: https://github.com/PyAutoLabs/PyAutoMind/issues/667

One of six fixes in PyAutoArray#792, merged on 2026-12-26 on the human's `/prm`. Its pending release is tracked in `adapt-fixed-jitter-wrong-at-tiny-coefficients.md`.

- **What changed:** the zoomed view is reflected with the image, and contours follow `origin_imshow`.
- **Witness met:** with `imshow_origin: lower` the bright pixel is drawn inside the view. `upper`, the default, is unchanged.

## Original prompt

# Zoomed source plots look at the wrong place with imshow_origin: lower

Type: bug
Target: PyAutoArray
Repos:
- PyAutoArray
Themes:
- visualization
Difficulty: small
Autonomy: supervised
Priority: low
Status: formalised
Consequence: judge
Witness: with `imshow_origin: lower` and one bright pixel away from y=0 on a uniform rectangular mesh, the pixel is drawn inside the zoomed view; `upper` is unchanged.
Review-minutes: 5
Unattended: ready
Lane: any
Filed: 2026-12-26

With `imshow_origin: lower`, `plot_mapper` in `autoarray/plot/inversion.py` reflects the raster and its overlays, but not the extent from the zoom to the brightest pixels (`:224`, `:343`). fc8db5d4 fixed this only for the zoom to regions (`:312`).

Reproduced on `main` (181d29c3ab18) on a 20x20 uniform rectangular mesh: the bright pixel was drawn at y = -1.01 while the view covered 0.96 to 1.06. With the default, `upper`, it was visible.

By reading only, `_apply_contours` (`autoarray/plot/utils.py:957`) takes the origin from the config and ignores `plot_array(origin_imshow=...)`, so contours could be flipped for a caller that passes it. No caller in PyAutoArray does.

Source: cloud Remodelling shift, 2026-12-26; filed at the human's request.
