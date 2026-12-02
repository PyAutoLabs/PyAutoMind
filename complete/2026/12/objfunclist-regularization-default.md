- issue: https://github.com/PyAutoLabs/PyAutoGalaxy/issues/817
- completed: 2026-12-02
- library-pr: https://github.com/PyAutoLabs/PyAutoGalaxy/pull/818
- pending-release: PyAutoGalaxy@https://github.com/PyAutoLabs/PyAutoGalaxy/pull/818
- summary: `LightProfileLinearObjFuncList.__init__` declared `regularization=Optional[aa.reg.Regularization]` (`=` for `:`), so the default was a typing object, not None. Now `regularization: Optional[aa.reg.Regularization] = None`. The only library caller (`galaxy/to_inversion.py`) always passes it, so fits are unchanged; six tests that used the default now get None and pass. Follow-up from PyAutoGalaxy#815/#816.
- witness: new test__regularization__defaults_to_none; test_abstract.py 22 passed; identity golden regenerated — one line (that class's signature), identifier unchanged; full test_autogalaxy 2553 passed on 3.13; CI green.

## Original prompt

# LightProfileLinearObjFuncList: `regularization=Optional[...]` default should be `None`

Type: bug
Target: PyAutoGalaxy
Repos:
- PyAutoGalaxy
Difficulty: small
Autonomy: supervised
Priority: low
Status: formalised
Filed: 2026-12-02
Issued: 2026-12-02
Issue: https://github.com/PyAutoLabs/PyAutoGalaxy/issues/817
Consequence: judge
Review-minutes: 5
Unattended: no
Lane: any
Witness: the default of `regularization` is `None` (test); full test_autogalaxy passes; the identity golden diff is exactly the one signature line of lp_linear.LightProfileLinearObjFuncList.

## Original request (human, 2026-12-02)

> Do thise two quickly

(The follow-up from PyAutoGalaxy#815/#816.) `LightProfileLinearObjFuncList.__init__`
(`autogalaxy/profiles/light/linear/abstract.py`) declares `regularization=Optional[aa.reg.Regularization]`,
with `=` where `:` was meant, so the default is a typing object rather than `None`. The only library
caller (`autogalaxy/galaxy/to_inversion.py:333`) always passes `regularization=`; six tests in
`test_autogalaxy/profiles/light/linear/test_abstract.py` rely on the default. Fix to
`regularization: Optional[aa.reg.Regularization] = None` and regenerate the identity golden file.
