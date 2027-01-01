# setup="auto" overrides the linear algebra threads a user has set

Type: bug
Target: autoarray
Repos:
- PyAutoArray
Difficulty: small
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Witness: with `OPENBLAS_NUM_THREADS=1` and no `NUMBA_NUM_THREADS`, `Setup.apply_threads()` leaves OpenBLAS at 1 thread and the process starts none.
Review-minutes: 5
Unattended: ready
Lane: any
Filed: 2027-01-01

`Setup.apply_threads` (`autoarray/setup/setup.py`) sets numba and every BLAS / OpenMP pool to `NUMBA_NUM_THREADS`, or to all detected cores without it. It does not read `OPENBLAS_NUM_THREADS`, `MKL_NUM_THREADS` or `OMP_NUM_THREADS`, so a user who sets these to 1 still gets a full set. Measured on 4 cores (2027-01-01), all but `NUMBA_NUM_THREADS` set to 1: the pools went from 1 to 4 threads, and the process from 1 to 7.

- In a worker of a search, PyAutoFit#1921 holds the threads down afterwards. With the released libraries nothing does: each of 4 workers had 4 threads (independent review, pixelized `setup="auto"` fit).
- PyAutoFit respects the values of the user (`autofit/non_linear/parallel/threads.py`). The two should agree.
- The batch templates of both workspaces set `NUMBA_NUM_THREADS=1` as well, and say why. Correct that text when this is fixed and released.

Source: independent review of the batch templates, cloud session 2027-01-01.
