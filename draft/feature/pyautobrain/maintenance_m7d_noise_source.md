# Maintenance M7d: a Brain `noise` source for CLI-noise findings

Type: feature
Target: pyautobrain
Repos:
- PyAutoBrain
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: draft
Filed: 2026-11-29
Epic: autonomous-orchestrators
Phase: 14
Consequence: judge
Witness: `batch maintain --dry-run --sources noise` lists `noise:` keys from the live board's `noise` block; a partial block files and clears nothing; no noise row reaches the generic monitoring adapter; the new tests fail on base
Review-minutes: 15
Lane: local-dev
Unattended: ready
Blocked-by: draft/feature/pyautoheart/maintenance_m7c_noise_board_block.md (the board block); also after M4 in the PyAutoBrain queue (one Brain slice at a time)

Build slice M7d of the CLI-noise plan, PyAutoHeart#380 (approved by the human 2026-11-29). Read "Slice M7d" there first.

## What

- `agents/conductors/batch/_maintain.py`: `noise` joins `SOURCES` after `timing`. `noise_findings(board)` makes one finding per key: tier `judge` (decision 5), lane `local-dev`, paths from the module. The read is `partial` when `coverage.repos_missing` is non-empty. The `noise` family joins `EXCLUDED_FAMILIES`, because an unknown monitoring family would otherwise be filed as a generic judge finding.
- `_maintain_write.RECHECK["noise"]`, plus `NOISE_WITNESS` / `NOISE_ACTION`: fix the call site, or filter with a reason; the Witness is the key absent from the next `main` run.
- `third_party` rows are filed too and counted on their own line in the brief (human choice 1, 2026-11-29).
- The `cli_noise_clean` skill reads the board block instead of `/tmp/cli_noise_baseline.txt`.

## Not in this slice

- Hygiene ledger changes (`noise` stays count-only there).
