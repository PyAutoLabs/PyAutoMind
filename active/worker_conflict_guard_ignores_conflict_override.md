# The worker's claim guard ignores a human-approved conflict-override

Type: bug
Target: PyAutoBrain
Repos:
- PyAutoBrain
Difficulty: small
Autonomy: supervised
Priority: high
Status: draft
Filed: 2026-11-28
Issued: 2026-11-28
Epic: autonomous-orchestrators
Consequence: judge
Witness: a test that fails on the base commit: with an `active.md` claim whose `conflict-override:` (or `coordination:`) line names task T, `worktree_check_conflict T <repo>` in `bin/worktree.sh` exits 0 (with a line naming the override), while any task the line does not name still conflicts; the batch planner and the shell guard agree on the same fixture
Review-minutes: 10
Lane: any
Unattended: never

Found in trial maintenance shift 2026-11-28-pm (PyAutoMind#612; question Q46 on autolens_workspace#706). The human approved a `conflict-override:` on the `cluster-solver-grid-default` row naming three docstring tasks. The planner honoured it (`_orchestrator.coordinated_for`), and two of the three started. The `fluxes.py` worker parked before its first edit, because its own `worktree_check_conflict` (`bin/worktree.sh` `worktree_list_claimed`) reads `repos:` claims only and never reads `coordination:`/`conflict-override:` lines.

Fix: make the shell guard honour a `coordination:`/`conflict-override:` line that names the task, with the same matching rule as `coordinated_for` (task slug or prompt stem, `-` and `_` alike). One rule, two readers; test them together.
