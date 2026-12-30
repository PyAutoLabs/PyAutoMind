- completed: 2026-12-30
- library-pr: https://github.com/PyAutoLabs/PyAutoGalaxy/pull/935
- library-pr: https://github.com/PyAutoLabs/PyAutoLens/pull/995
- shift-issue: https://github.com/PyAutoLabs/PyAutoMind/issues/675
- pending-release: PyAutoGalaxy@https://github.com/PyAutoLabs/PyAutoGalaxy/pull/935
- pending-release: PyAutoLens@https://github.com/PyAutoLabs/PyAutoLens/pull/995

Cloud Growth shift of 2026-12-29. Merged on the human's command in chat ("Merge last night prs").

- **What changed:** Latent variables are computed for every sample of a model with an assertion.

## Original prompt

# Latent variables on NumPy fail for models with assertions

Type: bug
Target: PyAutoGalaxy
Repos:
- PyAutoGalaxy
- PyAutoLens
Themes:
- latent
Difficulty: small
Autonomy: supervised
Priority: low
Status: formalised
Consequence: judge
Witness: the latent variables of a model with an ordering assertion are computed for every sample, on NumPy and JAX, in both libraries.
Review-minutes: 4
Unattended: ready
Lane: any

The latent variable code makes instances without `ignore_assertions=True`, so a sample that breaks an assertion can raise: `autogalaxy/imaging/model/latent.py` line 194, and the NumPy branch of `latent_instance_from` in `autolens/analysis/latent.py`, line 510. The JAX branch of PyAutoLens passes it already.

This was found by reading the code. Reproduce it first, and close this if it cannot happen. PyAutoFit#1903 fixed the same omission in `BlackJAXNUTS`.

Source: cloud Growth shift of 2026-12-27 (PyAutoMind#670).

<!-- formalised by the Intake (Conception) Agent on 2026-12-28 from file:/tmp/claude-0/s/430080212897/scratchpad/file2/latent_assert.md -->
