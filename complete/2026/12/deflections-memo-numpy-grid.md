## deflections-memo-numpy-grid
- issue: https://github.com/PyAutoLabs/PyAutoGalaxy/issues/866
- completed: 2026-12-16
- library-pr: https://github.com/PyAutoLabs/PyAutoGalaxy/pull/868
- pending-release: PyAutoGalaxy@https://github.com/PyAutoLabs/PyAutoGalaxy/pull/868
- summary: |
    Merged 68470ab4 on the human's /prm; CI was green. `Galaxy`, `Galaxies`, `Basis` and `MassSheetFrame` crashed with `xp=jnp` on a NumPy grid when the result was not already in the deflections memo. The JAX fold in `deflections_memo.py` evaluated on the grid's NumPy twin, which is None for a grid that is already NumPy; it now uses the grid itself.
    Present since 4550cc85 (2026-09-03), so released versions have it until the next release.
    Trap: a serial test run hid it, because the NumPy tests ran first and filled the memo. A JAX test of memoised code must start from an empty memo.
    Full suite on 4473d79f: 3131 passed, serially and with `-n 4`. Targeted workspace smoke: 5 of 5.

## Original prompt

# Galaxy deflections crash in JAX when the grid is an ordinary NumPy grid

Type: bug
Target: PyAutoGalaxy
Repos:
- PyAutoGalaxy
Difficulty: small
Autonomy: supervised
Priority: high
Status: formalised
Consequence: judge
Witness: in a fresh process `Galaxy`, `Galaxies`, `Basis` and `MassSheetFrame` return deflections for a NumPy-backed `Grid2D` and `Grid2DIrregular` with `xp=jax.numpy`, equal to the result with the memo disabled to 1e-12; `test_centre_behaviour.py` and the full suite pass with and without `-n 4`.
Lane: local-dev
Filed: 2026-12-16
Issued: 2026-12-16
Issue: https://github.com/PyAutoLabs/PyAutoGalaxy/issues/866

## Request

Verbatim from the session that found it, 2026-12-16:

> Find and fix why two PyAutoGalaxy tests fail on main only when the suite runs in parallel. Use the normal start_dev bug route in `~/Code/PyAutoLabs/AGENTS.md`: Mind prompt, claim check, plan, wait for the human's approval, then a task worktree. Do not edit the shared checkout directly.
>
> Tests, in `test_autogalaxy/profiles/mass/test_centre_behaviour.py`:
> - `test__deflections_finite_at_centre__jax[MassSheetFrame]`
> - `test__deflections_finite_and_nonzero_at_small_radii__jax[MassSheetFrame]`
>
> Evidence on main at `4473d79f`: `python -m pytest test_autogalaxy/profiles/mass/test_centre_behaviour.py -n 4` gives 2 failed, 448 passed. The same file without `-n` gives 450 passed. Which of the two fails can vary in the full suite.
>
> The error is `AttributeError: 'NoneType' object has no attribute 'array'` in `transformed_to_reference_frame_grid_from` (`autogalaxy/profiles/geometry_profiles.py`, near line 535): an `Isothermal` is called with `grid=None` and `xp=numpy` inside a JAX test.
>
> Work out whether this is only a test-ordering problem or a real library bug which a user could hit when `MassSheetFrame` is the first profile used with JAX in a process. Running each test alone in a fresh process should tell you. Fix the cause, not the test order.
>
> Done means: the file passes with and without `-n 4`, a test covers the cause, the full suite passes both ways, and a PR is open for the human to merge.

## Diagnosis

A real library bug. Both tests fail when run alone in a fresh process.

`deflections_memo._grid_fingerprint_and_twin` returns `twin=None` for a NumPy-backed grid, meaning the grid is its own twin. The JAX fold at the end of `deflections_memo.deflections_yx_2d_from` then calls `profile_np.deflections_yx_2d_from(grid=twin, xp=np)` without handling that case, so the profile gets `grid=None`.

It needs `xp=jax.numpy`, a NumPy-backed grid, and a profile with no traced geometry that is not in the memo yet. `MassSheetFrame` is not required: `Galaxy`, `Galaxies` and `Basis` fail the same way on `Grid2D.uniform` and `Grid2DIrregular`. A mass profile called directly does not use the memo and is unaffected. The fold dates from 2026-09-03 (`4550cc85`, PyAutoGalaxy#604).

A serial run hides it because the NumPy tests run first and store the same key in the memo, so the JAX call is a hit. With `-n` the JAX test can be the first one in its worker.

## Fix

In the fold, evaluate on the grid itself when `twin` is None. `_grid_fingerprint_and_twin` keeps returning None, because storing the grid in its cache would defeat the weakref.
