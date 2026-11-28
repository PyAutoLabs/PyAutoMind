# Watcher honours the restored different-model adversary rule for unattended glance merges

Type: feature
Target: PyAutoBrain
Repos:
- PyAutoBrain
Difficulty: medium
Autonomy: supervised
Priority: high
Status: draft
Filed: 2026-11-28
Epic: autonomous-orchestrators
Consequence: judge
Witness: (1) with a stage-2 row in `autonomy_log.md` marked `reverted` or `merged-after-substantive-change`, `batch brief --check` refuses a live brief with merge-cap above 0 unless the close-out adversary is a different model from the worker, and says why; (2) a close-out spawned under that state uses the configured different model, and its stage-2 row records that model name; (3) with no such row, behaviour is unchanged; unit tests cover all three
Review-minutes: 15
Lane: any
Unattended: never

On 2026-11-28 the human amended stage-2 row autolens_workspace#714 (shift 2026-11-28-pm2) to `merged-after-substantive-change`. The `$\\chi^2$` docstring fix broke the regenerated notebook, and the same-model close-out found this only after the merge. Under "Stage-2 adversary amendment — 2026-11-04" (`AUTONOMY.md`, and the sub-window header in Mind `autonomy_log.md`), that amendment restores the requirement that the adversary leg be a different model from the author.

The watcher does not know this. `agents/conductors/batch/_orchestrator.py` sets `CLOSEOUT_MODEL = WORKER_MODEL` (about line 117). Every close-out spawns with that model, and every stage-2 row records "adversary: independent close-out session (<model>)". Unattended merges would therefore keep counting with a leg that no longer qualifies.

Plan sketch, for the human to choose between:
1. **Read the window.** A helper in `_orchestrator.py` (or `_claims.py`-style module) parses the stage-2 sub-window and reports whether any row is `reverted` or `merged-after-substantive-change`. Both `brief --check` and the close-out spawn use it.
2. **Different-model close-out**, either (a) a different Anthropic model for the close-out session (for example Fable), or (b) a cross-provider leg: a Codex review through the existing `_codex_review.py` contract, which runs before the close-out merges. Option (b) is the stronger independence and is already accounted for; option (a) is the smaller change.
3. **Refuse otherwise.** With no different-model leg configured, `brief --check` refuses merge-cap above 0 on a live maintenance or dev brief, and the close-out refuses to merge (leaves the PR for /prm), naming the amended row.

Also worth a look while here: the #714 miss was a review gap (doubled backslash versus `r"""`, notebook converter copies docstring source verbatim). The escapes action text in `_maintain_write.py` says "a raw string or doubled backslashes"; it should prefer `r"""` and name the notebook reason.
