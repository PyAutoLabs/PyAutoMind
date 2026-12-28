- completed: 2026-12-28
- library-pr: https://github.com/PyAutoLabs/PyAutoArray/pull/800
- shift-issue: https://github.com/PyAutoLabs/PyAutoMind/issues/670
- pending-release: PyAutoArray@https://github.com/PyAutoLabs/PyAutoArray/pull/800

Cloud Growth shift of 2026-12-27. Merged on the human's command in chat ("Prm all").

- **What changed:** the `Overlay` image mesh covers a mask whose origin is not (0, 0). It lost points, or all of them. `Hilbert` had a similar fault, fixed too. Mesh points beyond the edge of the mask array no longer count as pixels on the opposite side.
- **Effect:** `Overlay` and default `Hilbert` fits with such a mask get another mesh, so their evidences change. Other fits do not change.
- **Follow-up:** `Hilbert(frame_independent=False)` uses the pixel scale of the mask, not of the adapt image.

## Original prompt

# Overlay image mesh loses points if the origin is not (0, 0)

Type: bug
Target: PyAutoArray
Repos:
- PyAutoArray
Themes:
- pixelization
Difficulty: small
Autonomy: supervised
Priority: normal
Status: formalised
Filed: 2026-12-27
Consequence: judge
Witness: a circular mask with its origin at (0, 0), (0.3, 0) and (1, -2) gives the same number of `Overlay` points, centred on the mask; results at (0, 0) are unchanged.
Review-minutes: 5
Unattended: ready
Lane: any

`Overlay.image_plane_mesh_grid_from` (`autoarray/inversion/mesh/image_mesh/overlay.py`) turns its grid of points into pixels with `grid_pixel_centres_2d_slim_from`, but does not pass the origin of the mask. The points are then tested against the wrong pixels of the mask.

Measured on `main` on 2026-12-27: a 40 x 40 mask with 0.1 arcsec pixels, a radius of 1.5 arcsec and a 10 x 10 overlay.

| Origin | Points | Mean position |
|---|---|---|
| (0, 0) | 80 | (0, 0) |
| (0.3, 0) | 76 | (0.07, 0) |
| (1, -2) | 31 | (0.30, -1.97) |

No error is raised. With `origin=mask.origin` passed to that call, all three give 80 points centred on the mask.

Also check whether any other image mesh or caller of `grid_pixel_centres_2d_slim_from` leaves out the origin, and what happens to points beyond the edge of the mask array: the loops are compiled with numba, which does not check bounds.

Source: follow-up of the cloud Growth shift of 2026-12-27 (PyAutoMind#669).

<!-- formalised by the Intake (Conception) Agent on 2026-12-27 from file:/tmp/claude-0/s/169261710173/scratchpad/file/overlay_image_mesh_ignores_the_mask_origin.md -->
