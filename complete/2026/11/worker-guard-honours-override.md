Merged PyAutoBrain#752 (human /prm, 2026-11-28).

The worker's claim guard (`worktree_check_conflict`, `bin/worktree.sh`) now honours a human-approved `conflict-override:`/`coordination:` line, using the planner's own rule. Found in trial maintenance shift 2026-11-28-pm: Q46 parked despite the human's override.

- **One rule:** the claim parsing and `coordinated_for` moved byte for byte to a new `agents/conductors/batch/_claims.py`, which `_orchestrator` re-exports. The shell calls it through `python3 -I`.
- **Names:** the guard matches by the given name, the `--prompt <path>` stem, or the stem of the requester's own row `prompt:` line. Matching is whole token, with `-` and `_` alike. start_dev, start_library and start_workspace pass `--prompt`.
- **Fail-safe:** if the helper fails, the claim conflicts. A malformed call (no repo, or a bad or missing `--prompt`) exits 2, never "no conflict".
- **Scope:** an override frees every repo in the holder's `repos:` block, as the planner always did. This is now documented.

Real case reproduced as freed. 40 targeted tests; full suite 2899 passed. Independent Opus review over 3 rounds: one major fixed (the short slug never matched). Heart dev-ship GREEN.

## Original prompt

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
