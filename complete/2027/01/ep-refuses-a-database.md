- completed: 2027-01-01
- library-pr: https://github.com/PyAutoLabs/PyAutoFit/pull/1924
- pending-release: PyAutoFit@https://github.com/PyAutoLabs/PyAutoFit/pull/1924

Merged on the human's `/prm`. Reviewed by a separate agent, whose finding about the stated reason was fixed.

- **What changed:** EP refuses a database at the start if a factor is fitted by a search, and says to use an output folder, whose finished searches can be added to a database afterwards. `LaplaceOptimiser` with a database worked and still does.
- **Why not support:** with only the `id_` lookup corrected, factor searches whose models have the same identifier share one row. The median was 1.680 where the folder run gave 1.645, and the prior median (1.25) when run again.
- **Not done:** support of a database in EP. A finished database fit which keeps two samples has its own draft, `draft/bug/autofit/database_fit_reloaded_from_two_samples.md`.

## Original prompt

# EP with a database fails: a prior has no `id_`

Type: bug
Target: autofit
Repos:
- PyAutoFit
Difficulty: small
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Witness: a two-factor `FactorGraphModel.optimise` with `af.DatabasePaths(session, name="ep")` runs, and gives the posterior of the same run with an output folder.
Review-minutes: 5
Unattended: ready
Lane: any
Filed: 2026-12-31

`FactorGraphModel.optimise(search, paths=af.DatabasePaths(session, name="ep"))` stops with

    AttributeError: 'TransformedMessage' object has no attribute 'id_'

from `autofit/database/model/prior.py:104`, which reads each name of a prior's `__database_args__`; the attribute is `id`. Reproduced on 2026-12-31 with the two factors of `test_autofit/graphical/functionality/test_ep_output_identity.py` and a new sqlite database.

- Find out whether EP is meant to work with a database at all. If not, say so in an error at the start of `optimise`.
- If it is: when the data of a factor have changed, the error of `check_completed_fit` tells the user to delete an output folder, which has no effect on a database. That text must then differ.

Source: independent review of the completed-fit warning, cloud session 2026-12-31.

**Built on 2027-01-01, not merged:** branch `claude/quirky-mayer-ohrtpo` of PyAutoFit, PyAutoFit#1924. Do not start it again. EP now refuses a database at the start if a factor is fitted by a search, and says to use an output folder. Correcting `id_` alone is not enough: factor searches whose models have the same identifier (e.g. the same uniform priors) then share one row, which gave a median of 1.680 where the folder run gave 1.645, and the prior (1.25) when run again. `LaplaceOptimiser` with a database worked and still does. The witness above is for support of a database, which is not built.
