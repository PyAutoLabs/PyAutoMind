# Fit independent EP factors in one vectorised batch

Type: feature
Target: PyAutoFit
Repos:
- PyAutoFit
Themes:
- graphical-ep
- jax
Difficulty: too-large
Autonomy: supervised
Priority: low
Memory: wiki/methods/concepts/expectation-propagation.md
Status: formalised
Consequence: judge
Witness: none for the whole; each slice carries its own.
Review-minutes: 20
Unattended: needs-slicing
Lane: any
Blocked-by: PyAutoFit#1904
Filed: 2026-12-28
Community: https://github.com/PyAutoLabs/.github/discussions/48

Item 4 of PyAutoFit#1823, asked for by mwiet, whose graph has 289,488 factors that depend on each other only through one population factor. EP fits the factors one after another. Independent ones could be fitted together in one vectorised (`vmap`) `factor_step`.

**Human's decision of 2026-12-28 (PyAutoMind#671, question 2):** file it, as it sounds like a lot of development work. No start date. It must respect the ruling of 2026-09-09 that EP never drives a process pool.

What the review of 2026-12-03 found:

- The result equals that of the serial sweep only if the factors of a batch share no free variable, also not through a `PriorFactor`, and follow each other in factor order, their optimisers keep no state and draw no random numbers, and the updates are applied in order, with an early stop respected.
- Factors that share a variable would see an older cavity, which is a different algorithm (parallel EP) and needs damping.

## Slices

1. A design note: which factors form a batch, what happens to a factor that fails, to the history, the updaters and the stopping rules, and a prototype that measures the gain on a star graph. The human decides on it before slice 2. *Witness:* time per sweep of the serial and the vectorised Laplace fit with 1,000 leaves of one shape.
2. Batches of Laplace fits with a JAX likelihood of one shape. *Witness:* means and sigmas agree with those of the serial sweep to 1e-10 on a star graph.
3. Batches in `EPOptimiser.run`, off by default. *Witness:* history, diagnostics and stopping step of a run equal those of the serial one.

Source: cloud Growth shift on EP of 2026-12-28 (PyAutoMind#671).

<!-- formalised by the Intake (Conception) Agent on 2026-12-28 from file:/tmp/claude-0/s/199702507893/scratchpad/fu/f.md -->
