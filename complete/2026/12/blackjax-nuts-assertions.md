- completed: 2026-12-28
- library-pr: https://github.com/PyAutoLabs/PyAutoFit/pull/1903
- shift-issue: https://github.com/PyAutoLabs/PyAutoMind/issues/670
- pending-release: PyAutoFit@https://github.com/PyAutoLabs/PyAutoFit/pull/1903

Cloud Growth shift of 2026-12-27. Merged on the human's command in chat ("Prm all").

- **What changed:** `BlackJAXNUTS` finishes on a model with an ordering assertion. It crashed after all the sampling. The other 14 searches tested did not have the fault.

## Original prompt

# BlackJAX NUTS crashes after sampling on any model with ordering assertions

Type: bug
Target: PyAutoFit
Repos:
- PyAutoFit
Themes:
- samplers
Difficulty: small
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Witness: a `BlackJAXNUTS` fit of a model with an ordering assertion finishes and writes its samples, in a regression test that fails on today's `main`.
Review-minutes: 5
Unattended: ready
Lane: any
Filed: 2026-12-27

`_log_likelihood_only` in `autofit/non_linear/search/mcmc/blackjax/nuts/search.py` (line 673 on `4a08ecce0`) builds the instance under `jax.jit` without `ignore_assertions=True`. A model with an assertion then raises `TracerBoolConversionError`, after all the sampling is done. This is why NUTS has 0 of 250 runs accepted on `gaussian_x3_blend`: they crashed.

The fix is that one argument. The patch is `results/settings_trials/nuts_ignore_assertions.patch` in PyAutoLabs/autofit_inference#27. With it, PyAutoFit's MCMC tests pass (104). Still to do: the regression test, and a check of the other JAX searches for the same omission.

It stops the crash only. From a cold start NUTS still gives a wrong answer on that problem (0 of 8 accepted); from a short Nautilus fit it was accepted 8 of 8 times.

Reproduce, in autofit_inference: `python scripts/misc/trials/settings_trial.py blackjax_nuts warmup_20_samples_20 100 --results-root <dir>`

Related: `draft/research/autofit/nuts_prior_wall_divergence.md`.

Source: cloud Adaptation shift, 2026-12-27.
