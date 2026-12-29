# `jax.jit(jax.vmap(fn))` at B=50 returns wrong HST-scale inversion log likelihoods on an A100

Type: bug
Target: autoarray
Repos:
- PyAutoArray
- autolens_profiling
Themes:
- jax
- inversion
- hpc-gpu
Difficulty: medium
Autonomy: supervised
Priority: high
Status: draft — filed from certified-solver phase C1 (autolens_profiling#304), human-approved 2026-09-25
Epic: certified-positive-solver
Consequence: judge
Witness: A minimal script (no profiling harness) that builds the library imaging likelihood for the HST-scale fixed-light Delaunay N=1500 (or rectangular 39x39) pixelized source used in C1, evaluates B=50 lanes with `jax.jit(jax.vmap(fn))` and the same 50 lanes with per-lane `jax.jit(fn)`, and shows > 1 nat disagreement on the A100 80GB in fp64 (C1: 44-50/50 lanes). Then the same script records whether it reproduces (a) on CPU, (b) with `XLA_PYTHON_CLIENT_ALLOCATOR=platform`, (c) with `XLA_PYTHON_CLIENT_ALLOCATOR=cuda_malloc_async`, (d) with a smaller `XLA_PYTHON_CLIENT_MEM_FRACTION`, and whether the `bfc_allocator.cc:317` warning appears in each. The fix (or an XLA upstream report plus a library-side guard) is witnessed by the same script agreeing to <= 1e-6 relative on every finite lane at B=50.
Review-minutes: 15
Unattended: no
Lane: ral
Filed: 2026-09-25

## Why this target

The fault is in a batched pixelized-inversion likelihood under XLA: the allocation that fails over
(18.31 GiB Delaunay / 18.56 GiB rectangular) is B x the 0.37 GiB PSF-convolved mapping cube, which
PyAutoArray's inversion builds. PyAutoArray owns that code path, so localisation starts there. It
may turn out to be an XLA/JAX bug under allocator pressure, in which case the deliverable is an
upstream report plus a library-side guard (for example a batch-size cap or chunked vmap). It is
not a solver question: every solver shows it (library PDIP, certified+PDIP, certified+none).

## The finding (autolens_profiling#304, phase C1, RAL array 350768)

- Device: NVIDIA A100 80GB PCIe, fp64, HST imaging, fixed lens light, dense inversion, border
  relocation on; Delaunay N=1500 and rectangular 39x39=1521; lanes replayed from real `af.Nautilus`
  proposal batches.
- At **B=50**, `jax.jit(jax.vmap(fn))` returns wrong log likelihoods on **44-50 of 50 lanes**, on
  both meshes, in all six B=50 tasks. Median error about 5200 nats (Delaunay) and 6000 nats
  (rectangular); relative error on individual lanes up to 9x (cross-composition 9.12 / 8.59
  relative, 2.07e5 / 2.13e5 nats worst).
- Example: Delaunay pix1, `call00015_lane00` (lane row 300), library PDIP: vmap **18700.6**, scalar
  `jit(fn)` **24758.5**, the capture's own Fitness evaluation **24758.5**. At B=16 and B=20 the same
  lane gives 24758.5 in both compositions.
- The values are not a permutation of other lanes' values (checked on the Delaunay PDIP task).
- **The C1 gate was blind to it:** the vmap arm and the independently compiled vmap library-PDIP
  reference agree with each other, so the own-composition 1e-9 pin passed most lanes. Only the
  ungated cross-composition column showed the fault.
- All six B=50 tasks, and only those, log XLA's
  `bfc_allocator.cc:317 ... ran out of memory trying to allocate 18.31 GiB` (18.56 GiB rectangular)
  `... The caller indicates that this is not a failure` warning, 10 times per task, peak use 58.8 GB.
  None of the 18 B <= 20 time tasks or the 4 rate tasks logs it or shows the fault. This is an exact
  correlation in one array, **not a demonstrated cause**.
- B=100 does not run at all (73.3 / 74.3 GiB single allocation, RESOURCE_EXHAUSTED) — a separate,
  honest OOM, not this bug.

## Cause (found 2026-12-29 on a CPU; not yet confirmed on a GPU)

A known XLA bug, not allocator pressure and not PyAuto code. After an inverse FFT, XLA applies
the 1/N scaling through a cuBLAS call that takes a 32-bit length. Past 2^31 - 1 output values
the length wraps negative, cuBLAS does nothing, and XLA reports success
([openxla/xla#45009](https://github.com/openxla/xla/issues/45009), seen on jaxlib 0.10.2 with the
same allocator warning). The fix ([#55357](https://github.com/openxla/xla/pull/55357)) landed on
2026-12-21. jaxlib 0.12.2, the newest release, pins XLA `b154f088`, which still has the 32-bit call;
JAX main has the fix.

Here it hits the `irfft2` in `Convolver.convolved_mapping_matrix_from`, whose output has
batch x source pixels x frame values. On the HST cell the blurred mapping matrix comes out 180
times too large (one side of the 180x180 frame: only the last FFT stage crosses the limit).

Evidence: on a CPU, at the C1 library revisions and jax 0.10.2, multiplying that `irfft2` by a
factor and changing nothing else gives:

| Lane | A100 one at a time | CPU x1 | A100 B=50 | CPU x180 |
|---|---|---|---|---|
| 17 | 19481.557 | 19481.557 | 13360.531 | 13360.503 |
| 18 | 18812.947 | 18812.947 | 12594.119 | 12594.124 |
| 31 | 19182.856 | 19182.856 | 13020.245 | 13020.240 |
| 46 | 19139.566 | 19139.566 | 12905.386 | 12905.404 |

Factors 10, 60 and 1000 miss by 1000 nats or more; 32400 (the whole frame) gives NaN. These are the
four Delaunay lanes whose parameters could be regenerated: the capture `.npz` was never committed,
and the other lanes did not reproduce the recorded one-at-a-time values, so they test nothing. The
rectangular mesh was not tested.

First batch that is wrong, HST, 3.5" mask:

| Source pixels | Release 2026.12.25.1 (180x180) | main (160x160, PyAutoArray#796) |
|---|---|---|
| 500 | 133 | 168 |
| 1000 | 67 | 84 |
| 1500 | 45 | 56 |

`af.Nautilus` defaults to `n_batch=100`, so a 1000-pixel HST fit on a GPU with enough memory would
be silently wrong. The multi-start gradient searches also vmap every start unless `batch_size` is
set. Among the committed `autolens_profiling` imaging rows only the six B=50 tasks are affected.

Check without PyAuto code (A100; float32 to save memory, same length limit):

```python
"""Does this jaxlib skip the 1/N of an inverse FFT past 2**31 output elements?

Run on an 80 GB GPU with nothing else on it. Round-trips ones through rfft2/irfft2 at the HST
frame and 1500 source pixels: every value should be 1. An affected jaxlib prints
1 at batch 44 and 180 at batch 45 (the last FFT stage loses its 1/180).
"""
import jax
import jax.numpy as jnp


@jax.jit
def round_trip(x):
    y = jnp.fft.irfft2(jnp.fft.rfft2(x), s=(180, 180))
    return y.min(), y.max()


print(jax.__version__, jax.devices()[0])
for batch in (44, 45):
    lo, hi = round_trip(jnp.ones((batch, 1500, 180, 180), jnp.float32))
    print(batch, batch * 1500 * 180 * 180 > 2**31 - 1, float(lo), float(hi))
```

To regenerate the lanes, `lensed_source.fits` must be rebuilt with the old `[4, 2, 1]` light-profile
over-sampling: RAL held a cached copy from before autolens_profiling#235. Rebuilt that way, the S3
evidence is 29155.000167 (recorded: 29155.000174); with `[4, 2, 2]` it is 29140.2959. That stale,
git-ignored cache probably also explains the open HST `adapt_split` pin drift in
`wiki/campaigns/imaging/imaging_over_sampling.md`, which has the same two values.

## Evidence

- autolens_profiling commit `e38f645` (on main via autolens_profiling#309; record `complete/2026/09/certified-solver-phase-c1-lane-rate.md`):
  JSONs `results/breakdown/imaging/*jitvmap50_captured_pix1*` (six tasks: 14-16 Delaunay, 26-28
  rectangular), per-lane `vmap.lane_construction.lane_rows`.
- Sidecar: `results/notes/certified_solver_phase_c1_job350768.json` (sacct rows, allocator
  excerpts, checksums).
- Note: `results/notes/certified_solver_phase_c1_lane_rate_2026_09.md`, Diagnosis 3.
- Library mains at replay: PyAutoArray `3de624b5`, PyAutoFit `dd9fbe0a`, PyAutoGalaxy `70a61e26`,
  PyAutoLens `86054bbc`, PyAutoNerves `1fa613aa`.

## Risk

Silent wrong likelihoods for any user batching >= 50 HST-scale pixelized lanes in one
`jit(vmap)` call on a GPU. Production Nautilus `n_batch=20` did not show it in C1, but nothing
currently prevents a larger batch, and nothing reports the failure — XLA says "not a failure".

## What

1. Run the check above on the A100 to confirm the cause.
2. Merge the guard: PyAutoArray#809, a draft until the A100 check passes (human-approved 2026-12-29). It
   adds `autoarray/operators/fft_jax.py`, which splits an FFT whose batch would pass the limit. It
   also covers gradients, because the gradient of a forward FFT is an inverse FFT. It is tested on a
   CPU with the GPU path forced on; an A100 run at B=50 against one model at a time must still
   confirm it and time it.
3. Raise the jaxlib floor once a release carries the fix and delete the guard. Rerun the six B=50 tasks.
4. Any C2 batched-guard work must keep a gated cross-composition check so this class of fault is
   visible.
