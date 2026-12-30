- completed: 2026-12-30
- library-pr: https://github.com/PyAutoLabs/PyAutoLens/pull/1000
- pending-release: PyAutoLens@https://github.com/PyAutoLabs/PyAutoLens/pull/1000

Merged on the human's command in chat ("open both PRs and merge them when green"). No independent review.

- **What changed:** `via_source_image_from` includes the `lp_operated` light of the lens, for imaging and interferometer data.

## Original prompt

# via_source_image_from leaves out the lp_operated light of the lens

Type: bug
Target: PyAutoLens
Repos:
- PyAutoLens
Difficulty: small
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Witness: `via_source_image_from` includes the `lp_operated` light of the lens, without convolving it, for imaging and interferometer data.
Review-minutes: 5
Unattended: ready
Lane: any

`Tracer.image_2d_via_input_plane_image_from` adds the light of the other planes with `operated_only=False`. The `via_source_image_from` methods of `SimulatorImaging` and `SimulatorInterferometer` therefore leave out `lp_operated` light of the lens, although the docstring says that light of the other galaxies is included.

**2026-12-30: done** on the branch `claude/nifty-bohr-nei3df` of PyAutoLens, not merged yet.

Source: review of PyAutoLabs/PyAutoLens#987, 2026-12-30.

<!-- formalised by the Intake (Conception) Agent on 2026-12-30 from file:/tmp/claude-0/s/601563151859/scratchpad/bugs/src.md -->
