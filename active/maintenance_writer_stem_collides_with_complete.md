# Maintenance writer reuses a finished prompt's filename, so its close-out would overwrite that record

Type: bug
Target: PyAutoBrain
Repos:
- PyAutoBrain
Difficulty: small
Autonomy: safe
Priority: normal
Status: draft
Filed: 2026-11-28
Epic: autonomous-orchestrators
Consequence: glance
Witness: a unit test in PyAutoBrain where `complete/<yyyy>/<mm>/maint_<slug>.md` (and, separately, `active/maint_<slug>.md`) already exists for a different Source-key: `classify` returns a `rel` with the `_<sha1[:8]>` suffix, and a finding whose own Source-key already owns that stem is still skipped as before; existing `test_batch_maintain*` tests pass
Review-minutes: 10
Lane: any
Unattended: ready

Found while launching the trial maintenance shift 2026-11-28-pm2 (PyAutoMind#613). `batch brief --new --maintenance` filed `draft/maintenance/autogalaxy_workspace/maint_escapes_autogalaxy_workspace_scripts_interferometer_features.md` for the `multi_gaussian_expansion` finding. That is the same filename as `complete/2026/11/maint_escapes_autogalaxy_workspace_scripts_interferometer_features.md`, which is the `linear_light_profiles` finding merged that afternoon (autogalaxy_workspace#288). Closing the new task would have moved it onto the old record. The draft was dropped by hand from the brief.

Cause: `agents/conductors/batch/_maintain_write.py`, `classify()` (about line 373). The slug is cut short, so different keys can give the same stem. The hash suffix is added only when `draft/.../maint_<slug>.md` exists, never when `active/maint_<slug>.md` or any `complete/**/maint_<slug>.md` does.

Fix: check the stem against `draft/**`, `active/` and `complete/**` before choosing `rel`, and add the hash suffix on any hit. Better still, always add the hash for `maint_` drafts so a name never depends on what is on disk. Also check that `lifecycle.py close` refuses to overwrite an existing `complete/` file rather than replacing it silently.
