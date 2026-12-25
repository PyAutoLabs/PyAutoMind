# The CPU positive-only solver can stop before the best solution when regularization is strong

Type: bug
Target: autoarray
Repos:
- PyAutoArray
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: draft
Filed: 2026-12-25
Consequence: judge

## What happens

`fnnls_cholesky` (`autoarray/util/fnnls.py`) stops when its passive set has not changed for three steps (`no_update >= max_repetitions`), even if a value it holds at zero would still improve the fit. It returns that solution without a warning. The result then depends on the starting set.

## Evidence

Measured 2026-12-25 with PyAutoArray `main`, against `scipy.optimize.nnls` on the same systems (autolens_profiling `wiki/research/adaptation_nnls_block_start_wider.md`, part C; script `nnls_gives_up.py`):

- 55 of 240 models from the central 90% of the priors ended over 1 log likelihood unit short, the worst by 10,138. All were in imaging or galaxy cells with a Delaunay or rectangular source.
- 0 of 80 models from the central 20% did.
- In the four cells checked, every affected model was a very poor fit, 13th or worse of 30. A finished fit is unlikely to have changed, but that was not tested.

## Cause found, 2026-12-25

Not a singular matrix, as this prompt first said. The solver treats any value at or below `2.2e-16 x n` as zero. Strong adaptive regularization gives some pixels a diagonal of 1e16 to 1e22, so their correct values are smaller than that. Each is added, dropped at once, and after three such steps the solver stops.

Making the threshold follow each value's scale fixes it: 0 of 239 new models fell short, against 57 with `main`. Ordinary models agree to 6e-14 and no likelihood is more than 1.0% slower. See autolens_profiling `wiki/research/adaptation_nnls_tolerance.md` (autolens_profiling#589).

## What to do

1. **The human chooses:** the threshold fix alone (recommended first), or together with the block start of PyAutoArray#788. It changes the likelihood of models where `main` stops early.
2. Apply `results/misc/likelihood_breakdown/nnls_tolerance/tolerance_fix.patch` in autolens_profiling. It includes tests that fail on `main`, and passes the whole PyAutoArray suite.
