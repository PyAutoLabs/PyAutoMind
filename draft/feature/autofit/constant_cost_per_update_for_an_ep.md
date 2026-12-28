# Constant cost per update for an EP variable shared by very many…

Type: feature
Target: PyAutoFit
Repos:
- PyAutoFit
Themes:
- graphical-ep
Difficulty: medium
Autonomy: supervised
Priority: normal
Memory: wiki/methods/concepts/expectation-propagation.md
Status: formalised
Consequence: judge
Witness: on a star graph the time per update of the factor on the shared variable is roughly the same with 800 and with 12,800 leaves, and the final means and sigmas agree with the present code to 1e-10.
Review-minutes: 10
Unattended: needs-slicing
Lane: any

# Constant cost per update for an EP variable shared by very many factors

Type: feature
Target: PyAutoFit
Repos:
- PyAutoFit
Themes:
- graphical-ep
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Witness: on a star graph the time per update of the factor on the shared variable is roughly the same with 800 and with 12,800 leaves, and the final means and sigmas agree with the present code to 1e-10.
Review-minutes: 10
Unattended: needs-slicing
Lane: any
Community: https://github.com/PyAutoLabs/.github/discussions/48

After the index of PyAutoFit#1823, an update of a leaf factor takes about 2 ms whatever the size of the graph. The factor on the shared variable still multiplies all its messages: 15 ms with 200 leaves, 52 ms with 800, 193 ms with 3,200 and 449 ms with 12,800. With 10^5 leaves that is seconds per update.

A running total of the natural parameters makes it constant. **This needs a decision, because it changes the rounding**, so results are no longer identical to the last bit. A total that is recomputed once per sweep bounds the drift.

Smaller costs of the same kind: `DynamicUpdater` builds a full mean field on every update, `FactorGraph.all_variables` is quadratic once per graph, and a non-finite evidence (MCMC factors) falls back to a sum over all messages.

## Slices

1. Keep a total of the natural parameters per shared variable, recomputed once per sweep. *Witness:* the time per update of the factor on the shared variable is roughly the same with 800 and with 12,800 leaves, and means and sigmas agree to 1e-10.
2. The three smaller costs above. *Witness:* the time per update with `DynamicUpdater`, and of a run with a non-finite evidence, is roughly the same with 800 and with 12,800 leaves.

Source: cloud Growth shift on EP of 2026-12-28 (PyAutoMind#671, PyAutoFit#1904).

<!-- formalised by the Intake (Conception) Agent on 2026-12-28 from file:/tmp/claude-0/s/199702507893/scratchpad/fu/b.md -->
