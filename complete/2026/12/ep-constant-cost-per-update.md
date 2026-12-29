- completed: 2026-12-29
- library-pr: https://github.com/PyAutoLabs/PyAutoFit/pull/1910
- shift-issue: https://github.com/PyAutoLabs/PyAutoMind/issues/671 (follow-up)
- pending-release: PyAutoFit@https://github.com/PyAutoLabs/PyAutoFit/pull/1910

Merged on the human's `/prm`. Both slices shipped. It is the last of the four follow-ups of the EP shift of 2026-12-28.

- **What changed:** the cost of an EP update no longer grows with the number of factors on a variable. The messages of a variable are kept in a tree of sums, not in the running total that the prompt proposed.
- **Existing fits:** with up to 100 factors per variable, the 41 EP runs compared are identical to the last bit. With more, results change by rounding (accepted on PyAutoMind#671, question 3): exact updates agree to 1e-12. Laplace fits amplify it, up to 1.5e-7 sigma in the means, which is above the 1e-10 asked for; the human accepted that on 2026-12-28.
- **Pickles:** an `EPMeanField` pickled by an earlier version cannot be read.
- **CI:** it was red on a lost exit on SIGTERM, a separate bug that PyAutoFit#1914 fixed.
- **Not tested:** more than 12,800 leaves.

## Original prompt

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
Memory: wiki/methods/concepts/expectation-propagation.md
Status: formalised
Consequence: judge
Witness: on a star graph the time per update of the factor on the shared variable is roughly the same with 800 and with 12,800 leaves, and the final means and sigmas agree with the present code to 1e-10.
Review-minutes: 10
Unattended: needs-slicing
Lane: any
Issued: 2026-12-28
Filed: 2026-12-28
Community: https://github.com/PyAutoLabs/.github/discussions/48

After the index of PyAutoFit#1823, an update of a leaf factor takes about 2 ms whatever the size of the graph. The factor on the shared variable still multiplies all its messages: 15 ms with 200 leaves, 52 ms with 800, 193 ms with 3,200 and 449 ms with 12,800. With 10^5 leaves that is seconds per update.

A running total of the natural parameters makes it constant. It changes the rounding, so results are no longer identical to the last bit. **The human accepted this on 2026-12-28 (PyAutoMind#671, question 3).** A total that is recomputed once per sweep bounds the drift.

Smaller costs of the same kind: `DynamicUpdater` builds a full mean field on every update, `FactorGraph.all_variables` is quadratic once per graph, and a non-finite evidence (MCMC factors) falls back to a sum over all messages.

## Slices

1. Keep a total of the natural parameters per shared variable, recomputed once per sweep. *Witness:* the time per update of the factor on the shared variable is roughly the same with 800 and with 12,800 leaves, and means and sigmas agree to 1e-10.
2. The three smaller costs above. *Witness:* the time per update with `DynamicUpdater`, and of a run with a non-finite evidence, is roughly the same with 800 and with 12,800 leaves.

Source: cloud Growth shift on EP of 2026-12-28 (PyAutoMind#671, PyAutoFit#1904).

<!-- formalised by the Intake (Conception) Agent on 2026-12-28 from file:/tmp/claude-0/s/199702507893/scratchpad/fu/b.md -->
