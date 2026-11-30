Merged PyAutoMind#616 on 2026-11-30 (human `/prm`), closing PyAutoMind#615. It ran in the auto batch of 2026-11-30, declared glance and held for human `/prm`.

`lifecycle.py record` now resolves the prompt through `close_prompt`, the same way `close` does: `active/`, then the registries' `prompt:` path, then `draft/`.
- So a draft-shipped task's record keeps `## Original prompt`, with its `Source-key:` header and `maint-key` mark. Brain's Homeostasis board then reads the task as done.
- **Refusals:** an explicit `--prompt` that matches nothing exits 1 instead of silently no-oping. `record` refuses to overwrite an existing record of that slug in any month.
- **Registry rows:** rows pointing at the folded prompt are removed (`close_registries`; skipped when called from `close`, which prunes them itself).

Evidence:
- **Tests:** 23 tests in `tests/test_lifecycle_source_key.py`. Suite 1077 passed. CI green at `a4e2822`; merged as `0505ff3`.
- **Review:** an independent Opus review found a dangling registry pointer. It is fixed.

Follow-on: PyAutoBrain#785 updates `skills/prm/reference.md` to describe the new resolution.

## Original prompt

# Close-out carries a generated prompt's Source-key into its completion record

Type: feature
Target: PyAutoMind
Repos:
- PyAutoMind
Difficulty: small
Autonomy: supervised
Priority: normal
Status: draft
Filed: 2026-11-28
Issued: 2026-11-30
Epic: autonomous-orchestrators
Phase: 14
Consequence: glance
Witness: `python3 scripts/lifecycle.py close <slug> … --apply` on a prompt that carries a `Source-key:` header writes a complete/ record that keeps `Source-key: <key>` (and the writer's `<!-- maint-key: … -->` mark); a test fails on the base commit; a prompt without one is unchanged
Review-minutes: 5
Lane: any
Unattended: ready

Found in the review of PyAutoBrain#747 (the Homeostasis board on the Brain board). The board derives each finding's status from Mind by its key marks. It shows "done" when a complete/ record carries the key, but `lifecycle.py close` writes the record from the completion body and drops the prompt's `Source-key:`. So a closed maintenance task never shows as "done". Carry the header and the mark into the record, either in the folded "Original prompt" section or as a top-level line, whichever `_homeostasis.mind_marks` reads (check PyAutoBrain `board/_homeostasis.py`).
