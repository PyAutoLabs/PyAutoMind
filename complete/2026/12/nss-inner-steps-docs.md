- completed: 2026-12-27
- library-pr: https://github.com/PyAutoLabs/PyAutoFit/pull/1902
- shift-issue: https://github.com/PyAutoLabs/PyAutoMind/issues/669
- pending-release: PyAutoFit@https://github.com/PyAutoLabs/PyAutoFit/pull/1902

Cloud Growth shift of 2026-12-27. Merged on the human's approval in chat ("Yes do it all prm I approve").

- **What changed:** the `af.NSS` docs say how many inner steps it needs and why (173507c61). The default is still 5.

## Original prompt

# Say how many inner steps af.NSS needs

Type: docs
Target: PyAutoFit
Repos:
- PyAutoFit
Difficulty: small
Autonomy: safe
Priority: normal
Memory: wiki/methods/concepts/sampler-benchmarks.md
Status: formalised
Consequence: judge
Review-minutes: 9
Unattended: ready
Lane: any

The `af.NSS` docstring describes `num_mcmc_steps` only as "Number of slice-MCMC inner steps per dead-point batch." It does not say that the default of 5 is too few for most lens models.

## What to change

In `autofit/non_linear/search/nest/nss/search.py`, extend the `num_mcmc_steps` entry so a user learns:

- blackjax advises at least `max(5, 2 * dim)` inner steps, where `dim` is the number of free parameters. The number of parameters itself is the bare minimum.
- The default of 5 therefore suits only models with one or two free parameters.
- Too few steps can make the log evidence wrong, or end the run in a wrong mode. A good best fit does not show that the evidence is right.

`docs/searches/index.rst` lists `af.NSS` in two tables. Add one sentence there if it fits the table or the text around it. First check whether the tables are generated from `search/registry.py`; if they are, edit the source and regenerate.

## Do not change

Leave the default at 5. `num_mcmc_steps` is an identifier field, so a new default would change results, run times and the identity of saved fits. That is a separate decision for the human. Add no warning or other runtime behaviour.

`af.SMC` also has `num_mcmc_steps=5`, but none of this evidence covers it. Leave it alone.

## Evidence

- blackjax 1.7.1, `blackjax/ns/nss.py`: "Use `num_inner_steps >= max(5, 2 * dim)` for reliable mixing", and bare `dim` "can bias the evidence *upward* for `dim > 10`".
- Our own runs at 10, 15 and 40 free parameters: PyAutoMemory `wiki/methods/concepts/sampler-benchmarks.md`, "Lesson: the default inner steps of `af.NSS` are too few". There the error went both high and low.

## Done when

The docstring gives the rule and the reason, the default is unchanged, and the PyAutoFit tests and docs build pass.

Origin: the first Consolidation batch (PyAutoBrain#959). The human asked for this task in chat on 2026-12-24.

<!-- formalised by the Intake (Conception) Agent on 2026-12-24 from file:/tmp/claude-0/s/159485350551/scratchpad/in/nss_inner_steps_docs.md -->
