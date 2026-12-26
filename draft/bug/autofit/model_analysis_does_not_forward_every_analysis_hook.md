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
