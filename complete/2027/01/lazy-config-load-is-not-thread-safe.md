- completed: 2027-01-01
- library-pr: https://github.com/PyAutoLabs/PyAutoNerves/pull/235
- pending-release: PyAutoNerves@https://github.com/PyAutoLabs/PyAutoNerves/pull/235

Fixed from chat, no issue. Merged on the human's command ("Prm and merge once CI is green"). No independent review.

- **What changed:** what `Config` loads is kept with the list of configs it came from, and is added only once it is complete. Four threads on a fresh `Config`: 600 of 600 reads right, before 302 (started together) and 587 (spread over 20 ms).
- **No lock, on purpose:** a forked search worker could inherit a held one and hang.
- **Looked at:** `prior_config` had the same pattern and is done the same way. The caches of `RecursiveConfig` and `parse_cache` are assigned complete, so they needed nothing.
- **Not covered:** two threads which call `push` at the same time can still lose one of the two paths.

## Original prompt

# Config loaded by two threads at once: KeyError, or the default in place of the user's value

Type: bug
Target: autonerves
Repos:
- PyAutoNerves
Difficulty: small
Autonomy: supervised
Priority: high
Status: draft
Consequence: judge
Witness: A test in which four threads read a fresh Config at the same time gets the user's value in every thread over 150 rounds; it fails on the present code.
Review-minutes: 6
Unattended: ready
Lane: any
Filed: 2026-12-31

Found by the Homeostasis shift 2026-12-31-pm2.

`autonerves/conf.py`, `Config.dict`: on the first read `self._dict` is set to an empty `DictWrapper` and filled afterwards. A second thread sees that it is not `None` and reads it half filled. The configs are applied in reverse order, library defaults first and the user's own last, so between the two a thread can get the library default although the user has set another value.

**Reproduced** on main (`ee51cbf`): four threads which read a fresh `Config` at the same time, 150 rounds.

| Start of the threads | right | `KeyError` | default in place of the user's value |
|---|---|---|---|
| together | 302 | 297 | not measured |
| spread over 20 ms | 587 | 5 | 8 |

Reproducer: a user config whose `general.yaml` has the opposite `hpc.hpc_mode` to PyAutoFit's, `c = Config(user, library)`, a `threading.Barrier(4)`, a random delay of up to 20 ms, then `c["general"]["hpc"]["hpc_mode"]` in each thread.

**Fix.** Fill a local `DictWrapper` and assign `self._dict` once at the end. The `configs` setter resets `_dict` to `None`, so a load which started before `push` must not overwrite the state after it: take a lock (an `RLock`, because loading may read the config again), or check that `_configs` is unchanged before the assignment. `prior_config` is assigned complete, but look at it, and at the `RecursiveConfig` caches below, too.

It matters where threads make the first read: a script which plots, fits or loads in a thread pool. Processes are not affected.
