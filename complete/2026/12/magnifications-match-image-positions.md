- completed: 2026-12-28
- library-pr: https://github.com/PyAutoLabs/PyAutoLens/pull/991
- shift-issue: https://github.com/PyAutoLabs/PyAutoMind/issues/670
- pending-release: PyAutoLens@https://github.com/PyAutoLabs/PyAutoLens/pull/991

Cloud Growth shift of 2026-12-27. Merged on the human's command in chat ("Prm all").

- **What changed:** the magnifications are those of the same images, in the same order, as the multiple image positions.
- **Premise:** the exact case of the prompt did not occur on the default grid. The wrong order and length did.

## Original prompt

# magnifications_from can list an image outside the mask

Type: bug
Target: PyAutoLens
Repos:
- PyAutoLens
Themes:
- mappings
Difficulty: small
Autonomy: supervised
Priority: normal
Status: formalised
Filed: 2026-12-27
Consequence: judge
Witness: for a source with one image just outside the mask, `magnifications_from` and `multiple_image_positions_from` return the same number of images in the same order.
Review-minutes: 5
Unattended: ready
Lane: any

**Found by reading, not reproduced.** Start with a failing test.

The docstring of `magnifications_from` (`autolens/lens/mappings.py`) promises one magnification per multiple image, in the order of `multiple_image_positions_from`. For a parametric source the magnifications come from a `ShapeSolver` on the unmasked grid (`derive_grid.all_false`). The positions come from image regions inside the mask. An image outside the mask would then have a magnification but no position, and the two lists would no longer match up.

`multiple_image_positions_from` also skips regions without pixels, which `magnifications_from` does not. Check the order of the two lists as well as their length.

Source: follow-up of the cloud Growth shift of 2026-12-27 (PyAutoMind#669).

<!-- formalised by the Intake (Conception) Agent on 2026-12-27 from file:/tmp/claude-0/s/169261710173/scratchpad/file/magnifications_from_can_list_an_image_outside_the_mask.md -->
