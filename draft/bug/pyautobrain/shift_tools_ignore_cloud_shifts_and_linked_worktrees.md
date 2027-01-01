# Brain tools which do not know a cloud shift, or a worktree beside the checkouts

Type: bug
Target: pyautobrain
Repos:
- PyAutoBrain
Difficulty: small
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: glance
Witness: with a cloud shift open, `batch plan` proposes none of its tasks; with a linked worktree in a folder of the workspace root, `autonomic check` reports no repository as unreadable.
Review-minutes: 5
Unattended: ready
Lane: any
Filed: 2027-01-01

Start after PyAutoBrain#986 is merged, which touches the same files.

- `batch plan` ignores the tasks of an open cloud shift: on 2027-01-01 it proposed 10 of the 18 drafts that were being worked on. The dashboard holds them since #986.
- `agents/_repo_paths.py` raises "ambiguous checkouts" if a repository is found twice under the workspace root, and a linked worktree counts as a second checkout. A folder of worktrees inside the root made `autonomic check` report all 15 repositories as unreadable, and stops `_hygiene_config.py --detail`. A linked worktree has a `.git` file, not a folder.
- `autonomic check` reads `work-not-pushed` from tracking branches, which a shallow single-branch clone does not have for the branch of the shift. On 2027-01-01 it reported two pushed branches as unpushed. See whether #986 already covers this, and whether `state-not-pushed` has the same fault.

Source: cloud shift 2027-01-01-pm, its supervisor and PyAutoBrain#986.
