# Remodelling — source code refactoring review

Type: feature
Target: PyAutoBrain
Repos:
- PyAutoBrain
Difficulty: large
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Witness: Replay a duplicated numerical routine and a superficially similar pair with distinct semantics. Recommend a behaviour-preserving change only where justified, with callers and equivalence checks. Leave the reviewed trees unchanged.
Review-minutes: 14
Unattended: never
Lane: any

## Purpose

Review **source code refactoring** opportunities across the libraries. Look for duplicated numerical routines, obsolete abstractions, awkward dependency boundaries and modules that repeatedly need coordinated edits. A useful proposal would identify the simplest common implementation, the affected callers and the tests needed to establish equivalence.

## First deliverable

Build a read-only pilot in PyAutoBrain with a reviewable example report and replay tests. Survey existing Brain capabilities first and reuse the closest fit.

Inspect a bounded library area and its downstream callers for repeated edits, duplicated logic, obsolete abstractions and misplaced dependencies. Use complexity metrics as leads. Establish an observed cost and explain when leaving the code alone is preferable.

Return up to five ranked opportunities with file and symbol evidence, expected benefit, risk, smallest useful change and proposed Growth handoff. Specify checks for public API compatibility, numerical equivalence, gradients, JAX compilation and runtime where applicable. Identify where independent scientific review is needed. Defer source changes and task filing to a separate human decision. Judge later impact by simpler changes and regressions.

## Decision after the pilot

Document how to run the pilot, its evidence requirements and what it reports when evidence is missing. Recommend whether a recurring Physiology process is warranted or an existing process can host it. Identify the next bounded step. Keep live dispatch, scheduling and registry changes outside this pilot.

## Origin

PyAutoBrain research/future_orchestrators.md, Remodelling. Human request after selecting Metacognition, Consolidation and Remodelling:

> Intake all 3 properly into Mind

<!-- formalised by the Intake (Conception) Agent on 2026-12-22 from file:/tmp/brain-intake.FQ1Naf/Remodelling -->
