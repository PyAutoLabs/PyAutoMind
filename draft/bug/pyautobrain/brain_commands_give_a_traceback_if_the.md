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
