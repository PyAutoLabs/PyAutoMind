# Three limits of gradient searches with invalid models

Type: bug
Target: PyAutoFit
Repos:
- PyAutoFit
Themes:
- gradient
- samplers
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Witness: with one component of a pair fixed (`ell_comps_0 = 0.6`), MultiStart, BFGS and LBFGS end at a magnitude below 1; and cold and warm SMC agree on the log evidence of three uniform pairs to 0.1.
Review-minutes: 6
Unattended: ready
Lane: any

PyAutoLabs/PyAutoFit#1919 keeps gradient searches inside the balls that classes declare. Three cases are left:

1. **One component of the pair is fixed.** The other is neither clipped nor penalised. With `pair_0 = 0.6`, MultiStart ends at a magnitude of 1.16 and `result.instance` raises. The NumPy LBFGS ends at 1.56 with an infinite likelihood. The same holds for a class which has `__model_valid__` but declares no ball.
2. **SMC evidence.** Cold SMC leaves out the fraction of the prior which is valid, so its log evidence is too high by up to minus the log of that fraction (-4.20 cold, -4.79 warm, -4.78 exact for three uniform pairs). Dynesty does the same (-4.09). Decide what the evidence should mean, and make the searches agree.
3. **BFGS and LBFGS on NumPy** take a fit which raises another `FitException` for the best value, not the worst.

Source: review of PyAutoLabs/PyAutoFit#1919, cloud Growth shift of 2026-12-29.

<!-- formalised by the Intake (Conception) Agent on 2026-12-29 from file:/home/user/shift/mind/e.md -->
