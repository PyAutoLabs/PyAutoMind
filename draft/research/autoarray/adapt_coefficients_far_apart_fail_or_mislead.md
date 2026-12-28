# Should models with far-apart Adapt coefficients still be allowed?

Type: research
Target: autoarray
Repos:
- PyAutoArray
- PyAutoGalaxy
- autolens_profiling
Themes:
- regularization
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Witness: for group, several-galaxy and interferometer cells, a table of failed prior draws and of the evidence error against high-precision arithmetic, as the ratio of the two coefficients grows; and one recommendation (leave, narrower priors, or a limit on the ratio) that the human decides.
Review-minutes: 8
Unattended: ready
Lane: any
Filed: 2026-12-28

PyAutoArray#792 removed the fixed 1e-8 from the Adapt matrices. Its record says that some fits then fail at tiny coefficients, that searches reject them and carry on, and that interferometer data were not tested. They now are, and so are lenses with several galaxies.

Failures in 256 draws from the prior, on library `main` of 2026-12-28:

| Cell | Delaunay (`AdaptSplit`) | Rectangular (`Adapt`) | What the failed draws share |
|---|---:|---:|---|
| Group, Euclid | 23 | 10 | outer coefficient over 5 million times the inner |
| Several galaxies, HST | 25 | 6 | outer at least 200 thousand times the inner |
| Interferometer, `sma` | 47 | 4 | Delaunay: 37 have the inner over 1000 times the outer. The rest are both below 1e-3 |
| Interferometer, `sma` with 400 times less noise | 64 | 13 | the same |
| One lens, Euclid | 6 | not rerun | both coefficients below 0.002 (none failed on 2026-12-26) |

- **Putting the 1e-8 back is not a fix.** It rescues only part of them (17 of 23 in group Delaunay, 18 of 47 in `sma` Delaunay), and on some `sma` draws that work today it changes the log likelihood by about 2000.
- **In the group cells the capped adapt image matters.** With the signal-to-noise capped at 3, about half of the source pixels sit at full signal, held only by the inner coefficient. Without the cap all 33 failed draws work.
- **For `sma` Delaunay,** all 37 far-apart draws work once the coefficients are at most 1000 apart, and 36 work with `Adapt`.
- The draws that could be compared fit much worse than the ordinary point. No case was found where a good model is lost, but this was not searched for.

## Do

1. Test whether values that *do* come back at ratios of 1e4 to 1e7 are accurate. Nobody has. The coefficients enter the matrix at the fourth power, so 1e4 is already near the limit of double precision. A wrong finite value is worse than a rejected model.
2. Compare: leave as it is, narrower priors, or an assertion on the ratio.
3. Put the choice to the human. No library default changes without them.

Related: `active/investigate_why_adapt_and_adaptsplit_give_failed.md`, epic `regularization-evidence-precision`.

Source: cloud Adaptation shift, 2026-12-28 (PyAutoLabs/autolens_profiling#602). Notes: `wiki/research/adaptation_group_pixelized_properties.md`, `adaptation_multi_galaxy_pixelized_properties.md`, `adaptation_interferometer_properties.md`.
