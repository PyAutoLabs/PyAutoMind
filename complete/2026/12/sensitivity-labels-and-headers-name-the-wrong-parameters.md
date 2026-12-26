- completed: 2026-12-26
- library-pr: https://github.com/PyAutoLabs/PyAutoFit/pull/1901
- shift-issue: https://github.com/PyAutoLabs/PyAutoMind/issues/667

One of five changes in PyAutoFit#1901, merged on 2026-12-26 on the human's word in chat. Its pending release is tracked in `emcee-and-zeus-stop-early-on-resume.md`.

- **What changed:** labels and `results.csv` headers now follow the order of the values. The fits were always right; only the names were wrong.
- **Witness met:** new tests with priors created in a different order from the attributes, which fail without the fix.
- **For users (release note):** where the two orders differ, columns and job folder names change, so a resumed sensitivity run refits those cells. The human ruled this acceptable on 2026-12-26, so there is no migration.

## Original prompt

# Sensitivity mapping labels and results.csv headers can name the wrong parameters

Type: bug
Target: PyAutoFit
Repos:
- PyAutoFit
Difficulty: small
Autonomy: supervised
Priority: high
Status: formalised
Consequence: judge
Witness: with a perturb model whose priors were created in a different order from its attributes, every label and every `results.csv` column matches the values in the corresponding perturb instance.
Review-minutes: 10
Unattended: ready
Lane: any
Filed: 2026-12-26

`Sensitivity._labels` and `_headers` (`autofit/non_linear/grid/sensitivity/__init__.py:384`, `:392`) walk `perturb_model.prior_tuples`, which is attribute order. `_physical_values`, `_perturb_instances` and `_perturb_models` use prior-id order. When the two orders differ, labels and headers are paired with the wrong values.

Reproduced on `main` (13fa2013ce91) with `centre` in 100 to 200 and `sigma` in 0 to 1, where the `sigma` prior was created first:

- headers: `centre, sigma`; the row they head: `0.25, 175.0`
- label: `centre_125.0_sigma_0.75`; instance fitted: centre 175, sigma 0.25

The fits use consistent values; only the names are wrong. Maps with one perturbed parameter are not affected.

Decided by the human, chat 2026-12-26 ("sensitivity thing js fine"): correct the labels, and accept that a resumed sensitivity run will not find folders written under the old, wrong names. No migration is needed. Say so in the PR and release note.

Source: cloud Remodelling shift, 2026-12-26; filed at the human's request.
