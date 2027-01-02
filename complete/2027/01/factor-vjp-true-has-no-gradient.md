- completed: 2027-01-02
- library-pr: https://github.com/PyAutoLabs/PyAutoFit/pull/1925
- pending-release: PyAutoFit@https://github.com/PyAutoLabs/PyAutoFit/pull/1925

Built by cloud shift 2027-01-01-pm, no issue. Reviewed by a separate agent. Merged on the human's command ("Yes to all fix and prm").

`Factor(vjp=True)` has a gradient again.

## Original prompt

# Factor(vjp=True) raises TypeError for its gradient

Type: bug
Target: autofit
Repos:
- PyAutoFit
Difficulty: small
Autonomy: supervised
Priority: low
Status: draft
Consequence: judge
Witness: Factor(..., vjp=True).func_gradient gives the gradient of the numerical default to 1e-6; the test fails on the present code.
Review-minutes: 4
Unattended: ready
Lane: any
Filed: 2026-12-31

Found by the Homeostasis shift 2026-12-31-pm2, in a triage of 68 tests which check nothing.

`autofit/graphical/factor_graphs/factor.py:295`, `_set_jacobians`: `if vjp or factor_vjp: self._factor_vjp = factor_vjp` replaces the default method with `None` when only `vjp=True` is given. `func_gradient` then raises `TypeError: 'NoneType' object is not callable`. **Reproduced** with `lambda x: (x**2).sum()`; without `vjp` the gradient is right.

Assign it only when `factor_vjp` is given. No caller in the library uses `vjp=True`. The test which would have shown it is commented out, `test_factor_graph.py:103`: bring it back.
