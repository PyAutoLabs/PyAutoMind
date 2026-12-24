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
