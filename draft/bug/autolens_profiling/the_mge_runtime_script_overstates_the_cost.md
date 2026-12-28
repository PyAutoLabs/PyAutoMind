# The MGE runtime script overstates the cost of the Gaussians

Type: bug
Target: autolens_profiling
Repos:
- autolens_profiling
Themes:
- mge
Difficulty: small
Autonomy: supervised
Priority: low
Status: formalised
Consequence: judge
Witness: `scripts/imaging/mge/likelihood_runtime.py` times the Gaussians with inputs shared within a galaxy, as a search does, or states the difference; the wiki setup pages show 40 linear Gaussians.
Review-minutes: 4
Unattended: ready
Lane: any

`scripts/imaging/mge/likelihood_runtime.py` gives every Gaussian its own inputs (`params_tree`). A search shares them within a galaxy. On a CPU the reviewer measured 421 to 544 ms with own inputs and 350 to 382 ms with shared ones; the timings were noisy. The breakdown scripts state this limit since autolens_profiling#600, but this script does not.

If the timing is changed, earlier runs are not comparable, so say so in the results.

Also, 57 wiki setup pages still show 0 linear Gaussians. They keep it until their cells are run again.

Source: cloud Growth shift of 2026-12-27 (PyAutoMind#670).

<!-- formalised by the Intake (Conception) Agent on 2026-12-28 from file:/tmp/claude-0/s/430080212897/scratchpad/file2/prof_runtime.md -->
