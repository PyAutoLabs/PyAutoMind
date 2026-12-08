## Summary
The prior config overrides in autolens_assistant, autogalaxy_assistant, autocti_assistant and euclid_strong_lens_modeling_pipeline no longer free the cosmology and redshift arguments of mass profiles. 78 `redshift_object`, `redshift_source`, `H0` and `Om0` blocks are now `type: Constant`, with the value of the matching library default from PyAutoGalaxy#841. This finishes the scope left over from `complete/2026/12/workspace-prior-constant-redshift.md`.

## Changed
- autolens_assistant (7 YAMLs), autogalaxy_assistant (6), autocti_assistant (7), euclid_strong_lens_modeling_pipeline (6). Only the key blocks changed.

## Verification
- In each repo, no YAML prior for these keys is free, and `af.Model` of every NFW-MCR, gNFW and SMBH profile has no free redshift or cosmology prior.
- Euclid pipeline unit tests: 551 passed. The scoped Heart dev-ship gate was GREEN, and CI was green on all four PRs.
- The euclid pipeline was claimed by witt-wynne-b-norm-sky-pa (PR #147, which touches no config/priors). It ran alongside under a conflict-override, which was removed at close.

## Original prompt

# Make redshift/H0/Om0 priors Constant in the assistant and Euclid pipeline prior configs

Type: bug
Target: autolens_assistant
Difficulty: small
Autonomy: supervised
Priority: normal
Status: formalised
Issued: 2026-12-08
Lane: any

Remainder of `complete/2026/12/workspace-prior-constant-redshift.md`. That task made the
`redshift_object`, `redshift_source`, `H0` and `Om0` blocks in six workspace and tutorial
repos' `config/priors` `type: Constant`, matching PyAutoGalaxy#841's library defaults.
The same free (non-Constant) overrides still exist in:

- autolens_assistant
- autogalaxy_assistant
- autocti_assistant
- euclid_strong_lens_modeling_pipeline (claimed by `witt-wynne-b-norm-sky-pa` on 2026-12-08;
  check the claim before starting)

Each one turns the cosmology and redshift arguments of NFW-MCR, gNFW, SMBH and dPIE mass
profiles back into free parameters. In a JAX fit, a free H0 fails with
`TracerArrayConversionError`. Fix: rewrite only those key blocks to `type: Constant` with the
library default value, keeping each file's line endings. Verify with `af.Model` under each
repo's config that no redshift, H0 or Om0 prior is free.
