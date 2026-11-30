Merged PyAutoBrain#786 on 2026-11-30 (human `/prm`). This is build slice M7d, the last slice of the CLI-noise plan (PyAutoHeart#380); its issue was PyAutoBrain#784.

The maintenance orchestrator gains a `noise` source that reads Heart's advisory `performance.noise` board block (M7c). It files one `judge` finding per key, `noise:<repo>:<warncls>:<module>:<msg>`.
- **Paths:** a first-party module maps to its file. A file in another library is written `<Owner>/<path>`, with that repo listed under Repos:. For a third-party module, the evidence names the first test that triggered it.
- **Honest reads, per repo:** a repo is carried rather than closed (`read_carries` by `noise:<repo>:`) when it is missing, has more keys than the board shows, has legs missing, reports a plugin error, or was not read. Its drafts are never closed as fixed in those cases. A board from before M7c reads partial.
- `RECHECK["noise"]` closes only when the key is gone **and** the repo is fully covered. The board's `cleared_keys` skips keys that `read_carries` keeps.
- **Guard:** `cli_noise`/`noise` join `EXCLUDED_FAMILIES`, so a monitoring row is never filed as a generic finding.
- The brief gains a `### CLI noise` section with a third-party count.

Evidence:
- **Tests:** 18 new tests in `tests/test_maintain_noise.py`, all failing on base. Suite 3231 passed. CI 2/2 green at `e551e03`; merged as `d951bae`.
- **Live:** `batch maintain --dry-run --sources noise` on the live board files 10 `noise:PyAutoGalaxy` keys.
- **Review:** an independent Opus review found two issues, board close hints and cross-library paths. Both are fixed.

Still open:
- **Witness, live half:** other libraries' `cli_noise.json` uploads move them from `repos_missing` to read.

## Original prompt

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
Issued: 2026-11-30
Epic: autonomous-orchestrators
Phase: 14
Consequence: judge
Witness: `batch maintain --dry-run --sources noise` lists `noise:` keys from the live board's `noise` block; a partial block files and clears nothing; no noise row reaches the generic monitoring adapter; the new tests fail on base
Review-minutes: 15
Lane: local-dev
Unattended: ready

Build slice M7d of the CLI-noise plan, PyAutoHeart#380 (approved by the human 2026-11-29). Read "Slice M7d" there first.

## What

- `agents/conductors/batch/_maintain.py`: `noise` joins `SOURCES` after `timing`. `noise_findings(board)` makes one finding per key: tier `judge` (decision 5), lane `local-dev`, paths from the module. The read is `partial` when `coverage.repos_missing` is non-empty. The `noise` family joins `EXCLUDED_FAMILIES`, because an unknown monitoring family would otherwise be filed as a generic judge finding.
- `_maintain_write.RECHECK["noise"]`, plus `NOISE_WITNESS` / `NOISE_ACTION`: fix the call site, or filter with a reason; the Witness is the key absent from the next `main` run.
- `third_party` rows are filed too and counted on their own line in the brief (human choice 1, 2026-11-29).
- The `cli_noise_clean` skill reads the board block instead of `/tmp/cli_noise_baseline.txt`.

## Not in this slice

- Hygiene ledger changes (`noise` stays count-only there).
