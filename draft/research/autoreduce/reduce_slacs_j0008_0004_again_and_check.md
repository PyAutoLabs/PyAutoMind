# Reduce SLACS J0008-0004 again and check its PSF stars

Type: research
Target: PyAutoReduce
Repos:
- PyAutoReduce
Themes:
- psf
- reduce
Difficulty: small
Autonomy: supervised
Priority: normal
Status: formalised
Filed: 2026-12-27
Consequence: judge
Witness: the reduction gets past star selection, and a figure of the chosen stars with a count of stars and cosmic rays says whether they can be trusted.
Review-minutes: 10
Unattended: ready
Lane: wsl-data

This is the open half of the witness of `complete/2026/12/acs-star-selection-memory.md`. PyAutoReduce#165 fixed the memory use on synthetic catalogues, but the reduction that failed has not been run again: ACS F814W, programme 10886, 3 exposures, `psf_star_pass="no_cr"`, which returned 50,884 sources.

**Look at the chosen stars, not only at whether it finishes.** In a rough simulation with that many detections, about 20 to 30 cosmic rays passed the cuts for every star kept. The later match to Gaia may remove them; that was not tested. Compare the PSF with the one from the default star pass.

It needs the raw exposures and a working drizzlepac. If `match_candidates` runs out of memory, fix `match_candidates_builds_a_full_distance_array.md` first.

Source: follow-up of the cloud Growth shift of 2026-12-27 (PyAutoMind#669).

<!-- formalised by the Intake (Conception) Agent on 2026-12-27 from file:/tmp/claude-0/s/169261710173/scratchpad/file/reduce_j0008_again_with_the_no_cr_star_pass.md -->
