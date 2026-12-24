## twins-provenance-versions
- issue: https://github.com/PyAutoLabs/PyAutoLens/issues/859
- completed: 2026-12-24
- library-pr: https://github.com/PyAutoLabs/PyAutoLens/pull/983 (merged fff5074ee4)
- approved: cloud Growth run of 12 bugs, launched by the human 2026-12-24; merged on the human's message "merge the green PRs in the right order"
- review: by the orchestrating session, not a separate review agent; CI green. Before merging, the 15 PRs of the run were merged together and all four library suites run: PyAutoArray, PyAutoGalaxy (3791) and PyAutoLens (1657) passed with no failure; PyAutoFit had only the 18 failures main has in that container. The merged mains equal the tested trees.
- pending-release: PyAutoLens@https://github.com/PyAutoLabs/PyAutoLens/pull/983
- summary: Twin provenance records each library's real __version__, plus a library_sources block with the installed version, git commit and dirty flag. Old files still load. To check on RAL: git may refuse a shared checkout owned by another user, and the commit is then null.

## Original prompt

# LensTwin provenance records dev metadata, not the code's real version

Targets: @PyAutoLens
Type: bug
Filed: 2026-11-13
Issue: https://github.com/PyAutoLabs/PyAutoLens/issues/859
Consequence: judge
Lane: any

Verbatim user request (2026-11-13): "do all four" — item 3: "file the provenance bug" (autolens.twins records importlib.metadata versions: 9999.0.0.dev0 on the laptop, 1.0.dev0 / None on RAL, never the real 2026.8.17.1 + commit).

Plan and detail: see the issue. Filed only; not started.
