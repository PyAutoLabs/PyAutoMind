check_ledger: the witness for "PyAutoGalaxy profile tests: parametrise the per-variant tests"
==========================================================================================

Slice 0. Spec: PyAutoMind draft/refactor/autogalaxy/pyautogalaxy_profile_tests_parametrise_the_per_v.md
(sections "The witness" and "What must not change").

Environment (every run below)
-----------------------------
python 3.13.13, numpy 2.5.4, jax 0.12.0.1, pytest 9.2.0, venv ~/venv/PyAuto313
autogalaxy.__file__ = /home/jammy/Code/PyAutoLabs/galaxy/PyAutoGalaxy/autogalaxy/__init__.py
PyAutoGalaxy main c56da9aeea8d793a6a2b3679ae71c41ae0f6484a (clean, used read-only)
autoarray.__file__  = /home/jammy/Code/PyAutoLabs/array/PyAutoArray/autoarray/__init__.py (2026.8.17.1)

How to run
----------
  source ~/venv/PyAuto313/bin/activate
  cd /home/jammy/Code/PyAutoLabs/galaxy/PyAutoGalaxy
  MPLBACKEND=Agg NUMBA_CACHE_DIR=/tmp/numba_cache PYTHONPATH=<dir holding check_ledger.py> \
    CHECK_LEDGER_DIR=<ledger out dir> \
    python -m pytest test_autogalaxy/profiles -p check_ledger -o enable_assertion_pass_hook=true -q
  (--ledger-dir DIR works instead of CHECK_LEDGER_DIR; with neither, the plugin is inert.)

  python check_ledger.py compare BEFORE_DIR AFTER_DIR      # exit 0 = PASS, 1 = lost/loosened/failed tests

Before and after MUST be taken with the same check_ledger.py version (the plain-assert
normalisation changed during slice 0; ledgers from runs/v1/ are not comparable to baseline/).
run_full.sh LABEL plugin reproduces a full run (writes runs/LABEL.{log,xml} and LABEL/).

What each ledger records (all compared as SETS; multiset counts and the first node id kept for diagnosis)
--------------------------------------------------------------------------------------------------------
comparisons.json   one atom per compared ELEMENT:
   approx:  (approx, actual, expected, rel_eff, abs_eff, outcome)
            Recorded by patching _pytest.approx.ApproxScalar.__eq__ at class level. Every approx
            (scalar, numpy, sequence, mapping) bottoms out in ApproxScalar.__eq__ per element, so
            two scalar asserts and one array assert give the same atoms, and `from pytest import
            approx` is covered too. (pytest.approx itself is not replaced; the class patch records
            in __eq__ where actual is visible, which is what was asked for.) Tolerance is resolved
            as pytest applies it: rel_eff = rel, or 1e-6 if unset, or 0 if only abs was given;
            abs_eff = abs or 1e-12.
   numpy:   assert_allclose (rtol, atol, equal_nan), allclose / isclose (rtol, atol, equal_nan),
            assert_array_almost_equal (decimal), assert_array_equal / array_equal (no tolerance),
            arguments bound to the real signature so defaults apply; operands broadcast and split
            per element; outcome per element (isclose / ==) for the bool-returning functions.
            Only calls made from non-library code are recorded (caller frame outside numpy,
            autogalaxy, autoarray, autofit, autonerves, scipy, jax, _pytest), so library-internal
            np.allclose calls and assert_allclose's own internals are ignored.
   Values: autoarray -> .array, jax -> np.asarray, nested lists/tuples -> np.asarray; floats
   (actual AND expected) rounded to 12 significant digits, -0 == 0, complex as (re+imj).
   compare: an atom present before must be present after; if it is not, it is matched on
   (kind, actual, expected, outcome) and an after atom with every tolerance <= before
   (decimal >=) counts as "tightened (ok)", otherwise LOOSENED, and no match at all is LOST.

plain_asserts.json  the first line of pytest's explanation of every passing plain assert,
   normalised: memory addresses removed (incl. pytest-truncated "...7ef2d8>" tails), float
   literals rounded to 12 sig digits, whitespace collapsed, literal dict/list operands of ==/!=
   re-rendered key-sorted (dict order is hash-seed dependent: test_dict.py::test__to_dict).
   The plugin raises only the assertion verbosity to 2 (config.get_verbosity patched for
   VERBOSITY_ASSERTIONS) so operand reprs are not truncated to a head/tail, which was unstable.
   A first line with no comparison (bare True/False, `not False`) gets " | <producer>" appended
   from the first `where` line, e.g. "True | True = isinstance(<repr>, <class ...Isothermal>)",
   otherwise every isinstance/bool assert would collapse into one "True" atom.
   Asserts whose explanation contains an approx ("x ± tol" or "approx(") or a wrapped numpy
   function are EXCLUDED (already in comparisons.json): 1141 such passes in the baseline.
   Choice: regrouping exact plain asserts (e.g. two `assert a[i] == v` into one
   `assert (a == [..]).all()`) WILL show as lost, by design; plain asserts carry no element
   split. Keep plain asserts as they are or move them into approx/array_equal-style checks
   and justify any such loss in the PR.

calls.json  outermost calls only (a *_from called inside another wrapped *_from is not
   recorded) of 180 public *_from methods wrapped where they are defined on every autogalaxy
   class in the MRO of a class exported by ag.lp, lp_linear, lp_operated, lp_linear_operated,
   lp_snr, lp_basis, mp, lmp, lmp_linear, ps (native_from excluded: derivation keyword).
   Atom: (type(self) module.qualname, method, public instance __dict__, input fingerprint).
   Instance dict skips "_private" keys and keys shadowed by a class descriptor (cached
   properties), recursing into nested profiles (Basis). Inputs bound to the signature with
   defaults applied (explicit xp=np == default); grids/arrays -> type, shape and sha1 of the
   values rounded to 12 sig digits (+ over_sample_size). JAX tracers -> call skipped (counted).
   functools.wraps keeps __wrapped__, so inspect.unwrap, monkeypatch tests, jax.jit tests,
   deflections_memo and the `image_2d_from is` identity test in light/linear all still pass.

tests.json  per-test outcome and per-module collected/passed/skipped/failed counts.
meta.json   versions, files, wrapped-method count, unrecordable counts.

Baseline (baseline/ = run final1, PYTHONHASHSEED=1, unchanged main c56da9ae)
---------------------------------------------------------------------------
comparisons    19,807 atoms (multiset 45,470; 25,663 exact duplicates collapsed)
               approx 13,709 | array_equal 4,530 | allclose 1,091 | assert_allclose 414 |
               assert_array_almost_equal 61 | assert_array_equal 2
plain_asserts     437 atoms (multiset 1,931)
calls           4,668 atoms (multiset 5,372), 118 classes, 328 class/method pairs
tests          1,796 collected, 1,792 passed, 4 skipped
unrecordable   call_tracer_skipped 164 (calls under jax.jit/grad, by design);
               call_value_cKDTree 40 (a scipy cKDTree in an instance dict is recorded by type
               name only); no comparison or plain assert was unrecordable.

Controls (plugin as shipped here)
---------------------------------
1. Determinism. final1 (PYTHONHASHSEED=1) vs final2 (PYTHONHASHSEED=2): all four ledger files
   byte-identical; compare both ways: 0 lost, 0 loosened, 0 new (runs/compare_final*.txt).
   The first plugin version (runs/v1/) had 1 unstable plain atom (truncated dict repr in
   test_dict.py::test__to_dict); fixed by untruncated reprs + key-sorted literals, then rerun.
2. Non-interference. Per-test outcomes from junit XML: plain run (no plugin) 1792 passed /
   4 skipped; final1 and final2 1792/4; 0 tests change outcome (also 0 for v1 runs).
3. Negative control, on copies under negctl/ (never in the repo) of
   mass/total/test_isothermal.py, run with the installed autogalaxy and a stand-in conftest:
   base -> neg (deleted `assert deflections[0, 1] == pytest.approx(1.06214, 1e-4)`, deleted
   plain `assert received_xp == [spy_xp]`, loosened potential 1.23435 rel 1e-3 -> 1e-2):
      comparisons: LOST 1  ['approx','1.06214822166','1.06214','0.0001','1e-12','True']
                   LOOSENED 1 ['approx','1.23435838596','1.23435','0.001',...] -> ('0.01','1e-12')
      plain_asserts: LOST 1 (the received_xp check); calls: 0 lost. Exit 1.
   base -> neg2 (assert_allclose atol 1e-6 -> 1e-5): 8 LOOSENED (one per element), 0 lost. Exit 1.
   base -> regroup (sph config_1/config_2 merged into one parametrised test with one array
   approx each; exact duplicate ell_config_2 dropped): 0 lost, 0 loosened on all ledgers,
   tests 27 -> 26 shown per module. Exit 0.

Runtime
-------
plain 4:34 (pytest-reported), final plugin runs 5:38 and 5:57 (about +25-30%, mostly the
verbosity-2 assertion reprs). The first plugin version ran 3:59 / 3:53 (faster than the cold
plain run; laptop timing is noisy).

Limitations / judgement calls
-----------------------------
- Sets: deleting one copy of a check that exists elsewhere with the same atom is not seen
  (intended: exact duplicates may be dropped). Multiset counts are in the files if wanted.
- Values are compared to 12 significant digits. Near-zero residuals (e.g. 1.1e-16) and any
  change of evaluation path (one 2-point grid vs two 1-point grids, batch vs scalar) can move
  the last digits and show as lost; the call ledger shows whether the call itself changed.
- Changing assertion style (approx <-> assert_allclose <-> array_equal) changes the atom kind
  and shows as lost; keep the style or justify.
- Plain-assert atoms may contain qualnames of test-local objects (e.g.
  test_isothermal.test__...<locals>.SpyXp); renaming that test function changes the atom.
- Calls are recorded outermost-only and only when a wrapped method is entered first; calls
  made at import time (parametrize tables) are recorded under node id "<collection>".

Committed here (2026-11-30)
---------------------------
check_ledger.py, run_full.sh and this README, plus controls/ (the compare outputs and run summary
behind the control results above). The ledgers themselves (baseline/, about 6 MB of JSON) are NOT
committed: their values depend on the platform's maths libraries. Each slice takes its "before"
at its own start commit and its "after" on the branch, on the same machine, with this same
check_ledger.py, e.g.:

  GALAXY=<checkout at start commit> LEDGERS=<scratch dir> ./run_full.sh before plugin
  GALAXY=<slice worktree>           LEDGERS=<scratch dir> ./run_full.sh after plugin
  python check_ledger.py compare <scratch dir>/before <scratch dir>/after

The c56da9ae baseline is kept on the laptop at Science/scratch/profile_tests_parametrise/baseline_c56da9ae_v2/.

Version 2 (2026-11-30, after slice 1's first witness run)
--------------------------------------------------------
Three changes, LEDGER_VERSION = 2 (written to meta.json; compare refuses ledgers of different
versions, exit 2):
1. Fresh assertion rewriting. pytest caches rewritten test modules as .pyc keyed only on source
   mtime/size, not on enable_assertion_pass_hook, so a module last imported by a plain run never
   called pytest_assertion_pass. v1 ledgers were therefore incomplete in a checkout-dependent way
   (v2 records 34 more comparison passes and 1 more plain atom on the same code). With the ledger
   on, the plugin now reads and writes no rewritten .pyc.
2. The test checkout's rootdir is replaced by <ROOT> in plain atoms (the plot tests assert on
   absolute output paths, which differ between the canonical checkout and a task worktree).
3. time.time()-like values (10 integer digits plus decimals) become <epoch>, so the timing assert
   in mass/stellar/test_gaussian.py is stable.
Controls re-run with v2 at c56da9ae: two full runs (PYTHONHASHSEED 1 and 2), canonical checkout,
compare both ways 0 lost / 0 new on all ledgers; 1792 passed / 4 skipped (controls/v2/). The
negative control ran on v1; v2 changes only plain-assert normalisation and adds the version check.
Baseline atoms (v2): comparisons 19,807 (multiset 45,504), plain asserts 438 (1,938), calls 4,668 (5,372).
