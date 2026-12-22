# Data reduction phase 9b, slice 6 step 1: optional autonerves extra and the released-code rule

Merged 2026-12-22 on the human's command: PyAutoNerves#229, PyAutoReduce#162, PyAutoBrain#919. Issue: PyAutoReduce#161. Not released yet when this was written.

## What shipped
- `pyautoreduce[workspace]` installs `autonerves`. `import autoreduce` runs the workspace version check when it is there, and skips it when it is not.
- The check's upgrade advice names `pyautoreduce` for autoreduce_workspace.
- A maturity bar passes only on released code (`docs/maturity/README.md`, Brain's reduction_pipeline skill). No status changed.

## Rulings
- D4 amended: an optional extra, because `autonerves` installs JAX.
- D1 tightened from "code on main" to "released code".

## Traps
- `autonerves` derived the package name from the workspace's name, which for reduction is an unrelated PyPI project. autoarray runs the same check, so the workspace must not set a floor until the fix is released.
- The error's `git checkout <version>` advice does not work for autoreduce_workspace, which has no release tags. No released version can trigger it with a floor of 2026.12.22.1.

## Original prompt

# Data reduction phase 9b, slice 6: optional autonerves extra and the released-code rule

Type: feature
Target: PyAutoReduce
Repos:
- PyAutoNerves
- PyAutoReduce
- PyAutoBrain
Themes:
- reduce
Difficulty: small
Autonomy: supervised
Priority: normal
Status: formalised
Epic: data-reduction
Phase: 9b
Issue: https://github.com/PyAutoLabs/PyAutoReduce/issues/161

Slice 6, step 1, of `draft/release/pyautoreduce/data_reduction_p9b_ecosystem_induction.md`. Human rulings 2026-12-22: `autonerves` is an optional extra (amends D4), and a bar passes only on released code (tightens D1).

Step 2, after the next release: a version floor in autoreduce_workspace, the extra in DNA's page and Heart's install check, then close the epic.
