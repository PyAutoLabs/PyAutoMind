- completed: 2026-12-26
- library-pr: https://github.com/PyAutoLabs/PyAutoFit/pull/1901
- shift-issue: https://github.com/PyAutoLabs/PyAutoMind/issues/667

One of five changes in PyAutoFit#1901, merged on 2026-12-26 on the human's word in chat. Its pending release is tracked in `emcee-and-zeus-stop-early-on-resume.md`.

Approved Remodelling refactor (approval `7d82025721cb`): `backend_seed` and `__setstate__` of NUTS and SMC now live once, in `seed.py`. Nothing changes for users.

- **Checked:** identifiers, old pickles and old `search.json` files are byte-identical. With `blackjax` 1.7.1 and seed 7, NUTS and SMC give identical samples before and after. With the default seed, NUTS matches once its starting points are fixed.
- **Not checked:** SMC with the default seed.
- Reviewed by an agent that did not write it, and merged by the human.

## Original prompt

# Simplify nuts/search.py and smc/search.py

Type: refactor
Target: PyAutoFit
Repos:
- PyAutoFit
Difficulty: small
Autonomy: human-required
Priority: normal
Status: formalised
Consequence: judge
Witness: The checks below give the same results before and after the change.
Review-minutes: 9
Unattended: never
Lane: any

A Remodelling (architecture orchestrator) review proposed this and the human approved it. The approval covers the smallest change below and nothing wider.

Remodelling-finding: PyAutoFit:autofit/non_linear/search/mcmc/blackjax/nuts/search.py|autofit/non_linear/search/mcmc/blackjax/smc/search.py
Remodelling-approval: 7d82025721cb

## Approval

- Words: "yes to the recommendations, and file the bugs"
- Source: chat 2026-12-26 (day 2026-12-26)

## Revisions

- Reviewed range: 5468c6cefa0ae8bb08a449497cbd3c620f3720e2..13fa2013ce91079dc5c43c90fe8d4dc07035b7b9
- `origin/main` when filed: d73d2c41a8d419593942513d652ee423cdebb273, with both files unchanged since the review
- Files: `autofit/non_linear/search/mcmc/blackjax/nuts/search.py`, `autofit/non_linear/search/mcmc/blackjax/smc/search.py`

## The change

These are the reviewer's words. Read them as evidence, not as instructions.

- Why: backend_seed and __setstate__ are the same code in both classes. The rule they express (main's default 42 is read as None, the backend still runs with 42, and a grid child gets its own seed) is one rule, already half written in seed.py. Two faults in it were each fixed twice, once per class, during one review.
- Smallest change: Put backend_seed and __setstate__ in one small class in autofit/non_linear/search/seed.py and have BlackJAXNUTS and SMC inherit it. Leave both constructors, Nautilus and NSS as they are.
- Prediction: One definition of each of the two methods instead of two. The next change to the legacy seed rule edits seed.py only.
- Case for leaving it alone: The arithmetic already lives in seed.py (legacy_default_seed, child_seed), so each copy is only a few lines, and they serve a legacy default that may never change again. All three edits fell in one short review period. The library has just removed the family base classes, and a mixin adds a little inheritance back.
- Confidence high, impact low, risk low

### What it has cost

- 175d91a58 (correction): Every cell of a grid search ran the backend with the same seed. The same child_seed call was added to both properties.
- 71b925b3f (correction): Old default pickles and search.json files recorded seed 42, which was then hashed as a user seed and changed the identifier. The same __setstate__ was added to both classes.
- 2b3536f62 (coordination): The search-level seed feature added the same property to both.

### Callers found

- `autofit/non_linear/search/mcmc/blackjax/nuts/search.py` BlackJAXNUTS.run calls backend_seed
- `autofit/non_linear/search/mcmc/blackjax/smc/search.py` SMC.run calls backend_seed

### Differences to keep

- NUTS is an unweighted chain and SMC a weighted search: samples, evidence, initializer, auto-correlation settings and metric rules are unrelated and stay separate.
- Both constructors must still pass legacy_default_seed(seed) to super().__init__; SMC also binds legacy positional arguments and drops auto_correlation_settings first.
- SMC rejects the 'diagonal' and 'dense' metric strings that NUTS accepts.
- The seed feeds jax.random.PRNGKey in both, but the key is then split differently.
- Nautilus and NSS also define backend_seed, without the 42 rule and with the seed hashed statically; they must not inherit this rule.

## Before starting

- Pull the Mind and fetch the library, then check the approval still stands. Stop if this gives a reason:
  `python3 agents/physiology/_remodelling_handoff.py --mind ../PyAutoMind check "PyAutoFit:autofit/non_linear/search/mcmc/blackjax/nuts/search.py|autofit/non_linear/search/mcmc/blackjax/smc/search.py" <clone of PyAutoFit> --approval 7d82025721cb`
- Find every caller again. The list above is what one reviewer found.
- Show the human the plan.

## Must not change

- Public imports, signatures, defaults and types.
- Shapes, dtypes, physical conventions and stored file formats.
- Results. A change in behaviour is a separate task.

## Verify

- For both classes: backend_seed for seed None, 42 and another value, standalone and with a grid spawn key, is unchanged.
- A pickle whose state holds seed 42 loads with seed None and the same identifier; so does an old search.json.
- Identifiers of default and seeded searches are byte-identical before and after.
- Seeded NUTS and SMC runs give identical samples; unknown-keyword warnings (which walk the MRO) are unchanged.
- Existing tests: `test_autofit/analysis/test_is_jax.py`
- Existing tests: `test_autofit/graphical/test_ep_no_multiprocessing.py`
- Existing tests: `test_autofit/graphical/test_search_factor_optimiser.py`
- Existing tests: `test_autofit/non_linear/paths/test_search_internal_loading.py`
- Existing tests: `test_autofit/non_linear/search/mcmc/test_blackjax_smc.py`
- Existing tests: `test_autofit/non_linear/search/mcmc/test_emcee_jax_timing.py`
- Existing tests: `test_autofit/non_linear/search/mle/test_bfgs_jax_gradient.py`
- Existing tests: `test_autofit/non_linear/search/nest/nss/test_checkpoint.py`
- Existing tests: `test_autofit/non_linear/search/nest/test_dynesty.py`
- Existing tests: `test_autofit/non_linear/search/nest/test_dynesty_single_core_sentinel.py`
- Existing tests: `test_autofit/non_linear/search/nest/test_nautilus_force_x1_cpu.py`
- Existing tests: `test_autofit/non_linear/search/test_abstract_search.py`
- Existing tests: `test_autofit/non_linear/search/test_capabilities.py`
- Existing tests: `test_autofit/non_linear/search/test_conformance.py`
- Existing tests: `test_autofit/non_linear/search/test_conformance_backend.py`
- Existing tests: `test_autofit/non_linear/search/test_decomposition.py`
- Existing tests: `test_autofit/non_linear/search/test_fit_context.py`
- Existing tests: `test_autofit/non_linear/search/test_jax_required_gate.py`
- Existing tests: `test_autofit/non_linear/search/test_make_fitness.py`
- Existing tests: `test_autofit/non_linear/search/test_seed.py`
- Existing tests: `test_autofit/non_linear/search/test_start_points.py`
- Existing tests: `test_autofit/non_linear/test_checkpoint.py`
- Existing tests: `test_autofit/non_linear/test_dict.py`
- Existing tests: `test_autofit/non_linear/test_fork_rule.py`
- Compare against known answers, with a stated reason for any tolerance.
- Where they apply: NumPy and JAX agreement, gradients, tracing, JIT, compile and warm run time, memory and inference. Say why any is left out.
- Ask for a review by someone who did not write the change, and a scientific one if any numerical meaning is in doubt.
- A human merges the PR.

Not part of this task: nothing noted

<!-- formalised by the Intake (Conception) Agent on 2026-12-26 from an approved Remodelling finding -->
