# The CPU positive-only solver can stop before the best solution on nearly singular systems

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

## What to do

1. The likely cause, not tested: the pivot of a value being added is lost to rounding, so it is added and dropped again until the counter runs out. In the one system looked at closely, the largest eigenvalue was 4e17 and the smallest was negative at working precision.
2. Decide what should happen: skip that value and try the next, scale the system first, or raise so the model is resampled. Each changes likelihoods, so the human chooses.
3. Check speed on ordinary models, and that their log likelihoods do not move.
