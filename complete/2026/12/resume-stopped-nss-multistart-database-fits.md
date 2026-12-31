- completed: 2026-12-31
- library-pr: https://github.com/PyAutoLabs/PyAutoFit/pull/1921
- pending-release: PyAutoFit@https://github.com/PyAutoLabs/PyAutoFit/pull/1921

Cloud shift 2026-12-31-pm (`batches/2026-12-31-pm.md`). Merged on the human's command in chat ("2 prm"). Reviewed by a separate agent.

- **What changed:** a stopped NSS or MultiStart fit with a database resumes from its checkpoint. Every search now compares its checkpoint with the current data before it resumes, with or without a database, and refuses other data. That costs one or two likelihood calls, or one batch for Nautilus with JAX.
- **For users:** a stopped fit whose likelihood is not reproducible to 1e-5 (relative) can be refused. It was not tested on a GPU.
- **Not done:** a completed fit rerun with other data, `draft/bug/autofit/completed_folder_fit_loads_old_result_for_other_data.md`.

## Original prompt

# Stopped NSS and MultiStart fits with a database start again

Type: bug
Target: PyAutoFit
Repos:
- PyAutoFit
Themes:
- database
Difficulty: small
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Witness: a stopped NSS fit and a stopped MultiStart fit with a database `session` make fewer likelihood calls when they are run again than new fits.
Review-minutes: 5
Unattended: ready
Lane: any

A fit with a database `session` which is stopped and run again starts from the beginning with NSS and MultiStart, although the same fit in a folder resumes. No result is wrong, only the time is lost.

PyAutoLabs/PyAutoFit#1919 fixed the same fault for `DynestyStatic`; follow that solution.

Source: cloud Growth shift of 2026-12-29.

<!-- formalised by the Intake (Conception) Agent on 2026-12-29 from file:/home/user/shift/mind/c.md -->
