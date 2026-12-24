# Consolidation pilot

- issue: https://github.com/PyAutoLabs/PyAutoBrain/issues/958
- completed: 2026-12-24
- library-pr: https://github.com/PyAutoLabs/PyAutoBrain/pull/959 (merged `e5ec5d06`)
- memory-pr: https://github.com/PyAutoLabs/PyAutoMemory/pull/160 (merged `f885d662`)
- summary: |
    All four phases shipped. A finder picks finished work likely to hold a lesson, an author session writes lessons, a checker tests each against its record and Memory, and an independent reviewer session judges them. The scripts are `_consolidation_finder.py` and `_consolidation.py` in `agents/physiology/`. They are read-only, started by hand, and not registered, scheduled or dispatched.
- trial: 15 December records (10 picked by the finder, 5 random) gave 7 lessons. The reviewer kept 2 and narrowed 5. The human accepted all seven with the reviewer's wording, and they are in PyAutoMemory. The write-up is `docs/research/consolidation_batch_2026_12/` in PyAutoBrain.
- recommendation: run a batch by hand once a month, not as its own process yet. After two more, count the lessons accepted and the ones later work used, and stop if few.
- limits: all 7 lessons passed the automatic checks, including one with a wrong number (5.6% where the shear error was 16%), so the independent reviewer is essential. The finder looks useful but 15 records are too few to show it. One batch cost about 590,000 tokens.
- evidence: full suite 6148 passed, 452 skipped at bc64997; all four PR checks green on 481dbab. Two rounds of independent code review, both with findings. All were fixed or documented. The last fixes, and 481dbab, had no further review.
- trap: the first CI run was red although every test passed. The tenant firewall check, which refuses organisation names in shared code, runs in CI after pytest. Run `python3 PyAutoMind/scripts/repos_sync.py --check --only "tenant firewall (organ code)" --root <workspace>` before opening a Brain PR.
- merge: human in chat 2026-12-24, "Prm and yes i do", then "Prm" once CI was green.

## Original prompt

# Consolidation — retain reusable lessons

Type: feature
Target: PyAutoBrain
Repos:
- PyAutoBrain
Difficulty: large
Autonomy: supervised
Priority: normal
Status: active
Filed: 2026-12-22
Issued: 2026-12-24
Issue: https://github.com/PyAutoLabs/PyAutoBrain/issues/958
Consequence: judge
Witness: Replay a bounded numerical lesson twice plus a contradictory record. Produce one attributed candidate, preserve its limits, flag the conflict and leave Memory unchanged.
Review-minutes: 14
Unattended: never
Lane: any

## Purpose

Turn completed work into knowledge that future sessions can use. Review Cortex results, development decisions and failed experiments for lessons worth retaining in Memory. If a numerical tolerance only holds above a particular quadrature order, preserve the evidence, applicable range and reason for the choice. Flag contradictions for review before changing established guidance.

## First deliverable

Build a read-only pilot in PyAutoBrain with a reviewable example report and replay tests. Survey existing Brain capabilities first and reuse the closest fit.

Read selected Mind completions and Cortex experiment records, including failed approaches. Compare candidate lessons against relevant Memory entries. Distinguish a project-specific observation from general guidance and include source links, assumptions, scope, confidence and conditions for revisiting it.

Use the EP moments case as a worked example. Success at the default quadrature order and agreement to a stated tolerance at higher resolution are separate claims. Preserve that distinction. Suggest a destination and an action for each candidate (add, amend, duplicate or seek judgment). Leave contradictions visible for human review. Track later reuse and repeated mistakes before considering automated promotion.

## Decision after the pilot

Document how to run the pilot, its evidence requirements and what it reports when evidence is missing. Recommend whether a recurring Physiology process is warranted or an existing process can host it. Identify the next bounded step. Keep live dispatch, scheduling and registry changes outside this pilot.

## Origin

PyAutoBrain research/future_orchestrators.md, Consolidation. Human request after selecting Metacognition, Consolidation and Remodelling:

> Intake all 3 properly into Mind

<!-- formalised by the Intake (Conception) Agent on 2026-12-22 from file:/tmp/brain-intake.FQ1Naf/Consolidation -->
