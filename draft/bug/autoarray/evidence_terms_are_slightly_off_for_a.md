# Evidence terms are slightly off for a source plane collapsed…

Type: bug
Target: PyAutoArray
Repos:
- PyAutoArray
Themes:
- pixelization
- regularization
Difficulty: large
Autonomy: supervised
Priority: low
Memory: wiki/methods/concepts/autodiff-implicit-diff.md
Status: formalised
Consequence: judge
Witness: the evidence terms of a collapsed, unsplit Delaunay mesh at a coefficient of 1000 agree with high-precision arithmetic to 1e-6 on NumPy, one-source fits stay bit-identical, and the run time of those fits is unchanged.
Review-minutes: 8
Unattended: ready
Lane: any

On NumPy, if a source plane collapses almost to a line but its Delaunay mesh does **not** split, the evidence terms can be off by up to 0.12 at a coefficient of 1000 (median 3e-7). Ordinary meshes with isolated pixels are right to 1e-10. `main` did the same before PyAutoArray#800, which fixed only meshes that split.

The accurate route of PyAutoArray#800 would fix it, but makes these fits up to 3.5 times slower if used for all of them. Find a cheap test for the meshes that need it, or close this as not worth it. Such source planes come from extreme mass models, far below the best likelihood.

Source: cloud Growth shift of 2026-12-27 (PyAutoMind#670).

<!-- formalised by the Intake (Conception) Agent on 2026-12-28 from file:/tmp/claude-0/s/430080212897/scratchpad/file2/collapsed_line.md -->
