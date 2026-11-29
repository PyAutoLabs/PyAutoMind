Evidence for draft/refactor/autogalaxy/pyautogalaxy_profiles_declare_each_profile_once.md

Taken 2026-11-29 at PyAutoGalaxy 800806ef, with editable installs of PyAutoFit,
PyAutoArray and PyAutoGalaxy main in one virtual environment (jax 0.12.1,
numpy 2.5.5, Python 3.12). Run the scripts from this folder.

The witnesses (run before and after every slice, on the same machine):

  identity_snapshot.py <out.json>
      For every public class in ag.lp, lp_linear, lp_operated, lp_linear_operated,
      lp_snr, lp_basis, mp, lmp, lmp_linear and ps: class path, constructor
      signature, MRO, the priors of a default af.Model, and the model identifier.
      Baseline: 184 names (181 distinct classes), 146 with an identifier. The 38
      without one have no prior config or need constructor arguments today.
      Diff the two JSON files; they must be identical.

  identity_baseline.json
      That snapshot at 800806ef, with module paths in the MRO shortened. Retake it
      at the commit the work starts from; main moves.

  numeric_snapshot.py write before.npz
  numeric_snapshot.py compare before.npz
      Image, convergence, deflections and potential of every class on a fixed
      irregular grid, on NumPy and on JAX. Baseline: 733 arrays from 165 classes;
      35 evaluations raise today (31 on JAX) and are recorded as absent. A re-run
      on unchanged code gives 0 for every quantity. The arrays are not committed:
      they depend on the platform's maths libraries.

The prototype of the constructor derivation (design part A):

  derive.py                  the helper, 88 lines
  prove_derive.py            rebuilds 91 existing classes from one declaration
                             each and compares them with the hand-written class
  prove_class_statement.py   the same through class-statement keywords and
                             __init_subclass__, with image and deflection checks

Result of prove_derive.py at 800806ef:
  rebuilt 91 classes (lp 15, lp_linear 23, lp_snr 13, mp 10, lmp 16, lmp_linear 14)
  identical class path 91/91, base classes 91/91, default priors 91/91
  identical identifier 72/72 (19 have no identifier before or after)
  identical signature 90/91    (lp_linear.ShapeletPolarSph takes phi)
  identical default instance 81/82   (lp_snr.ExponentialSph starts at intensity 0.1)

derive.py is a prototype to show the mechanism holds, not library code.
