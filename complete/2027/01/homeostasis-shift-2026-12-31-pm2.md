- completed: 2027-01-01
- library-pr: https://github.com/PyAutoLabs/PyAutoFit/pull/1922
- pending-release: PyAutoFit@https://github.com/PyAutoLabs/PyAutoFit/pull/1922
- library-pr: https://github.com/PyAutoLabs/PyAutoArray/pull/812
- pending-release: PyAutoArray@https://github.com/PyAutoLabs/PyAutoArray/pull/812
- library-pr: https://github.com/PyAutoLabs/PyAutoGalaxy/pull/940
- pending-release: PyAutoGalaxy@https://github.com/PyAutoLabs/PyAutoGalaxy/pull/940
- library-pr: https://github.com/PyAutoLabs/PyAutoLens/pull/1004
- pending-release: PyAutoLens@https://github.com/PyAutoLabs/PyAutoLens/pull/1004
- library-pr: https://github.com/PyAutoLabs/PyAutoCTI/pull/140
- library-pr: https://github.com/PyAutoLabs/PyAutoReduce/pull/167
- library-pr: https://github.com/PyAutoLabs/PyAutoHeart/pull/429
- workspace-pr: https://github.com/PyAutoLabs/autofit_workspace/pull/190
- workspace-pr: https://github.com/PyAutoLabs/autocti_workspace/pull/54

Cloud shift 2026-12-31-pm2 (`batches/2026-12-31-pm2.md`). Merged on the human's command in chat ("Prm and merge"). This records the pull requests which had no prompt. The others are in `workspace-prior-configs-drop-variant-duplicates`, `data-no-ellipse-config-and-prose-sweep` and `autolens-workspace-developer-stale-api-rot`. Each was reviewed by a separate agent, except the last commits of PyAutoGalaxy#940 and PyAutoHeart#429 (the human's answers of 2027-01-01).

- **PyAutoFit#1922:** `truncated_normal_moments` computes its quadrature table once, bit for bit the same. Slow tests repeat less work.
- **PyAutoArray#812:** no 0 / 0 in masked pixels; two slow test files are faster.
- **PyAutoGalaxy#940:** four test modules compile once. `lmp.Chameleon` and `ChameleonSph` default to `core_radius_1=0.02`, not 0.005, which gave negative light and mass. **A changed default.**
- **PyAutoLens#1004:** the point-solver tests compile fewer solves; the tests are still over 5 s.
- **PyAutoCTI#140:** tests no longer share output folders (`pytest -n 2` failed at random), and ten tests which checked nothing or depended on order now check something.
- **PyAutoReduce#167:** 38 repeated warnings are gone.
- **PyAutoHeart#429:** a check which cannot read says so, and is not counted as clean. It does not hold a release (the human, 2027-01-01: "1 OK"). A library on `main` with no upstream which is really behind now reads RED. Workspace Smoke has its own budget of 1800 s.
- **autofit_workspace#190, autocti_workspace#54:** missing config keys; a figure which lost 5 of 32 points and a quadrant grid which was half blank.
- **Found, not fixed:** the drafts filed on 2026-12-31 by this shift.
- **Not verified:** the speed-ups on CI, and the two changed workflow steps of PyAutoHeart on GitHub Actions.
