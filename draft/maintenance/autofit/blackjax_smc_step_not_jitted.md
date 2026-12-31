# BlackJAX SMC: the step is not compiled as a whole

Type: maintenance
Target: autofit
Repos:
- PyAutoFit
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: draft
Consequence: judge
Witness: A profile of test_blackjax SMC shows one compile of the step in place of 137, with an identical seeded result.
Review-minutes: 8
Unattended: ready
Lane: any
Filed: 2026-12-31

Found by the Homeostasis shift 2026-12-31-pm2.

`autofit/non_linear/search/mcmc/blackjax/smc/search.py:568` calls `smc.step(step_key, state)` in a Python loop without `jax.jit`, so its parts are compiled one by one. A worker counted 137 compiles, 9.9 of 14.9 profiled seconds in one test. Users pay it at the start of each SMC run.

Compile the step once, and show that a seeded run gives the same samples and evidence. Check the memory of a compiled step at the largest particle count, and that `step` does not depend on values which change per iteration in Python.
