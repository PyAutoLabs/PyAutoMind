# BLAS thread guard phase 2: batch templates that ask for one thread per process

Type: docs
Target: autolens_workspace
Repos:
- autolens_workspace
- autogalaxy_workspace
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Witness: the submit templates and their README set the thread variables that suit a multi-process search, and agree with what `autofit` does by itself after PyAutoFit#1921.
Review-minutes: 5
Unattended: ready
Lane: any
Filed: 2026-12-31

Phase 1 is PyAutoNerves#234 and PyAutoFit#1921: worker processes of a search are held to one BLAS thread each. Both were merged on 2026-12-31 (`complete/2026/12/blas-threads-per-worker.md`, which holds the plan the human approved). Do this after they are released.

- `scripts/guides/hpc/batch_cpu/submit` and `guides/hpc/README.md`, in both workspaces, export `$SLURM_CPUS_PER_TASK` as the number of threads. With a multi-process search that is one full set of threads for each process.
- `scripts/guides/advanced/auto_setup.py`, "What Auto Decides", should say what `PYAUTO_SETUP=cpu` sets, and that a value the user sets is respected.
- Say that a node with a tight limit on processes (`ulimit -u`) needs `OPENBLAS_NUM_THREADS=1` before Python starts: the main process and a Nautilus neural network start all threads, as they did before.

Source: cloud shift 2026-12-31-pm, PyAutoFit#1921.

**Built on 2027-01-01, not merged:** branch `claude/quirky-mayer-ohrtpo` of autolens_workspace and autogalaxy_workspace, autolens_workspace#782 (open until the next release) and autogalaxy_workspace#303 (merged 2027-01-01). Do not start it again. The templates set one thread, `NUMBA_NUM_THREADS` too because `setup="auto"` sets every library to it. With this a worker has 1 thread with the released libraries (4 before). `auto_setup.py` describes PyAutoFit#1921, so merge autolens_workspace after the next release.
