# Heart: the JAX compile cache of CI misses on another CPU, and the slow-test list counts it

Type: maintenance
Target: pyautoheart
Repos:
- PyAutoHeart
Difficulty: medium
Autonomy: supervised
Priority: high
Status: draft
Consequence: judge
Witness: Two consecutive main runs of one leg on the same CPU features restore a cache with new entries near zero, and a leg which ran cold is marked cold on the board and does not enter the slow-test medians.
Review-minutes: 8
Unattended: ready
Lane: any
Filed: 2026-12-31

Found by the Homeostasis shift 2026-12-31-pm2.

**Cause, proven.** JAX puts the CPU name and its feature list into every key of its persistent cache (`jax/_src/cache_key.py:_hash_accelerator_config`, the topology fingerprint). On one machine `XLA_FLAGS=--xla_cpu_max_isa=AVX2` changed the fingerprint and every entry missed. The CI key in `.github/workflows/lib-tests.yml` (about line 160) names the OS, Python, jaxlib and an epoch, not the CPU. So a job on another runner type restores a cache it cannot use.

**Seen.** One PyAutoGalaxy 3.13 job wrote 9,910 new entries where the job before wrote 67, and two tests were put on the board as 3 to 4 times slower. They take 2 to 5 s with a filled cache and 6 to 19 s with an empty one; the library had not changed. PyAutoLens's slowest tests cost 2 to 4 times the CPU with an empty cache.

**Not proven.** That the runner's CPU differed in those jobs: the logs do not record it. Record it first (CPU name plus a hash of the feature list), then fix.

**Do.**
1. Log the CPU fingerprint in each leg, and put it in the restore and save keys of the JAX cache (check the numba cache for the same fault). Watch the 10 GB cache limit: more keys mean more entries.
2. `entries_before` and `entries_after` are already recorded (about lines 469-470). Use them to mark a leg as cold, and keep cold legs out of the slow-test and regression medians.
3. Read the slow-test list again afterwards; many of its roughly 60 entries may go.

**Two more false alarms of the same board.**
- `import autoarray` was listed at 1.58 s against 0.56 s. The `lib-tests.yml` import step takes one wall-clock sample; 9 recent main runs range from 0.40 to 1.58 s, and the slow commit loads the same 532 modules as the one before. Take the best of several samples, or CPU time.
- `heart/pytest_cli_noise.py` counts a warning which a test asserts with `caplog` as noise.
