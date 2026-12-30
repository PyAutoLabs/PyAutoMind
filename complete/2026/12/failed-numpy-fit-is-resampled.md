- completed: 2026-12-30
- library-pr: https://github.com/PyAutoLabs/PyAutoGalaxy/pull/935
- library-pr: https://github.com/PyAutoLabs/PyAutoFit/pull/1917
- library-pr: https://github.com/PyAutoLabs/PyAutoLens/pull/995
- shift-issue: https://github.com/PyAutoLabs/PyAutoMind/issues/675
- pending-release: PyAutoGalaxy@https://github.com/PyAutoLabs/PyAutoGalaxy/pull/935
- pending-release: PyAutoFit@https://github.com/PyAutoLabs/PyAutoFit/pull/1917
- pending-release: PyAutoLens@https://github.com/PyAutoLabs/PyAutoLens/pull/995

Cloud Growth shift of 2026-12-29. Merged on the human's command in chat ("Merge last night prs").

- **What changed:** A fit whose linear algebra fails is resampled. A search in which nothing succeeds raises the first error after 1000 fits in one process.

## Original prompt

# One failed NumPy fit ends a PyAutoGalaxy search

Type: bug
Target: PyAutoGalaxy
Repos:
- PyAutoGalaxy
- PyAutoLens
Themes:
- analysis
Difficulty: small
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Witness: a PyAutoGalaxy Nautilus search on NumPy, whose priors reach a coefficient where the fit raises `LinAlgError`, finishes; PyAutoLens gives the same results as before.
Review-minutes: 5
Unattended: ready
Lane: any

PyAutoLens turns a `LinAlgError` or `InversionException` from a fit into a resample (`autolens/analysis/exceptions.py`). PyAutoGalaxy analyses do not. On NumPy one failed inversion then ends the whole search: a real Nautilus run stopped with `LinAlgError`.

This is the one way found for the smallest regularization coefficients to stop a real fit (see `complete/2026/12/pixelized-fits-smallest-coefficients.md`). Give the PyAutoGalaxy imaging, interferometer and ellipse analyses the same treatment, if possible by moving the PyAutoLens code to PyAutoGalaxy.

Source: cloud Growth shift of 2026-12-27 (PyAutoMind#670).

<!-- formalised by the Intake (Conception) Agent on 2026-12-28 from file:/tmp/claude-0/s/430080212897/scratchpad/file2/linalg_resample.md -->
