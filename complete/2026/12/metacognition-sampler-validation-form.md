- completed: 2026-12-25
- issue: https://github.com/PyAutoLabs/PyAutoBrain/issues/966
- library-pr: https://github.com/PyAutoLabs/PyAutoBrain/pull/964 (merged 6094db0753)
- approved: merged on the human's message in chat, "make sure on all PyAuto repos all prs are merged up to tondate"
- summary: a Metacognition claim with `kind: recovery` says that a sampler recovers a known answer. It has eight controls and an exact binomial test, so a few perfect runs settle nothing.
- known limits: tried only on synthetic examples. The controls, the 5% chance of error and the 0.5 minimum share were the author's choices.

## Original prompt

# Metacognition: a claim form for sampler validation

Type: feature
Target: PyAutoBrain
Repos:
- PyAutoBrain
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: active
Filed: 2026-12-24
Issued: 2026-12-24
Issue: https://github.com/PyAutoLabs/PyAutoBrain/issues/966
Consequence: judge
Witness: A synthetic claim that a sampler recovers a known posterior is checked against its controls and reads differently when a control is missing. A claim about a real galaxy still gets only its `out_of_scope` reasons, and existing comparison claims read as before.
Review-minutes: 14
Unattended: never
Lane: any
Gate: lifted by the human in chat, 2026-12-24 ("Do the two filed things")

## Decision

Metacognition is software only (PyAutoBrain#963). Its claim file fits only a comparison of two methods on one metric, so sampler validation is in scope with no form. On 2026-12-24 the human agreed in chat that sampler validation gets the next form, after the pilot has been tried on the next two Adaptation verdicts.

If those two trials show no value, `docs/concepts/metacognition.md` says to stop. Then this task is dropped, not started.

## Scope

- Let one claim say that a sampler or inference method recovers a known answer, such as an analytic posterior or simulated truth.
- Decide the controls with the human first. Candidates: how the truth is known, number of problems and seeds, convergence, coverage of the priors, and a tolerance set before the run.
- Keep the software-only checks, the independent reviewer, the draft card and the human's authority over limits as they are.
- Use what the two trials taught. Do not add forms for approximations or design decisions here.

It stays a pilot run by hand. Do not register or schedule it.
