- completed: 2026-12-30
- library-pr: https://github.com/PyAutoLabs/PyAutoGalaxy/pull/937
- pending-release: PyAutoGalaxy@https://github.com/PyAutoLabs/PyAutoGalaxy/pull/937

Merged on the human's command in chat ("open both PRs and merge them when green"). No independent review.

- **What changed:** `ag.SimulatorImaging.via_galaxies_from` no longer convolves `lp_operated` profiles with the PSF.
- **Note:** For the release notes: datasets simulated with `lp_operated` profiles are wrong.

## Original prompt

# The PyAutoGalaxy simulator convolves lp_operated profiles with the PSF

Type: bug
Target: PyAutoGalaxy
Repos:
- PyAutoGalaxy
Difficulty: small
Autonomy: supervised
Priority: high
Status: formalised
Consequence: judge
Witness: `via_galaxies_from` of a `lp_operated.Gaussian` gives data equal to its own image, for PSFs with and without oversampling.
Review-minutes: 5
Unattended: ready
Lane: any

`ag.SimulatorImaging.via_galaxies_from` blurs `lp_operated` profiles, which are already blurred, a second time. The peak of a Gaussian as wide as the PSF is 0.49 in place of 0.92. It is right only for a PSF with `convolve_over_sample_size` above 1.

PyAutoLabs/PyAutoLens#987 fixes the same fault in PyAutoLens.

**2026-12-30: done** on the branch `claude/nifty-bohr-nei3df` of PyAutoGalaxy (6d276f0a), not merged yet.

Source: review of PyAutoLabs/PyAutoLens#987, 2026-12-30.

<!-- formalised by the Intake (Conception) Agent on 2026-12-30 from file:/tmp/claude-0/s/601563151859/scratchpad/bugs/sim.md -->
