`Fitness.batch_size` split into two widths: `lh_batch_size` (likelihood batch width, the VRAM knob) and `latent_batch_size` (latent-sample chunk for `compute_latent_samples`).

- PyAutoFit#1885: `Fitness` takes both; `updater.py` passes `latent_batch_size`; preflight tiling and `Analysis.batched_memory_bytes` use `lh_batch_size`; Nautilus `fitness_overrides` sets both to `n_batch`. `Fitness(batch_size=…)` still works with a `DeprecationWarning`, filling `latent_batch_size` and (unless passed) `lh_batch_size`; `fitness.batch_size` is a read-only property returning `lh_batch_size`; old pickles restore into both.
- Decision taken (flagged on the PR): the deprecated keyword also fills `lh_batch_size`, because `autolens_workspace_test` `jax_likelihood` scripts use `Fitness(batch_size=3)` as the likelihood width.

Witness: cross-checkout Nautilus + JAX latents bit-identical (11 samples, width 4); updater control test fails on the old line. Tests 389 passed, 1 xfailed; targeted smoke 91 pass / 18 fail, all 18 reproduced on main (15 stale-dataset `OrientationException`, 3 autocti stale-DB `IntegrityError`); independent Opus review CLEAN; Heart YELLOW under the shift heart-ack. CI green. Merged by the human 2026-12-19 (6bbd287f); closed out by /prm 2026-12-21.

Follow-ups (out of scope, named in the PR): move workspace scripts to the new keywords; formalise `search.batch_size` on `NonLinearSearch`.

## Original prompt

# Split `Fitness.batch_size` into `lh_batch_size` and `latent_batch_size`

Type: refactor
Target: PyAutoFit
Repos:
- @PyAutoFit
Themes:
- samplers
- jax-gradient
- hpc-gpu
Difficulty: small
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: glance
Witness: `Fitness` takes `latent_batch_size` and `lh_batch_size`; `updater.py` passes `latent_batch_size` to `compute_latent_samples`; the old `batch_size` kwarg still works, routing to `latent_batch_size` with a `DeprecationWarning` (unit test); with `latent_batch_size` equal to the old `batch_size` the latent samples are bit-identical to before.
Review-minutes: 3
Unattended: ready
Verified: 2026-12-18 c777c191 (PyAutoFit)
Lane: any
Filed: 2026-07-15 (backfilled from git)

`Fitness.batch_size` currently serves **two unrelated concepts**, which is
actively confusing when reasoning about GPU memory.

## The two meanings

1. **Likelihood / VRAM batching** — "how many model evaluations JAX performs
   simultaneously", the thing that drives VRAM. This is the user-facing meaning:
   - `analysis.print_vram_use(model, batch_size=search.batch_size)` constructs a
     `Fitness(..., batch_size=batch_size)` purely to profile VRAM, and its
     docstring is explicit: *"The `batch_size` sets how many likelihood
     evaluations are performed simultaneously. Increasing the batch size
     increases VRAM usage but can reduce overall run time."*
   - `af.Nautilus` exposes `@property batch_size -> self.n_batch`, and
     `af.MultiStartAdam`/`ADABelief`/`Lion` gained a `batch_size` with the same
     meaning (PyAutoFit#1373/#1374 — how many starts are evaluated per vmapped
     `value_and_grad`).

2. **Latent-sample chunking** — the *only* thing `Fitness.batch_size` is
   actually consumed for inside autofit:
   `updater.py` → `analysis.compute_latent_samples(latent_samples,
   batch_size=fitness.batch_size)` → `latent.py` chunks the batched JAX call
   over `range(0, len(parameter_array), batch_size)`.
   Note `Fitness._vmap` does **not** chunk with it — it is a plain
   `jax.vmap(jax.jit(self.call))`.

So one attribute is set for meaning (1) and consumed for meaning (2). A user
setting it to bound likelihood VRAM is really only changing latent chunking.

## What to do

**Split, do not just rename** — meaning (1) is legitimate and user-facing; only
the latent use is mis-named:

- `latent_batch_size` — the chunk size handed to `compute_latent_samples`
  (the current *actual* consumer; `updater.py` should pass this).
- `lh_batch_size` — the likelihood/VRAM batch ("simultaneous model
  evaluations"), what `print_vram_use` means and what the searches' own
  `batch_size` expresses.

Keep back-compat as appropriate (deprecate `batch_size`, or accept and route it).

## Related, worth deciding in the same pass

`search.batch_size` is a **de-facto generic contract** — "simultaneous model
evaluations", consumed by `analysis.print_vram_use(batch_size=search.batch_size)`
— but it is implemented only as a Nautilus property; the multi-start gradient
searches now also carry a `batch_size` attribute. Consider formalising it on
`NonLinearSearch` (default `None`) so `print_vram_use` has a real contract to
lean on rather than duck-typing, and so `lh_batch_size` and the search-level
knob line up by construction.

Historical note: the NSS `chunk_size` kwarg (PyAutoFit#1303/#1305, "chunked vmap
for inversion-heavy A100 likelihoods") was removed with NSS (#1356), so there is
currently **no** mechanism that chunks a search's likelihood vmap other than the
per-search `batch_size` added in #1374.

<!-- intaken 2026-07-15 from the pixelized multi-start OOM investigation (autolens_workspace_developer#100) -->
