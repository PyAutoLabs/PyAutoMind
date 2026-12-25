- completed: 2026-12-25
- issue: https://github.com/PyAutoLabs/PyAutoArray/issues/775
- library-pr: https://github.com/PyAutoLabs/PyAutoArray/pull/776 (merged 254d35e532)
- pending-release: PyAutoArray@https://github.com/PyAutoLabs/PyAutoArray/pull/776
- approved: merged on the human's message in chat, "make sure on all PyAuto repos all prs are merged up to tondate", then "push the fixes and merge them once CI is green"
- merge: GitHub reported a conflict after #772 merged; `main` was merged into the branch with no manual conflicts, and CI passed on the result.
- summary: inversions regularized by a Matern kernel compute the source and the evidence from the covariance matrix itself, on NumPy and JAX, so the evidence no longer depends on the jitter that the inverse needed.
- known limits: joint inversions, the matrix-free interferometer, Matern mixed with another scheme, `reconstruction_covariance_matrix` and the Gaussian and Exponential kernels still use the jittered H. An evidence takes about 1.7 to 2.1 times the CPU time on NumPy; JAX and GPU speed were not compared.

## Original prompt

# Compute the Matern evidence without the diagonal jitter

Type: feature
Target: PyAutoArray
Repos:
- PyAutoArray
Themes:
- pixelization
Epic: regularization-evidence-precision
Difficulty: large
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Witness: on the four lenses of the prototype the library evidence is unchanged to 0.1 where jitter is harmless (nu 0.5 at every scale; nu 1.5 and 2.5 up to scale 3), no longer depends on any jitter setting, and is hundreds below nu 0.5 at nu 2.5, scale 100; NumPy and JAX agree.
Review-minutes: 15
Unattended: needs-decision
Lane: any
Filed: 2026-12-22
Issued: 2026-12-22
Issue: https://github.com/PyAutoLabs/PyAutoArray/issues/775
Source: PyAutoLabs/PyAutoArray#772 (relative jitter); prototype and results in Science/scratch/power_regularization_default/ (nj_positive.py, README.md)

## Original request (verbatim)

> The jitter is something we put in to add randomness to help solve the linear system, is there any way we can remove the randomness from the likelhood? I really dont feel like your suggestions for capping Matern values is robust to all possible situations

## What

At a large `scale` with a smooth kernel the 1e-8 jitter acts as independent noise in each source pixel, and models win on it: on a Euclid lens nu 2.5, scale 100 is 11 above nu 0.5 with jitter and 661 below without.

Write the kernel matrix as `C = B B^T` (eigenvectors above rounding), `s = B u`. Then `s^T H s = u^T u`, `log det(F+H) - log det H = log det(I + B^T F B)`, and `H` is never formed. The positive-only solution is an ordinary NNLS on the dual. Zeroed edge pixels are a projection of `u`.

## Open points

- A fixed number of modes for JAX (`jit` needs a static shape), and gradients through the eigenvectors.
- Speed: the prototype takes a few seconds per fit, against about 0.35 s now. The eigenvectors depend only on `scale`, `nu` and the mesh.
- The cut for rounding-level modes still moves the value by tens to hundreds at scale 1e4, where the evidence is already thousands lower.
- Which kernels: Matern, adaptive Matern, their Power version, Gaussian and Exponential.
