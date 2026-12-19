- pending-release: PyAutoFit@https://github.com/PyAutoLabs/PyAutoFit/pull/1883

A JAX, batched `Fitness` with a `batch_size` (Nautilus's `n_batch`) now compiles its vectorised
likelihood once, whatever length its batches arrive in.

The human chose option 1 (Q41): `call_wrap` sends every batch of another length through
`objective.evaluate_in_chunks` at `(batch_size, n_dim)`, padding the ragged chunk with repeats of its
last row and dropping the padded rows. Values are bitwise identical to one unpadded call. Chunks stay
numpy (a jax-array chunk cached a second entry, measured); `_compiled_width` records `batch_size` so
`time_figure_of_merit` tiles to the compiled shape; an empty batch still returns `[]`. The raw
`objective("batched")` / `_vmap` still compiles per shape (the existing test pins that).

Verification: reproduced on main (cache 1 → 5 over lengths 8,1,8,5,3,19,8; stays 1 on the branch);
new test `test_call_wrap_compiles_once_for_every_batch_length_with_a_batch_size` fails on main and
passes here; `test_autofit/non_linear` 2029 passed (2 flaky under parallel load, pass on rerun);
targeted smoke 15/17 (2 pre-existing stale-dataset `OrientationException`); independent Opus review
CLEAN. A real Nautilus fit compiled once before and after (Nautilus 1.0.5 always sends `n_batch` rows),
so this guards against short-batch callers rather than changing today's count. CI green. Merged
unchanged by the human's /prm, 2026-12-19.

- issue: https://github.com/PyAutoLabs/PyAutoFit/issues/1811
- library-pr: https://github.com/PyAutoLabs/PyAutoFit/pull/1883

## Original prompt

# vmap(jit) likelihood recompiles once per distinct Nautilus batch length

Type: bug
Target: PyAutoFit
Repos:
- PyAutoFit
Themes:
- jax
- nautilus
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: glance
Witness: a Nautilus fit with use_jax_vmap=True over a likelihood whose call sites arrive in varying batch lengths (e.g. sample_shell tails) compiles the vectorised likelihood a bounded number of times (one, or one per padding bucket), not once per distinct batch length; a compile-count probe over one search stays flat after warm-up.
Review-minutes: 3
Unattended: ready
Issue: https://github.com/PyAutoLabs/PyAutoFit/issues/1811
Verified: 2026-12-18 c777c191 (PyAutoFit)
Lane: any
Filed: 2026-09-17

Follow-up split out of PyAutoFit#1631 (release each EP factor search's internals
so JAX executables are collectable). That fix makes the executables collectable
when a search ends; this prompt is about how many are compiled during a search.

`Fitness.call_wrap` promotes a `(d,)` parameter vector to `(1, d)` and hands
the batch to `jax.vmap(jax.jit(call))` (`autofit/non_linear/fitness.py`,
`_vmap`). XLA specialises on the leading batch dimension, so every distinct
Nautilus batch length (`n_batch` in the steady state, but shorter tails from
`sample_shell` and the final exploration phase) triggers another compile of the
same function. Only the first compile is logged ("JAX jit compiling vectorized
(vmap) likelihood function"), so the extra executables are invisible in the
run log; they still cost compile time and, before #1631, section memory.

Proposal: pad or bucket the leading dimension to a small fixed set of sizes
(powers of two up to `n_batch`, or a single `n_batch` pad) and mask the
figure of merit for the padded rows so results are unchanged. Instrument with
a compile-count probe (jax's compilation cache hooks, or a counter on the
wrapped function) and assert it in a test on a synthetic search that feeds
varying batch lengths; report the before/after count and the wall-clock delta
on the 5-factor JAX witness from #1631.

## Answers from the human
- Q41 (2026-11-27, shift 2026-11-26-pm2 question on PyAutoFit#1811): Option 1: pad in call_wrap so every batch compiles at one shape. https://github.com/PyAutoLabs/PyAutoFit/issues/1811#issuecomment-7216451269
