# A finished fit reloaded from the database may have the wrong width

Type: bug
Target: autofit
Repos:
- PyAutoFit
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Witness: a finished fit with a database, run again, gives the errors of the first run for each parameter.
Review-minutes: 5
Unattended: ready
Lane: any
Filed: 2027-01-01

Reported by a reviewer and not yet reproduced by anyone else: a finished fit with a database keeps 2 samples by default, and reloading one with a `TruncatedGaussianPrior` gave a width of 0.044 instead of 0.141. Seen in an EP run with a database, which is refused since the branch of `ep_with_a_database_fails_on_the_prior_id.md`.

- Reproduce it first with a single fit and the default config. Find out which results use the samples of a reloaded fit (errors, `model_absolute`, prior passing).
- Decide whether to keep more samples, or to say in the result that they are not the full set.

Source: independent review, cloud session 2027-01-01.
