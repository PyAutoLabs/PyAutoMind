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
