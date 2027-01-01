# Time the certified JAX solver on a GPU for joint likelihoods

Type: research
Target: autolens_profiling
Repos:
- PyAutoArray
- autolens_profiling
Difficulty: small
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Witness: A100 times per model of both solvers, alone and in batches, for `delaunay_joint` and `delaunay_joint_colour`, with log likelihoods which agree to 1e-6, and a yes or no on the default for the human to rule on.
Review-minutes: 9
Unattended: never
Lane: ral
Filed: 2027-01-01

`Settings(positive_only_solver="certified")` is faster than the default `"pdip"` on a CPU for both joint likelihoods. It has never been timed on a GPU, so it is opt-in. The human asked on 2027-01-01 for this to be filed; **there is no GPU for it yet**, so start it only once one is available.

| 4-core CPU, seconds per model | `pdip` | `certified` |
|---|---:|---:|
| Two bands, alone | 11.5 | 5.2 |
| Two bands, batch of 3 | 6.8 | 3.9 |
| Four Euclid exposures, alone | 2.47 | 2.03 |
| Four Euclid exposures, batch of 3 | 1.93 | 1.78 |

- Use `scripts/misc/likelihood_breakdown/multi_dataset_joint_solver.py`. Use the batch sizes of the production runs, because the search is a loop whose length is set by the slowest model of a batch.
- Count how often the interior-point fallback runs. Under `vmap` one uncertified model makes the whole batch pay for it.
- Time a gradient too.
- Single-image Delaunay and rectangular likelihoods with light profiles use the same solver, so time one of each before changing a default which applies to all.

Evidence: PyAutoLabs/PyAutoArray#813 and PyAutoLabs/autolens_profiling#605.

<!-- formalised by the Intake (Conception) Agent on 2027-01-01 from user-intake -->
