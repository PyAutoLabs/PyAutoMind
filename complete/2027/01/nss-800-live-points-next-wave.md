- completed: 2027-01-02
- workspace-pr: https://github.com/PyAutoLabs/autofit_inference/pull/30

Built by cloud shift 2027-01-01-pm, no issue. Reviewed by a separate agent. Merged on the human's command ("Yes to all fix and prm").

The setting is registered and on no menu, as no next wave is written. Its timeout of 1229 s was measured on a cloud machine: probe again on RAL. The human ruled on 2027-01-02 that `correlated_nd@2` stays at 200 live points.

## Original prompt

# Run NSS with 800 live points in the next scored wave

Type: feature
Target: autofit_inference
Repos:
- autofit_inference
Themes:
- samplers
Difficulty: small
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Witness: the sampler registry has `n_live_800_mcmc_steps_50`, the next wave lists it for NSS, wave 2 is unchanged, and the tests pass.
Review-minutes: 5
Unattended: ready
Lane: any
Filed: 2026-12-27

**Decided by the human, 2026-12-27, in chat.** NSS was accepted on 19 of 20 seeds with 800 live points and 13 of 20 with 200, for 4.6 times the likelihood evaluations.

- Add `n_live_800_mcmc_steps_50` (`n_live` 800, `num_mcmc_steps` 50) to the registry in `scripts/misc/searches/_runner.py`.
- Use it for NSS when the next wave is written. Do not edit `SETTINGS` in `_wave2.py`: those rows were run at 200.
- Set the timeout from its own probe. A run takes several times longer than at 200.

Evidence: PyAutoLabs/autofit_inference#27, `wiki/research/adaptation_nss_settings_blend.md`.

Source: cloud Adaptation shift, 2026-12-27.
