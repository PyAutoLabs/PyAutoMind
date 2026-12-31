# sizing and merge-mode give one line without a PyAutoMind

Shipped 2026-12-31, merged on the human's `/prm`. From the cloud shift 2026-12-30-pm; reviewed independently until no blockers remained. PyAutoLabs/PyAutoBrain#984. No issue.

`feature`, `bug`, `batch`, `refactor` and `intake --mind` were already right on main. `sizing` and `merge-mode`, which the prompt does not name, still gave a traceback. They now give one line and exit 4, also when the workspace holds two PyAutoMinds.

## Original prompt

# Brain commands give a traceback if the workspace has no PyAutoMind

Type: bug
Target: PyAutoBrain
Repos:
- PyAutoBrain
Themes:
- intake
Difficulty: small
Autonomy: safe
Priority: low
Status: formalised
Consequence: notify
Witness: `feature`, `bug`, `batch` and `refactor` from a workspace without a PyAutoMind give a one-line error, and `pyauto-brain intake --mind <path>` works.
Review-minutes: 3
Unattended: ready
Lane: any

PyAutoBrain#974 gave intake a one-line error for a workspace root without a PyAutoMind. The commands `feature`, `bug`, `batch` and `refactor` still give a traceback there.

Also, `pyauto-brain intake` does not accept `--mind`, although `_intake.py` does. `PYAUTO_MIND` works.

Source: cloud Growth shift of 2026-12-27 (PyAutoMind#670).

<!-- formalised by the Intake (Conception) Agent on 2026-12-28 from file:/tmp/claude-0/s/430080212897/scratchpad/file2/brain_tracebacks.md -->
