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
