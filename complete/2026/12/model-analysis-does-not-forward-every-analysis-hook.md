- completed: 2026-12-26
- library-pr: https://github.com/PyAutoLabs/PyAutoFit/pull/1901
- shift-issue: https://github.com/PyAutoLabs/PyAutoMind/issues/667

One of five changes in PyAutoFit#1901, merged on 2026-12-26 on the human's word in chat. Its pending release is tracked in `emcee-and-zeus-stop-early-on-resume.md`.

- **Witness met:** `ModelAnalysis` forwards every hook, and a test walks them all, so a new hook cannot be missed.
- **For users (release note):** `with_model` analyses with a fallback can give different samples and evidences, because failed points are re-scored, not resampled. They now match the unwrapped fit. Wrapped fits also write their attributes, results, latents and quick-update images, so they can take longer.
- **Decision taken:** `modify_model` passes on the search's model, not the wrapper's.
- **Left, not filed:** `FactorGraphModel` and `AnalysisFactor` do not forward `prepare_for_model`, `modify_after_fit`, `save_results_combined` or `dataset_identity`. Combined plots are missing when wrapped PyAutoLens analyses are joined in a graph.

## Original prompt

# An analysis wrapped by with_model loses its fallback likelihood, saved attributes and other hooks

Type: bug
Target: PyAutoFit
Repos:
- PyAutoFit
Difficulty: small
Autonomy: supervised
Priority: high
Status: formalised
Consequence: judge
Witness: a test that walks every overridable `Analysis` hook asserts that `ModelAnalysis` reaches the wrapped analysis's version or lists the hook as deliberately not forwarded.
Review-minutes: 10
Unattended: ready
Lane: any
Filed: 2026-12-26

`ModelAnalysis` (`autofit/non_linear/analysis/model_analysis.py`) relies on `__getattr__` to forward, but any method defined on the base `Analysis` hides it. Hooks need a hand-written forwarder and several have none.

Reproduced on `main` (13fa2013ce91): for an analysis wrapped by `with_model`, `fallback_analysis()` and `dataset_identity()` return `None`, and `save_attributes` does not run.

- Without `fallback_analysis`, points the likelihood fails closed on are resampled rather than re-scored (`fitness.py:945`, `graphical/declarative/collection.py:477`).
- By reading only: `save_results`, `save_results_combined` and `perform_quick_update` are not forwarded either.

8064a1521 fixed the same gap for `identifier_tag`. The witness test is there to stop it recurring with the next hook.

By reading only, `FactorGraphModel` does not forward `prepare_for_model`, `modify_after_fit`, `save_results_combined` or `dataset_identity`. Check whether that is intended.

Source: cloud Remodelling shift, 2026-12-26; filed at the human's request.
