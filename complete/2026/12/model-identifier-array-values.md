## model-identifier-array-values
- completed: 2026-12-24
- library-pr: https://github.com/PyAutoLabs/PyAutoFit/pull/1895 (merged df246c5f50)
- approved: cloud Growth run of 12 bugs, launched by the human 2026-12-24; merged on the human's message "merge the green PRs in the right order"
- review: by the orchestrating session, not a separate review agent; CI green. Before merging, the 15 PRs of the run were merged together and all four library suites run: PyAutoArray, PyAutoGalaxy (3791) and PyAutoLens (1657) passed with no failure; PyAutoFit had only the 18 failures main has in that container. The merged mains equal the tested trees.
- pending-release: PyAutoFit@https://github.com/PyAutoLabs/PyAutoFit/pull/1895
- summary: The model identifier hashes JAX arrays and NumPy scalars by value, like the equal Python value. Before, different values could share an output folder. **Output folders move** for fits whose model or search settings hold JAX arrays, NumPy scalars other than float64/str, or int/float32/bool arrays: they run again. Release note needed. Checks: 22 new tests fail on main and pass here; full suite 4761 passed, with the same 18 container-only failures as main.

## Original prompt

# Model identifier ignores the value of JAX arrays and some NumPy scalars

Type: bug
Target: PyAutoFit
Repos:
- PyAutoFit
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: draft
Consequence: judge

Found 2026-11-18 by the shift worker for PyAutoFit#1784 (0-d NumPy array crash) and its review and adversary legs. `autofit/mapper/identifier.py` `Identifier._add_value_to_hash_list` hashes values that a model instance carries, and several of them hash without their value:

- A JAX array of any shape has a `__dict__`, so it takes the object branch. It hashes as `['ArrayImpl']`, so `jnp.array(0.5)`, `jnp.array(3.0)` and `jnp.array([1., 2.])` all give the same identifier.
- `np.float32`, `np.int64` and `np.bool_` scalars are neither float/int/bool nor Iterable, so they are left out of the hash.

Two models that differ only in such a value therefore share an output folder, and the second fit loads the first one's result. Fixing it changes the identifiers of existing models that hold these values, which moves their output folders and re-runs those fits. That is why it is a separate, `judge` task and was not part of #1784.

Fix: decide whether to accept the identifier change (and how to announce it), then hash JAX arrays and NumPy scalars by value (`np.asarray(value).tolist()` / `.item()`), with unit tests.
