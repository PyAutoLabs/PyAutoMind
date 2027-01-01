# One colour-regularized model still cannot be factorized

Type: bug
Target: autoarray
Repos:
- PyAutoArray
Difficulty: small
Autonomy: supervised
Priority: low
Status: formalised
Consequence: judge
Witness: prior draw 122 returns the log likelihood which 32-digit arithmetic gives, or a written reason why it cannot, and the joint tests pass.
Review-minutes: 5
Unattended: ready
Lane: any
Filed: 2027-01-01

Of 256 prior draws of the colour-regularized joint likelihood 47 still raise after PyAutoLabs/PyAutoArray#814. In 46 one band cannot be solved alone either, which the human ruled to leave. **Draw 122 is the exception: each band can be solved alone and the joint solver still raises.** Why was not studied.

- It raises in the Cholesky factorization of `log_det_curvature_reg_matrix_term` in `autoarray/inversion/inversion/joint/coupled.py`.
- Without the colour term its log likelihood is -55159.07.
- The stiffness of its bands is 0.51 and 5.8e6, and its colour coefficient is 8.5e3.
- 32-digit arithmetic gives log det(F+H+C) = 36783.85321859899 and log det(H+C) = 36570.59183149192, so the model has a finite value.

To find the draw again, run the prior check of `multi_dataset/delaunay_joint_colour` (`--properties`) in autolens_profiling; draws are numbered from 0.

It is one model in 256 and far from any good fit, so this is low priority. Background: `complete/2027/01/colour-regularized-likelihood-rejects-a-third-of-its-prior.md`.
