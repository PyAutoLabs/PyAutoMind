## sparse-operator-int32-indexes
- issue: https://github.com/PyAutoLabs/PyAutoArray/issues/760
- completed: 2026-12-21
- library-pr: https://github.com/PyAutoLabs/PyAutoArray/pull/761
- approved: shift brief 2026-12-21-pm (--auto, supervised; merge mode auto-merge on green after a merge slot, by the close-out)
- heart: organism Heart RED (release validation FAILED, stage integrate); acknowledged at launch in the brief's heart-ack
- summary: SparseLinAlgImagingNumba stores indexes and lengths as int32 behind index_array_int32_from (raises InversionException outside [0, int32 max]); dataset.apply_sparse_operator_cpu drops its .astype("int") casts. HST/3.5" payload 177.66 MB -> 133.21 MB nbytes (pickle 178.83 -> 134.38 MB); indexes 88.77 -> 44.38 MB. Results bit-identical (unit tests cover two-stage, direct and off-diagonal kernels; HST FitImaging parity identical curvature, data vector, log_evidence). Precision operator kept float64: float32 breaks bit-identity, a lossy option would be its own task. Not done: profiling the pool-vs-serial 1.7 s vs 0.25 s inversion gap the prompt mentions (conditional on PyAutoFit#1548, out of scope). Seen in smoke: stale local FITS datasets with no WCS fail the north-up default (autolens_workspace_test jax_likelihood/database scrape deps, autocti imaging_ci data_preparation), pre-existing on main.

## Original prompt

# Sparse CPU operator: shrink the 172 MB per-dataset payload (int32 indexes, compressible precision operator)

Target: PyAutoArray
Type: refactor
Autonomy: supervised
Consequence: notify
Witness: `indexes` (and every other index array on `SparseLinAlgImagingNumba`) is int32 behind an overflow guard, the payload of `Imaging.apply_sparse_operator_cpu()` at HST/3.5" is measured before and after and recorded in the PR (172 MB before), and the existing sparse-operator tests plus the `cpu_fast_modeling` parity check give bit-identical results.
Review-minutes: 0
Unattended: ready
Verified: 2026-12-21 1d14ed4f (PyAutoArray)
Lane: any

## Context

`Imaging.apply_sparse_operator_cpu()` attaches a `SparseLinAlgImagingNumba` of ~172 MB at HST/3.5" (measured
2026-08-30, `subhalo_validation/scripts/scratch/memory_growth.py`): `psf_precision_operator_sparse` 84.5 MB and
`indexes` 84.5 MB. `indexes` is almost certainly int64 where int32 suffices (n_pixels ≪ 2^31), halving it;
the precision operator may be compressible too. Beyond the per-process RSS (×8 workers), the size made the
dataset hostile to any path that serialises it (PyAutoFit #1547 pickled it per task; fixed in #1548, but a
lean operator is a defence in depth). Also worth checking why the per-call inversion under the pool cost
1.7 s vs 0.25 s serial in the harness — if that gap survives #1548, profile it.

## Acceptance

- `indexes` (and any other index arrays) stored as int32 with a guard; numba kernels accept the dtype.
- Payload measured before/after (`pickle.dumps` size or `nbytes` sum) and recorded in the PR.
- Existing sparse-operator tests + `cpu_fast_modeling`-style parity check unchanged in results.
