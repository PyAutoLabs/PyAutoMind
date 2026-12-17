# EP log evidence is right with three or more messages and damped updates

- issue: https://github.com/PyAutoLabs/PyAutoFit/issues/1864
- completed: 2026-12-17
- library-pr: https://github.com/PyAutoLabs/PyAutoFit/pull/1865
- pending-release: PyAutoFit@https://github.com/PyAutoLabs/PyAutoFit/pull/1865

`EPMeanField.log_evidence` was wrong wherever three or more messages met at a variable (any parameter shared by
two or more datasets) and wherever updates were damped. Each update now stores the log scale of the message it
keeps, and the evidence sums those scales and the per-variable terms.

- **Witness held:** 2, 3 and 4 Gaussian sites match the exact evidence after one sweep, and damped (delta 0.5) at
  convergence. A two-dataset toy with a shared UniformPrior and real Nautilus searches gives -7.647 and -7.649 at
  1000 live points, exact -7.653; at 150 live points it is 0.04 to 0.15 low.
- **Behaviour change:** `log_norm` on a factor's stored mean field, and `EPMeanField.factor_evidence`, hold the
  message's log scale, not the evidence of the factor's fit. Evidences from earlier EP runs are not comparable.
- **Not covered:** plate-subset EP drops `log_norm` when it rebuilds the full message; searches with no evidence
  estimate (MCMC, maximum likelihood) still contribute 0.

## Original prompt

# EP log evidence is wrong when three or more messages meet at a variable, or updates are damped

Type: bug
Target: PyAutoFit
Repos:
- PyAutoFit
Themes:
- graphical-ep
- evidence
Difficulty: medium
Autonomy: supervised
Priority: high
Status: draft
Filed: 2026-12-17
Issued: 2026-12-17
Consequence: judge
Witness: with exactly updated 1-D Gaussian factors, `EPMeanField.log_evidence` equals the quadrature evidence for 2, 3 and 4 sites, undamped after one sweep and damped (delta 0.5) at convergence. On main 0bb8ebc4f 3 sites give 1.0346 against -1.7175, and 2 damped sites give 1.0155 against -1.0155.
Review-minutes: 20
Unattended: no
Lane: any

## Request (verbatim, 2026-12-17)

"Do this task here: “Fix EP log evidence for shared parameters”"

## What happens

Found while fixing PyAutoFit#1861. Posterior means and widths are unaffected; only the evidence is wrong.

| Case (exact updates) | main | exact |
|---|---|---|
| 2 sites | -1.0155 | -1.0155 |
| 3 sites | 1.0346 | -1.7175 |
| 4 sites | 4.1386 | -2.3183 |
| 2 sites, delta 0.5 | 1.0155 | -1.0155 |
| 3 sites, Laplace | 1.0346 | -1.7175 |
| truncated prior + 2 likelihoods | 1.5684 | -2.6914 |

A shared parameter in a `FactorGraphModel` has its prior plus one message per dataset, so any fit of two or
more datasets is affected.

## Causes

1. README section 5 Eq. 14 divides the factor evidence by the variable evidence as if the cavity were the
   unnormalised product of messages. Every optimiser uses the normalised cavity. They agree only for two sites.
2. The factor evidence is stored at its update, then combined with messages that have changed since.
3. Damped updates store `delta * evidence`: `MeanField.__mul__` drops `log_norm`.
4. `MeanField.update_invalid` passes `log_norm` positionally into `plates`, so a partly rejected update records 0.
5. `exact_fit` by `calc_exact_update` records no evidence.

## Fix, prototyped 2026-12-17

At each update store the log scale of the site, `log s = log Z_hat - sum_i log int q_a,i * cavity_i`, using the
message kept after damping or rejection. Then `log Z = sum_a log s_a + sum_i log Z_i`. This reproduces every exact
value above (truncated: -2.6933, where EP is itself approximate).

## Not included

- Plate-subset (stochastic) EP drops `log_norm` when it rebuilds the full message.
- Searches with no evidence estimate (MCMC, MLE) still contribute 0, so the total is not an evidence.
