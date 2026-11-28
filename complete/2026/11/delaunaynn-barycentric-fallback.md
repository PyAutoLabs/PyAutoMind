## delaunaynn-barycentric-fallback
- issue: https://github.com/PyAutoLabs/PyAutoArray/issues/722
- completed: 2026-11-28
- library-pr: https://github.com/PyAutoLabs/PyAutoArray/pull/723
- workspace-pr: https://github.com/PyAutoLabs/autolens_workspace_test/pull/377
- pending-release: PyAutoArray@https://github.com/PyAutoLabs/PyAutoArray/pull/723

- `log_det_sparse_spd_from` raises `LinAlgError` on NaN/inf before SuperLU, which occasionally segfaulted on NaN `AdaptSplit` matrices and killed Nautilus workers on RAL (jobs 417110, 417112, 417100, 417195).
- Failed Sibson rows (cavity cap, neighbour cap, degenerate) take the barycentric weights of their own simplex instead of NaN, identically on the NumPy reference, numba prange + serial builds and JAX (jit/vmap, finite gradients); rows inside the caps bit-for-bit unchanged. Reverses the deliberate NaN choice of PyAutoArray#629.
- numba vs JAX parity tests added (max |dw| 4.1e-15); numba parity runs on both builds. Full suite 2720 passed.
- Research, signed off by the human: 0 failed rows over 603 good-model evaluations (3 completed `mass_total[1]` fits — SLACS slacs0008-0004, simulated pl_eff_0, COWLS COSJ100140+020632; HilbertSNR, max 15 cavity / 17 neighbours of 32), evidence bit-for-bit equal to main. At 599 prior draws (Overlay) 67% had failed rows; 394/399 now finite. HilbertSNR prior draws reach the caps often (111/150). Note: Science/scratch/slacs_bells_segv_20261128/research/RESULTS.md.
- Trap: numba vs reference is bit-for-bit, but JAX vs numba only ~1 ulp (XLA reorders); pin non-failed rows by digests computed on main, not by a large-cap oracle (argsort length changes summation order).
- Left open from draft/research/autoarray/delaunaynn_is_a_nan_likelihood_the_right.md: questions 3 (early exit) and 4 (what the sampler sees); questions 2 and 5 and the SIGSEGV cause are answered here.
- Found in passing: likelihood at bad prior draws depends on earlier evaluations in the same worker (state/cache leak, up to 1e-4 relative; ~1e-14 at good models) — flagged for its own task.
- Human step outstanding: pinned RAL base /mnt/ral/jnightin/PyAuto_wt/sdssj0946-v2 needs this commit before the crashed jobs are resubmitted.

## Original prompt

# DelaunayNN: barycentric fallback for failed rows; no NaN into SuperLU

Type: bug
Target: PyAutoArray
Repos:
- PyAutoArray
Difficulty: large
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Witness: a PyAutoArray test builds a DelaunayNN mesh with crowded vertices whose rows overflow the 32 / 32 caps and asserts that each such row equals the barycentric weights of its simplex on the NumPy reference, the numba kernel and JAX under jit, with no NaN in the mappings or the regularization matrix and rows inside the caps bit-for-bit unchanged; log_det_sparse_spd_from raises LinAlgError on NaN input; and a results note gives the failed-row counts over the posterior samples and the maximum-likelihood model of at least one completed fit, with the log evidence there unchanged by the fallback.
Review-minutes: 25
Unattended: ready
Lane: wsl-data
Issue: https://github.com/PyAutoLabs/PyAutoArray/issues/722
Issued: 2026-11-28

Filed at the human's request on 2026-11-28, from the science project
`slacs_bells_subhalo_grid` (`~/Science/Science/active/slacs_bells_subhalo_grid`, Cortex key
`slacs_bells_subhalo_grid`), RAL jobs 417110, 417112 and 417100. One task, one change in
@PyAutoArray: the guard, the fallback and the research below ship together.

## The human's words

> the fallback is good, intake that all as one task in one change, but also include it doing
> research to ensure on good models it shouldnt be required.

> and make sure it would be used in JAX

## What is wrong

- `al.mesh.DelaunayNN` interpolates with Sibson natural-neighbour weights
  (`autoarray/inversion/mesh/interpolator/sibson.py`, numba body `_sibson_numba.py`) in tables of
  fixed shape: `SIBSON_MAX_CAVITY_TRIANGLES = 32`, `SIBSON_MAX_NEIGHBORS = 32`. A row that
  overflows either cap, or is flagged degenerate, has **every weight set to NaN**
  (`_sibson_numba.py:328-339`; reference `_sibson_single_from_tables`), a deliberate choice of
  PyAutoArray#629 / PR #637. The `overflow` and `degenerate` flags the kernel returns are read
  nowhere outside `sibson.py`.
- The NaN reaches the `AdaptSplit` regularization matrix, and on the NumPy path
  `inversion_util.log_det_sparse_spd_from` hands that matrix to `scipy.sparse.linalg.splu`
  (SuperLU, `SymmetricMode`, `diag_pivot_thresh=0.0`). SuperLU usually raises "Factor is exactly
  singular"; occasionally it segfaults, killing a Nautilus pool worker (`SearchException`, exit
  code -11). The sparse route runs only on NumPy (`sparse=self._xp is np`), so the crash is
  CPU-only; on JAX the NaN gives a rejected sample.
- On RAL this killed 16 of 60 chain tasks and 5 subhalo-grid tasks, always in a search whose
  mass model is free and drawn from wide priors (`source_pix[1]`, `mass_total[1]`, the grid
  cells), never in 44 `light[1]` searches of about 11 hours each, where the mesh is fixed.

## What to do, in one change

1. **Guard.** `log_det_sparse_spd_from` raises `np.linalg.LinAlgError` on a matrix with
   non-finite values, before `splu` is called. Keep it as a safety net whatever DelaunayNN does.
2. **Per-row fallback.** A Sibson row that overflows a cap or is degenerate takes the plain
   Delaunay barycentric weights already computed for that point (the row's own simplex), in
   place of NaN. The table shape stays fixed. The response must be identical on the NumPy
   reference, the numba kernel and the JAX path, for the data grid and for the split points.
3. **JAX.** The fallback must be used on the JAX path (`jax_delaunay_nn` and the JAX branch of
   `sibson_mappings_weights_from_tables`), not only on numba: under `jax.jit` and `vmap` a failed
   row gives the barycentric weights, a finite likelihood and a finite gradient. Show it in a
   test, and confirm in a `setup` with `backend="jax"` that the analysis takes that path.
4. **Research, same task.** Show that the fallback is not needed on good models:
   - count failed rows by cause (cavity cap, neighbour cap, degenerate), for the data grid and
     the split points, over posterior samples and at the maximum-likelihood model of completed
     fits;
   - confirm the log evidence at those models is unchanged by the fallback (rows inside the
     caps must be bit-for-bit as before);
   - cases: a completed `mass_total[1]` of `slacs_bells_subhalo_grid` (40 chains are complete on
     RAL; samples are not pulled to the laptop), a simulated lens from
     `~/Science/Science/simulators`, and the COWLS case of the research draft below (restricted
     data: do not copy it out of its project);
   - report where the fallback does fire (prior draws) and how many rows it touches, and state
     whether a `Hilbert` / `HilbertSNR` mesh at a good model can ever reach the caps.
   The human signs off the result before the change is merged.

## What was measured (2026-11-28, laptop, PyAutoArray main 67e7ee4d, which matches the RAL pin 86623611 for this code; SciPy 1.17.1, numba 0.68.1, numba sparse path)

Case: `source_pix[1]` of `slacs_bells_subhalo_grid/scripts/slam.py` on slacs0157-0056 (HST,
0.05"/pixel, 3.5" mask, 15361 image pixels, 1201-point Overlay mesh + 30 edge points,
`DelaunayNN` + `AdaptSplit`), a lens whose chain crashed on RAL.

- **Crash reproduced.** With `faulthandler` on, 4 of 4 local crashes are inside
  `scipy.sparse.linalg.splu`, called from `log_det_sparse_spd_from` via
  `log_det_regularization_matrix_term`, each on a regularization matrix with NaN (8,671 to 18,206
  NaN entries of a 1230 x 1230 matrix). Rate: 2 crashes in about 1,650 full-likelihood prior
  draws. It is intermittent: a crash matrix repeated thousands of times raised "exactly
  singular" every time, and a crashed worker's draw sequence replayed without crashing.
- **Guard A/B.** 10 workers x 600 prior draws through the regularization log determinant alone:
  without the guard 5,725 draws completed, 3,880 non-finite matrices, 2 workers killed by SIGSEGV;
  with the guard 6,000 draws, 4,078 non-finite matrices rejected before `splu`, no SIGSEGV.
- **Census of failed rows, 599 prior draws.** At caps 32 / 32, 399 draws (67%) have a failed row.
  With both caps at 256 only 3 (0.5%) do, and those reach 256. Nearly all `degenerate` flags come
  from a truncated cavity, not from the geometry. A failing draw has a median 0.24% of about
  73,000 rows failed (maximum 1.4%). Caps of 64 / 128 / 256 leave 57% / 88% / 99% of draws clean;
  the table size a draw needs has median 56 and 99th percentile 225. The 200 draws clean today
  never exceed 30 cavity triangles or 32 neighbours.
- **Not established.** The fault inside SuperLU is not identified. The fallback itself is
  untested. Failed rows at posterior samples have not been counted.

Scripts and outputs: `~/Science/Science/scratch/slacs_bells_segv_20261128/` (`harness.py` full
likelihood with crash logging, `harness2.py` and `ab_summary.txt` the guard A/B, `harness3.py`
and `census/` the failed-row census, `fault_*.txt` the four stacks, `crash_unit_*.json` the
crashing unit vectors).

## Tests wanted

- `log_det_sparse_spd_from` raises `LinAlgError` on NaN and on inf input.
- A fallback row equals the barycentric weights of its simplex, identically on the NumPy
  reference, the numba kernel and JAX (including under `jit`).
- Rows inside the caps are bit-for-bit unchanged.
- A mesh with crowded vertices gives no NaN in the mappings, the curvature matrix or the
  regularization matrix.

## Related

- `draft/research/autoarray/delaunaynn_is_a_nan_likelihood_the_right.md` (filed 2026-11-28 from
  `cowls_diana_v2`, RAL job 417195, the same crash). This task answers its question 2 with the
  per-row fallback, question 5 for SuperLU, and supplies the SIGSEGV cause it lists as not
  established. Its questions 3 (early exit) and 4 (what the sampler sees) stay open; say in the
  completion record what is left of that draft.
- After the merge, the pinned RAL base `/mnt/ral/jnightin/PyAuto_wt/sdssj0946-v2` (used by
  `slacs_bells_subhalo_grid`, `sdssj0946_subhalo_v2` and `cowls_diana_v2`) needs the commit
  before the crashed jobs are resubmitted. That step is the human's call and is not part of this
  task.

<!-- formalised by the Intake (Conception) Agent on 2026-11-28 from file:/tmp/claude-1000/-home-jammy-Science/d7d67e0d-4d8e-4f0f-ba75-e36dae3631a9/scratchpad/intake_delaunaynn_fallback.md -->
