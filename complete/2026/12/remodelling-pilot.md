# Remodelling pilot — phase 1

Merged PyAutoBrain#935 at 8e3015a on 2026-12-22. Closes PyAutoBrain#934.
The read-only reviewer and nine offline tests distinguish repeated conversion edits from different frames. The example found the shared UV conversion already addressed the cost. No scientific code or dispatch changed. All four checks passed. Gate A approved for phase 2.

## Original prompt

# Remodelling — Replay a bounded interferometer architecture review

Type: feature
Target: pyautobrain
Repos:
- PyAutoBrain
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Witness: Recommend a true duplicate, preserve a similar pair with distinct semantics and leave both reviewed trees unchanged.
Review-minutes: 14
Unattended: never
Lane: any
Epic: remodelling
Phase: 1
Issued: 2026-12-22
Issue: https://github.com/PyAutoLabs/PyAutoBrain/issues/934

Read the [epic ledger](https://github.com/PyAutoLabs/PyAutoMind/blob/main/draft/feature/pyautobrain/remodelling_source_code_refactoring_review.md) in Mind and apply its scientific safeguards. Approved on 2026-12-22. Human approved isolated concurrent work with #932 on 2026-12-22. Keep clear of shared infrastructure.

Build a local read-only review in PyAutoBrain. Start with agents/physiology/_remodelling.py and split evidence collection into _remodelling_evidence.py only if needed. Document invocation and a reviewable example in docs/concepts/remodelling.md. Add tests/test_remodelling.py and small offline fixtures under tests/fixtures/remodelling/.

Record reviewed revisions and check upstream freshness. Bound the review to PyAutoArray autoarray/operators/transformer.py and transformer_util.py, simulator and sparse callers, and PyAutoGalaxy interferometer/fit_interferometer.py and operate/image.py. Replay 77a4cadd as historical evidence. Check whether uv_wavelengths_sky_frame_from already resolved the cost. Preserve legitimate DFT and NUFFT differences. Inspect repeated edits, duplicated calculations, obsolete wrappers and dependency direction.

Return zero to five ranked findings with file, symbol, callers, observed cost, benefit, risk, smallest change, reason to preserve, independent review needs and a proposed Growth handoff. Specify API, known-answer orientation, dtype, tolerance, gradient, eager/JIT, compilation and warm runtime checks. Distinguish checks proposed from those run.

Replay a true duplicate, different semantics, prior consolidation and missing history. Assert repeatability and unchanged source, index and working tree including pre-existing edits. No registry, scheduling, dispatch, filing, library changes or persistent findings store. Report gate A evidence and the smallest next step.
