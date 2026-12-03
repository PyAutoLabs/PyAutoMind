Task-bundle `activate.sh` no longer hardcodes its library list. `bin/worktree.sh` dropped `PYAUTO_LIBS` (which had missed PyAutoReduce, so `import autoreduce` in a PyAutoReduce worktree resolved to the canonical checkout through the venv's editable install). The bundle PYTHONPATH now lists every repos.yaml entry declaring a `package:`, in manifest order, by flat bundle name: `_repo_paths.py packages` / `pyauto_repo_packages` / `worktree_package_repos`, the same source the workspace-root `activate.sh` reads. Generation fails loudly when no package is declared.

Evidence: hermetic tests (7 fail on old main, pass after); Brain suite 3277 passed locally, CI green on 3.12 and 3.13; regenerated `noise-empirical-calibration` activate script resolved `autoreduce` to the worktree; tenant firewall clean.

Follow-ups not done: existing bundles keep their old `activate.sh` until regenerated; the `PyAutoBrain/bin/worktree.sh` FIREWALL_ALLOWLIST entry can drop the library names; bundle `activate.sh` lacks the root's `organs/PyAutoHeart` entry.

## Original prompt

# Task-bundle `activate.sh` leaves PyAutoReduce off PYTHONPATH, so worktree tests run main's autoreduce

Type: bug
Target: PyAutoBrain
Repos:
- PyAutoBrain
Difficulty: small
Autonomy: supervised
Priority: high
Status: active
Issued: 2026-12-03
Filed: 2026-12-03
Consequence: judge
Witness: a new hermetic test in `tests/test_worktree_activate.py` fails on today's main and passes after: a fixture repos.yaml declaring two packaged repos (one in a family directory, e.g. `fam/Lib: package: lib`) plus one unpackaged repo yields a bundle `activate.sh` whose PYTHONPATH lists `<bundle>/<Name>` for exactly the packaged repos, in manifest order; the existing suite still passes
Review-minutes: 10
Unattended: never
Lane: any

Source: human report from a Science session, 2026-12-03, after work in worktree `noise-empirical-calibration` (PyAutoReduce#85).

## What happened

`bin/worktree.sh` hardcodes `PYAUTO_LIBS=(PyAutoNerves PyAutoFit PyAutoArray PyAutoGalaxy PyAutoLens PyAutoCTI)`.
PyAutoReduce (repos.yaml: `category: library`, `path: reduce/PyAutoReduce`, `package: autoreduce`) is missing.
The generated `~/Code/PyAutoLabs-wt/<task>/activate.sh` therefore never puts `<task>/PyAutoReduce` on PYTHONPATH.
`~/venv/PyAuto313` has an editable install of pyautoreduce pointing at the main checkout, so
`python -c "import autoreduce; print(autoreduce.__file__)"` prints the main checkout's path from inside the worktree.
Tests and scripts in a PyAutoReduce worktree silently run main's code.

Checked 2026-12-03:
- The bundle is flat: `<task>/PyAutoReduce` is the worktree when claimed, and a symlink to `reduce/PyAutoReduce` otherwise.
- A PYTHONPATH entry beats the editable finder (it is appended to `sys.meta_path` after PathFinder): prepending a shadow `autoreduce` to PYTHONPATH wins.
- The root `activate.sh` already derives its import paths from repos.yaml `package:` via `agents/_repo_paths.py pythonpath`, and that list includes `reduce/PyAutoReduce`. `worktree.sh` is the drifted copy.
- PyAutoCTI was fixed the same way, by growing the hardcoded list plus the Mind firewall allowlist (cti-resurrection-phase3). That is the pattern that let this one slip.

## Fix

Derive the bundle's library list from repos.yaml `package:` entries (names, mapped to flat `<bundle>/<Name>` paths) instead of a hardcoded array, so every future library is picked up automatically and no satellite repo name stays in organ code.
