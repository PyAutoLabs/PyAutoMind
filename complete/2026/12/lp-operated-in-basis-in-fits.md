- completed: 2026-12-30
- library-pr: https://github.com/PyAutoLabs/PyAutoGalaxy/pull/937
- pending-release: PyAutoGalaxy@https://github.com/PyAutoLabs/PyAutoGalaxy/pull/937

Merged on the human's command in chat ("open both PRs and merge them when green"). No independent review.

- **What changed:** Blurred images, and so fits, include `lp_operated` profiles which are inside a `Basis`.
- **Note:** For the release notes: the likelihood of these fits changes and old results are wrong. Their identifier does not change, so finished fits are loaded with the old result.

## Original prompt

# Light of lp_operated profiles inside a Basis is left out of fits

Type: bug
Target: PyAutoGalaxy
Repos:
- PyAutoGalaxy
Difficulty: small
Autonomy: supervised
Priority: high
Status: formalised
Consequence: judge
Witness: `blurred_image_2d_from` of a galaxy whose only `lp_operated` profile is inside a `Basis` contains that light.
Review-minutes: 5
Unattended: ready
Lane: any

**The result is silently wrong.** `blurred_image_2d_from` and `convolved_padded_image_2d_from` (`operate/image.py`) add operated light only if `self.has(cls=LightProfileOperated)`. That does not look inside a `Basis`, nor does it see that the object is itself an operated profile.

So `FitImaging` in PyAutoGalaxy and PyAutoLens leaves the light out completely, and so do simulations with an oversampled PSF. Linear operated profiles are not affected, as the inversion makes their images.

**2026-12-30: done** on the branch `claude/nifty-bohr-nei3df` of PyAutoGalaxy (6d276f0a), not merged yet.

Source: review of PyAutoLabs/PyAutoLens#987, 2026-12-30.

<!-- formalised by the Intake (Conception) Agent on 2026-12-30 from file:/tmp/claude-0/s/601563151859/scratchpad/bugs/basis.md -->
