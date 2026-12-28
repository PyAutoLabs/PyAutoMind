- completed: 2026-12-28
- pr: https://github.com/PyAutoLabs/PyAutoBrain/pull/974
- shift-issue: https://github.com/PyAutoLabs/PyAutoMind/issues/670

Cloud Growth shift of 2026-12-27. Merged on the human's command in chat ("Prm all").

- **What changed:** intake works from a root without a PyAutoMind if `--mind` or `PYAUTO_MIND` names one. With none, or two and none named, it gives a one-line error and exit code 4.
- **Not fixed:** `feature`, `bug`, `batch` and `refactor` still give a traceback there.

## Original prompt

# Intake crashes if the workspace root has no PyAutoMind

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
Filed: 2026-12-27
Consequence: notify
Witness: `_intake.py --mind <path> census` works from a root without a PyAutoMind checkout, and a root with none and no `--mind` gives a one-line error instead of a traceback.
Review-minutes: 0
Unattended: ready
Lane: any

Intake reads PyAutoMind's `repos.yaml` from the workspace root when it is imported, before it looks at `--mind` or `PYAUTO_MIND`.

Reproduced on 2026-12-27: with `PYAUTO_ROOT` set to an empty folder, `_intake.py --mind <a real PyAutoMind> census` stops with `FileNotFoundError: .../PyAutoMind/repos.yaml`.

PyAutoBrain#973 fixed the related crash for memory citations. By reading, two PyAutoMind checkouts under one root would stop the import too.

Source: follow-up of the cloud Growth shift of 2026-12-27 (PyAutoMind#669).

<!-- formalised by the Intake (Conception) Agent on 2026-12-27 from file:/tmp/claude-0/s/169261710173/scratchpad/file/intake_crashes_when_the_root_has_no_pyautomind.md -->
