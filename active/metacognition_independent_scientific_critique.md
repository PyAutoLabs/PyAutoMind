# Metacognition — independent scientific critique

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
Issue: https://github.com/PyAutoLabs/PyAutoBrain/issues/956
Consequence: judge
Witness: Replay a mesh speed comparison with missing accuracy controls and a matched comparison. Flag the missing control only in the former and propose a discriminating test without submitting compute.
Review-minutes: 14
Unattended: never
Lane: any

## Purpose

Give **Critique** an independent voice. Examine scientific claims, numerical assumptions, acceptance tests and the evidence behind performance comparisons. If a mesh appears faster, ask whether the sample includes complex sources and whether both methods achieve comparable accuracy. Propose a test that could change the conclusion and send it to Adaptation.

## First deliverable

Build a read-only pilot in PyAutoBrain with a reviewable example report and replay tests. Survey existing Brain capabilities first and reuse the closest fit.

Select a completed analysis or benchmark with a traceable claim. Review the original evidence independently of the producing worker. Separate observations, assumptions and conclusions. Check numerical convergence, sample selection, prior sensitivity and test coverage where relevant.

Show the strongest supported conclusion, uncertainties and one experiment that could overturn it. Specify controls and the result that would change the interpretation. Draft an Adaptation handoff for human review. Allow a well-supported claim to stand. Never change acceptance criteria, scientific records or verdicts. Measure value through corrected defects, narrowed claims and better experiments.

## Decision after the pilot

Document how to run the pilot, its evidence requirements and what it reports when evidence is missing. Recommend whether a recurring Physiology process is warranted or an existing process can host it. Identify the next bounded step. Keep live dispatch, scheduling and registry changes outside this pilot.

## Origin

PyAutoBrain research/future_orchestrators.md, Metacognition. Human request after selecting Metacognition, Consolidation and Remodelling:

> Intake all 3 properly into Mind

<!-- formalised by the Intake (Conception) Agent on 2026-12-22 from file:/tmp/brain-intake.FQ1Naf/Metacognition -->
