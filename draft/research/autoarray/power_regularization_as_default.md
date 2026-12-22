# Should the *Power regularization classes be the default from now on?

Type: research
Target: PyAutoArray
Repos:
- PyAutoArray
- PyAutoGalaxy
- PyAutoLens
- autolens_workspace
Themes:
- pixelization
Epic: regularization-evidence-precision
Phase: 3
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Witness: a table over at least 10 real or realistic lenses (imaging and interferometer) of the best log evidence and source residuals for the legacy class, the *Power class at power 1, and the *Power class with power free, with a recommendation; the human decides.
Review-minutes: 12
Unattended: ready
Lane: any
Filed: 2026-12-22
Source: PyAutoLabs/PyAutoArray#766 (evidence and scripts: Science/scratch/adapt_evidence_failures/)

## Original request (verbatim, all phases)

> I think we do option b, we make sure that fixes AdaptSplitZerothPower, we ensure this is ok in JAX, then sort Matern and then ask if the *Power classes should be the default hereaffter (e.g. flexiblity improves models)

## What

Phase 1 removes the numerical reason to switch, so this asks only whether the `*Power` classes give better models. The two are not the same model rescaled: they interpolate between inner and outer coefficients differently. Test power 1 and a free `power`, which adds a parameter and is the real extra flexibility.

## Then

Put the decision to the human with the cost: stored coefficients change meaning (`draft/feature/autoarray/adapt_linear_default_flip.md`). A smaller choice is to switch only the SLaM pipelines and examples.
