- issue: https://github.com/PyAutoLabs/PyAutoBrain/issues/788
- completed: 2026-11-30
- library-pr: https://github.com/PyAutoLabs/PyAutoBrain/pull/789
- summary: `bin/pull_all_main.sh` only acted on `$PYAUTO_ROOT/*/.git`, so on the developer box (repos under organs/, galaxy/, lens/, ...) it found almost nothing. It now iterates `agents/_repo_paths.py list --declared` (new: body-map repos that are checked out, manifest order; every checkout plus a stderr warning when repos.yaml is absent), keeps its safety behaviour (dataset/ noise discarded, dirty repos skipped, main/master, --ff-only, never reset or clean) and ends with skipped / failed / not-in-the-body-map lines. `bin/_repo_paths.sh` gains `pyauto_repo_list_declared`. Merged as 6b96aacb.
- witness: tests/test_repo_paths.py 24 passed (3 new: same declared set flat and grouped; undeclared and missing checkouts left out; no manifest falls back with a warning); full Brain suite 3247 passed, 1 skipped; end-to-end on throwaway flat and grouped workspaces (behind repo fast-forwarded, dirty repo skipped, undeclared scratch clone left on its feature branch); real laptop run visited 51/51 body-map repos, skipped the dirty shared PyAutoMind, reported .github, lens/COWLS_COSMOS_Web_Lens_Survey and tmp/pyautofit-budget-cleanup as left alone. Heart GREEN; CI pytest 3.12 and 3.13 green.
- traps: the shared Mind checkout is often dirty, so the script skips it; pull it by hand once it is clean.

## Original prompt

# pull_all_main.sh misses repos nested in family folders

Type: bug
Target: PyAutoBrain
Repos:
- PyAutoBrain
Priority: normal
Consequence: glance
Witness: on the developer laptop (nested layout), `bin/pull_all_main.sh` visits every repo named in PyAutoMind/repos.yaml and names the discovered checkouts outside it that it left alone; `tests/test_repo_paths.py` shows `list --declared` gives the same set on a flat and a family layout, leaves out checkouts not in the manifest, and falls back to every discovered checkout when there is no manifest.
Lane: any
Issued: 2026-11-30
Issue: https://github.com/PyAutoLabs/PyAutoBrain/issues/788

## Request (human, 2026-11-30)

"Do this task here: “Make pull_all_main.sh find nested repos”", the task flagged earlier in the same session:

In PyAutoBrain (~/Code/PyAutoLabs/organs/PyAutoBrain), `bin/pull_all_main.sh` loops over `"$PYAUTO_ROOT"/*/` and only acts on directories that contain `.git` directly. On the developer laptop PYAUTO_ROOT is ~/Code/PyAutoLabs and the repos are nested one level down (organs/PyAutoMind, galaxy/PyAutoGalaxy, lens/PyAutoLens, fit/, array/, cti/, reduce/), so the script finds almost nothing (only pyautolabs.github.io at the top level). On 2026-11-30 a session had to hand-roll the same loop over `*/*/.git`. Fix the script so it covers both the flat layout (remote sessions, repos directly under the root) and the nested layout (repos one level down), without descending into ~/Code/PyAutoLabs/tmp or scratch clones. Keep its existing safety behaviour: skip repos with tracked modifications (the shared PyAutoMind checkout often has some), never reset or clean, ff-only pulls.

## Approved plan (2026-11-30)

1. Add a `--declared` option to `agents/_repo_paths.py list`: print only the repos named in Mind's `repos.yaml` that are checked out, located with `repo_path`. With no readable `repos.yaml`, fall back to every discovered checkout and say so on stderr.
2. `pull_all_main.sh` iterates that list instead of `*/`. Safety unchanged: discard regenerated `dataset/` noise, skip a repo with real tracked changes, check out main or master, `--ff-only`, never reset or clean.
3. End with a summary naming the discovered checkouts left alone (not in the body map: today `.github`, `COWLS_COSMOS_Web_Lens_Survey`, `tmp/pyautofit-budget-cleanup`) and the repos skipped as dirty.
4. Tests in `tests/test_repo_paths.py`; a real run on the laptop.

Body-map only, because the script checks out main in every clean repo: applied to every discovered checkout it would switch the `tmp/` scratch clone off its feature branch.
