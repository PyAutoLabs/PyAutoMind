# Is the block start for the CPU positive-only solve good enough to merge?

Type: research
Target: autoarray
Repos:
- PyAutoArray
- autolens_profiling
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: draft
Filed: 2026-12-25
Consequence: judge

## Why

PyAutoArray#788 (draft) starts `fnnls_cholesky` from a better passive set. It made the Delaunay `euclid` likelihood 47% faster on CPU with the same answer (autolens_profiling#586). The human's word on 2026-12-25: "its good research but not ready for merge it needs more expansive research". Do not merge it on the evidence so far.

What the first tests did not cover: one thread, one cloud machine, three imaging and group cells, systems of about 1,300 values, 10 to 20 draws each. The slowest single draw took 53% longer.

## Cloud half done, 2026-12-25: not ready

Items 1, 2, 4 and 6 are done, except that cluster cells have no such solve to test (autolens_profiling `wiki/research/adaptation_nnls_block_start_wider.md`).

- #788 as it stands makes five likelihoods 3 to 7% slower when the memo's seed is good. **Do not merge it.**
- Version 3, a patch beside those results, passes 31 of 32 checks. Datacube Delaunay is 3.9% slower. That loss is outside the solver and went away with glibc's memory trimming off.
- The solver itself can stop early, with or without this change: `complete/2026/12/fnnls-stops-before-the-solution.md`.

**Left:** the datacube memory effect, then items 3, 5 and 7 on the laptop or RAL, with version 3.

## Early stop explained, and no-memory test, 2026-12-25

autolens_profiling `wiki/research/adaptation_nnls_tolerance.md` (autolens_profiling#589).

- The early stop is fixed on `main` (PyAutoArray#789). #788 now holds version 3 on top of that fix: use its branch for the remaining tests.
- The block start needs no earlier fit. Without the memo, independent models are never more than 1.1% slower and up to 45% faster, but 9 of 16 likelihoods are 7 to 34% slower between close models. Keep the memo unless a replayed search (item 5) says otherwise.
- The datacube walk was 1.7% slower on new models, within the limit. The earlier 3.9% result stands for its own runs.

## What to find out

The list below was proposed by the session that did the first tests; the human has not reviewed it.

1. **Other likelihoods.** Interferometer, datacube, several-dataset, cluster, DelaunayNN, rectangular adaptive meshes, and light profiles with no pixelization.
2. **Size.** Source sizes from about 500 to 4,000 values. Do the stopping limits (20 for the sign start, 40 for a memo seed) still hold, or should they scale with size?
3. **Threads and hardware.** 1, 4 and 8 threads, on the laptop and on RAL. Earlier work found the solve slower with more threads.
4. **The slow draws.** What do they have in common, and can they be avoided cheaply?
5. **The stream a search really sends.** Replay the likelihood calls of a saved Nautilus run, memo on and off, and compare total time.
6. **The answer.** Many more draws, including poor fits and nearly singular systems: does every log likelihood agree, and does the fallback ever run?
7. **A whole fit.** One full search with old and new code: total time, and the same result within its errors.

## Decision rule

Set the exact cells, draws and limits in a card before the first run. Suggested: merge only if no likelihood is more than 3% slower at the median, total time over a replayed search is lower, and no log likelihood moves by more than 1 part in 10^9.

Items 1, 2, 4 and 6 can run in a cloud session. Items 3, 5 and 7 need the laptop or RAL.
