# Data reduction phase 9b, slice 6 step 2: workspace version floor, then close the epic

Type: release
Target: autoreduce_workspace
Repos:
- autoreduce_workspace
- PyAutoDNA
- PyAutoHeart
- PyAutoMind
Themes:
- reduce
Difficulty: small
Autonomy: supervised
Priority: normal
Status: formalised
Epic: data-reduction
Phase: 9b

Plan approved by the human 2026-12-22. Step 1 is `complete/2026/12/reduce-nerves-extra.md`.

## Start only when
A PyPI release of both `autonerves` and `pyautoreduce` contains PyAutoNerves#229 and PyAutoReduce#162. Check with `git tag --contains` on both merge commits. Before that, users would be told to install `autoreduce`, an unrelated project.

## Do
1. **autoreduce_workspace:** add `config/general.yaml` with `version.minimum_library_version: 2026.12.22.1` and `version.workspace_version_check: True`. Update `config/README.md`, which says no YAML is needed, and mention the `workspace` extra in `requirements.txt`. The check must pass on the new release and on a development install (a warning only).
2. **PyAutoDNA:** add the `workspace` extra to `decisions/reduction-stack-2026-12.md` and replace its "Open" section with the ruling. Heart does not poll PyAutoDNA: ask the human about STALE.
3. **PyAutoHeart:** add the `workspace` extra to `verify_install` check G. Check the claim on PyAutoHeart first.
4. **Close the epic:** start the ledger's status with COMPLETE and run `lifecycle.py epics --retire`.

## Not in scope
Read the Docs (deferred by the human), test_mode, Colab, notebooks.
